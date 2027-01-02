"""Exercise the film package and reader. No rendering, accounts, or agent trials."""

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VIDEO = ROOT / "skills/video-generator"
READER = "../../scripts/creative_catalog.py"


def read(*args, cwd=VIDEO):
    return subprocess.run(
        [sys.executable, "-B", "-X", "utf8", READER, "video-generator", *args],
        cwd=cwd, text=True, encoding="utf-8", capture_output=True, timeout=30,
    )


def body(output):
    return re.sub(r"^--- (?:PAGE|END) [^\n]+ ---\n", "", output, flags=re.M).rstrip("\n")


def markers(output):
    return re.findall(r"^--- END \d+/\d+ (\S+) ---$", output, re.M)


def catalog_opened_before_draft(entry, pitch):
    """Agents that read the shared Catalog before they had shots never went back to it."""
    steps = entry.partition("## Draft first")[2].partition("\n## ")[0]
    before, draft, after = steps.partition("2. **Write a plain draft.**")
    problems = []
    if not draft or "shots-draft.md" not in after:
        problems.append("SKILL.md no longer asks for a saved plain draft. Restore that step.")
    if "CATALOG.md" in before or "video-generator --all" in before:
        problems.append("SKILL.md opens the shared Catalog before the draft. Move that to a later step.")
    if "creative_catalog.py video-generator --all" not in after:
        problems.append("SKILL.md no longer opens the shared Catalog after the draft. Restore the command.")
    if "CATALOG.md" in pitch.partition("## Direct the pitch")[2]:
        problems.append("pitch-demo.md sends the agent to the shared Catalog before the draft. Keep that in SKILL.md.")
    return problems


class VideoPitch(unittest.TestCase):
    def open(self, *keys):
        result = read(*keys, "--all")
        self.assertEqual(0, result.returncode, result.stderr)
        return result.stdout

    def test_pitch_adds_its_own_vocabulary_only_when_selected(self):
        general = self.open()
        self.assertIn("rack focus", general)
        self.assertNotIn("reason to believe", general)
        pitch = self.open("pitch-demo")
        self.assertEqual((VIDEO / "references/pitch-demo.md").read_text(encoding="utf-8").strip(), body(pitch))
        self.assertIn("reason to believe", pitch)
        self.assertIn("judging rubric", pitch)
        self.assertNotIn("rack focus", pitch)
        self.assertIn("](references/pitch-demo.md)", (VIDEO / "SKILL.md").read_text(encoding="utf-8"))
        self.assertIn("](references/pitch-demo.md)", general)

    def test_pitch_guides_open_together_and_judging_is_a_separate_lookup(self):
        overview = markers(self.open())
        keys = ("pitch-story", "pitch-proof")
        pitch = self.open(*keys)
        for key in keys:
            guide = VIDEO / "references" / f"{key}.md"
            self.assertIn(guide.read_text(encoding="utf8").strip(), body(pitch))
        event = self.open("pitch-event")
        event_body = (VIDEO / "references/pitch-event.md").read_text(encoding="utf8").strip()
        self.assertEqual(event_body, body(event))
        self.assertNotIn(event_body, body(pitch))
        for selection, output in [(keys, pitch), (("pitch-event",), event)]:
            valid = read(*selection, "--check", *overview, *markers(output))
            self.assertEqual(0, valid.returncode, valid.stderr)
            missing = read(*selection, "--check", *overview, *markers(output)[:-1])
            self.assertNotEqual(0, missing.returncode)
            self.assertIn("page", missing.stderr)

    def test_worked_cut_has_continuous_time_and_a_separate_sound_column(self):
        cut = body(self.open("pitch-cut"))
        self.assertIn("fictional", cut.casefold())
        default, separator, optional = cut.partition("## If narration is requested")
        self.assertTrue(separator, "The base edit should work before an optional narration pass.")
        self.assertIn("On-screen words", default)
        self.assertNotIn("Narrator's words", default)
        self.assertIn("voice.md", optional)
        rows = re.findall(r"^\| (\d+)–(\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", default, re.M)
        self.assertTrue(rows)
        previous = 0
        for start, end, picture, words, sound in rows:
            self.assertEqual(previous, int(start))
            self.assertGreater(int(end), int(start))
            self.assertTrue(picture.strip() and words.strip() and sound.strip())
            previous = int(end)
        self.assertEqual(45, previous)
        self.assertNotIn("pitch-cut.md", self.open("camera"))

    def test_showing_the_product_and_choosing_a_style_are_shared_decisions(self):
        general = self.open()
        for key, term in (("treatment", "cutout animation"), ("screen", "clean feed"),
                          ("graphics", "range selector")):
            with self.subTest(key=key):
                self.assertIn(term, general.casefold())
                text = self.open(key)
                self.assertIn(term, text.casefold())
                self.assertNotIn("judging rubric", text)
                self.assertNotIn("Takeback", text)

    def test_audio_decisions_have_separate_guides_and_their_own_vocabulary(self):
        overview = self.open()
        for key, term in (("voice", "pronunciation guide"), ("music", "leitmotif"),
                          ("effects", "earcon"), ("audio", "gain automation")):
            with self.subTest(key=key):
                self.assertIn(term, overview.casefold())
                guide = self.open(key)
                self.assertIn(term, guide.casefold())
                if key == "voice":
                    self.assertIn("elevenlabs-tts", guide)
                    self.assertIn("timing.json", guide)
                    self.assertIn("plain text", guide.casefold())
                    self.assertIn("per sentence", guide.casefold())
                else:
                    self.assertNotIn("elevenlabs-tts", guide)

    def test_vocabulary_has_one_owner_and_every_group_offers_a_readable_key(self):
        owner = {}
        for path in (VIDEO / "CATALOG.md", VIDEO / "references/pitch-demo.md"):
            groups = re.findall(
                r"^## \[([^\]]+)\]\(([^)]+)\)\n\n([^\n]+)$",
                path.read_text(encoding="utf-8"), re.M,
            )
            self.assertTrue(groups)
            for heading, link, vocabulary in groups:
                guide = path.parent / link.partition("#")[0]
                self.assertTrue(guide.is_file(), link)
                self.assertEqual(heading.split(" · ")[0], guide.stem, link)
                for term in vocabulary.removesuffix(".").split(", "):
                    key = term.strip().casefold()
                    self.assertTrue(key)
                    if key in owner:
                        self.fail(f"{term} appears in {owner[key]} and {link}. Keep one definition or distinguish the meanings.")
                    owner[key] = link
        for term in ("match on action", "true peak", "earcon", "sound bridge",
                     "objection handling", "judging rubric", "end-frame check"):
            self.assertIn(term, owner)

    def test_a_plain_draft_comes_before_the_shared_catalog(self):
        entry = (VIDEO / "SKILL.md").read_text(encoding="utf-8")
        pitch = (VIDEO / "references/pitch-demo.md").read_text(encoding="utf-8")
        self.assertEqual([], catalog_opened_before_draft(entry, pitch))
        draft = "2. **Write a plain draft.**"
        early = entry.replace(draft, "Read the [shared film Catalog](CATALOG.md) now.\n" + draft)
        undrafted = entry.replace("shots-draft.md", "notes.md")
        unused = entry.replace("creative_catalog.py video-generator --all", "")
        detour = pitch + "\nUse the [page instructions](../CATALOG.md#complete-reads) before scripting.\n"
        for damaged in ((early, pitch), (undrafted, pitch), (unused, pitch), (entry, detour)):
            self.assertEqual(1, len(catalog_opened_before_draft(*damaged)))

    def test_driver_connects_pitch_decisions_to_the_shared_guides(self):
        entry = (VIDEO / "SKILL.md").read_text(encoding="utf-8")
        pitch = self.open("pitch-demo")
        self.assertIn("](references/production.md)", entry)
        production = self.open("production")
        for key in ("screen", "graphics", "voice", "music", "effects", "audio"):
            self.assertIn(f"](methods/{key}.md)", production)
        for key in ("pitch-story", "pitch-proof", "pitch-event", "pitch-cut"):
            self.assertIn(f"]({key}.md", pitch)
        self.assertIn("timing.json", entry)
        self.assertIn("video-site", entry)
        self.assertIn("local", entry)
        self.assertIn("H.264", entry)
        self.assertNotIn("elevenlabs-tts", pitch, "Provider instructions belong in the shared voice guide.")

    def test_handoff_preserves_sources_and_player_destination(self):
        entry = (VIDEO / "SKILL.md").read_text(encoding="utf-8")
        handoff = next(line for line in entry.splitlines() if "chaptered player" in line)
        for duty in ("source and output paths", "local or hosted choice"):
            with self.subTest(duty=duty):
                self.assertIn(duty, handoff)

    def test_full_pitch_opens_the_production_disciplines_and_keeps_voice_optional(self):
        entry = (VIDEO / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("finished pitch", entry.casefold())
        self.assertIn("narration only when requested", entry.casefold())
        production = body(self.open("production"))
        commands = re.findall(r"^python -X utf8 \.\./\.\./scripts/creative_catalog\.py video-generator "
                              r"([\w -]+) --all$", production, re.M)
        keys = [key for group in commands for key in group.split()]
        required = {"story", "treatment", "boards", "screen", "graphics", "copy", "animation",
                    "staging", "editing", "color", "music", "effects", "audio", "delivery", "render"}
        self.assertTrue(required.issubset(keys), required.difference(keys))
        self.assertEqual(len(keys), len(set(keys)))
        self.assertNotIn("voice", keys)
        for group in commands:
            text = body(self.open(*group.split()))
            for key in group.split():
                guide = VIDEO / "references/methods" / f"{key}.md"
                self.assertIn(guide.read_text(encoding="utf-8").strip(), text)

    def test_film_and_pitch_catalogs_can_be_checked_before_loading_production(self):
        overview = self.open()
        detail = self.open("pitch-demo")
        opening = markers(overview)
        pitch = markers(detail)
        self.assertIn("end-frame check", body(overview))
        self.assertIn("demo access", body(detail))
        for args, expected in [((), overview), (("pitch-demo",), detail)]:
            pages = [read(*args, "--page", str(n)) for n in range(1, len(markers(expected)) + 1)]
            self.assertTrue(all(page.returncode == 0 for page in pages))
            self.assertEqual(expected, "".join(page.stdout for page in pages))
        valid = read("pitch-demo", "--check", *opening, *pitch)
        self.assertEqual(0, valid.returncode, valid.stderr)
        for wrong in [opening[:-1] + pitch, opening, opening + pitch * 2,
                      opening + markers(self.open("story"))]:
            self.assertNotEqual(0, read("pitch-demo", "--check", *wrong).returncode)

    def test_unavailable_or_updated_pitch_material_is_not_silently_skipped(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "scripts").mkdir()
            shutil.copyfile(VIDEO / READER, root / "scripts/creative_catalog.py")
            skill = root / "skills/video-generator"
            shutil.copytree(VIDEO, skill)
            keys = ("pitch-proof", "pitch-event")
            previous = markers(self.open()) + markers(self.open(*keys))
            event = skill / "references/pitch-event.md"
            event.write_text("# Updated event requirements\n", encoding="utf-8")
            self.assertNotEqual(0, read(*keys, "--check", *previous, cwd=skill).returncode)
            event.rename(event.with_suffix(".absent"))
            result = read(*keys, "--all", cwd=skill)
            self.assertNotEqual(0, result.returncode)
            self.assertFalse(result.stdout)
            self.assertIn("pitch-event", result.stderr)
            self.assertEqual(self.open("editing"), read("editing", "--all", cwd=skill).stdout)

    def test_pitch_reader_examples_cover_independent_decisions(self):
        guide = body(self.open("pitch-demo"))
        calls = re.findall(r"^python -X utf8 \.\./\.\./scripts/creative_catalog\.py video-generator "
                           r"([\w -]+) --all$", guide, re.M)
        self.assertIn("pitch-story pitch-proof", calls)
        self.assertIn("pitch-event", calls)
        overview = markers(self.open())
        for args in calls:
            keys = args.split()
            local = markers(self.open(*keys))
            result = read(*keys, "--check", *overview, *local)
            self.assertEqual(0, result.returncode, result.stderr)
