"""Exercise the shipped package and its public reading commands."""

import csv
import re
import shutil
import tempfile
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "skills/ui-design"
VIDEO = ROOT / "skills/video-generator"
SHELVES = {"craft": 38, "uizze": 6, "style": 134, "brand": 134, "meng": 305, "data": 240}


def run(*args, cwd=ROOT):
    return subprocess.run([sys.executable, "-B", "-X", "utf8", *map(str, args)],
                          text=True, encoding="utf-8", capture_output=True, cwd=cwd, timeout=30)


class CreativePackage(unittest.TestCase):
    def test_production_drivers_and_source_inventory(self):
        for owner in (UI, VIDEO):
            entry = owner / "SKILL.md"
            self.assertTrue(entry.is_file(), f"Missing production skill {owner.name}")
            self.assertIn(f"name: {owner.name}\n", entry.read_text(encoding="utf-8"))
        for name in ("composition-patterns.md", "components.md"):
            self.assertTrue((VIDEO / "references" / name).is_file())
        identifiers = set()
        for shelf, expected in SHELVES.items():
            index = UI / "references/collections" / shelf / "index.tsv"
            with index.open(encoding="utf-8", newline="") as stream:
                rows = list(csv.DictReader(stream, delimiter="\t"))
            self.assertEqual(expected, len(rows), shelf)
            for record in rows:
                key = record["id"]
                self.assertNotIn(key, identifiers)
                identifiers.add(key)
                content = (UI / record["file"]).read_text(encoding="utf-8").splitlines()
                start = int(record["start"]) - 1
                length = int(record["lines"])
                self.assertTrue(0 <= start < start + length <= len(content), key)
                self.assertTrue(record["source"].startswith("https://"), key)
        self.assertEqual(857, len(identifiers))
        self.assertEqual(44, len(list((UI / "references/playbooks").rglob("*.txt"))))
        roster = run(UI / "scripts/apply.py")
        self.assertEqual(0, roster.returncode, roster.stderr)
        self.assertIn("48 methods and collection passes", roster.stdout)
        for name in ("sources.md", "playbook-notices.txt", "workshop-notices.txt"):
            self.assertTrue((UI / "references" / name).is_file())

    def test_full_design_plan_is_retrieved_separately_with_its_complete_roster(self):
        start = (UI / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(0, start.count("| Exact method ID |"))
        self.assertIn("](references/full-design.md)", start)
        result = run(READER, "ui-design", "references/full-design", "--all")
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(5, result.stdout.count("| Exact method ID |"))
        plan = run(UI / "scripts/apply.py", "--template")
        self.assertEqual(0, plan.returncode, plan.stderr)
        rows = list(csv.DictReader(plan.stdout.splitlines(), delimiter="\t"))
        self.assertEqual(48, len(rows))
        self.assertIn("craft/uizze/blind-critique", [row["id"] for row in rows])
        for row in rows:
            self.assertIn(row["id"], result.stdout)

    def test_meng_card_descriptions_are_distinct_and_searchable(self):
        index = UI / "references/collections/meng/index.tsv"
        descriptions = set()
        with index.open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                key = row["id"]
                description = row["description"].partition(" · ")[0].strip()
                self.assertTrue(description, f"{key} needs a search description")
                self.assertNotIn(description, descriptions, f"{key} repeats another description")
                descriptions.add(description)
                lines = (UI / row["file"]).read_text(encoding="utf-8").splitlines()
                start = int(row["start"]) - 1
                card = lines[start:start + int(row["lines"])]
                if "### Scope" in card:
                    scope = card[card.index("### Scope") + 2]
                    self.assertEqual(scope, description, f"Show the scope of {key} in its search result")

        result = run(UI / "scripts/catalog.py", "find", "resting length", "--shelf", "meng", "--limit", "1")
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("meng/3d/3d-cloth-material", result.stdout)
        self.assertIn("resting length", result.stdout)

    def test_all_method_families_have_directly_readable_guides(self):
        # Anchors from the two briefs and the supplied usability vocabulary.
        examples = {UI: ["recognition over recall", "card sorting", "information scent",
                         "recoverability", "fitts’s law", "tree testing", "optimistic ui"],
                    VIDEO: ["blocking", "rack focus", "eyeline match", "j-cut",
                            "match on action", "anticipation", "room tone"]}
        for owner, terms in examples.items():
            catalog = owner / "CATALOG.md"
            self.assertTrue(catalog.is_file(), f"No expert vocabulary for {owner.name}")
            text = catalog.read_text(encoding="utf-8")
            for term in terms:
                self.assertIn(term, text.casefold())
            links = re.findall(r"^## \[.+?\]\((references/methods/[\w-]+\.md)\)$", text, re.M)
            guides = {(owner / relative) for relative in links}
            self.assertTrue(guides)
            self.assertEqual(guides, set((owner / "references/methods").glob("*.md")))
            for path in guides:
                self.assertTrue(path.read_text(encoding="utf-8").strip(), path)
            self.assertIn("](CATALOG.md)", (owner / "SKILL.md").read_text(encoding="utf-8"))

READER = ROOT / "scripts/creative_catalog.py"


class CatalogReader(unittest.TestCase):
    def markers(self, *keys, reader=READER, skill="ui-design"):
        doc = run(reader, skill, *keys, "--all")
        self.assertEqual(0, doc.returncode, doc.stderr)
        return re.findall(r"^--- END \d+/\d+ (\S+) ---$", doc.stdout, re.M)

    def copy_package(self, owner):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        reader = root / "scripts" / READER.name
        reader.parent.mkdir()
        shutil.copyfile(READER, reader)
        source = root / "skills" / owner.name
        shutil.copytree(owner, source)
        return reader, source

    def test_missing_method_never_falls_back_to_an_older_guide(self):
        reader, source = self.copy_package(UI)
        (source / "references/methods/motion.md").unlink()
        missing = run(reader, "ui-design", "motion")
        self.assertNotEqual(0, missing.returncode)
        self.assertIn("motion", missing.stderr)
        self.assertFalse(missing.stdout)
        older = run(reader, "ui-design", "references/motion", "--all")
        self.assertEqual(0, older.returncode, older.stderr)
        self.assertIn((source / "references/motion.md").read_text(encoding="utf-8").splitlines()[0],
                      older.stdout)

    def test_workshop_examples_open_complete_sources_from_the_skill_folder(self):
        workshop = (UI / "references/workshop.md").read_text(encoding="utf-8")
        examples = re.findall(r"^python -X utf8 (\.\./\.\./scripts/creative_catalog\.py) ui-design "
                              r"(craft/workshop/[\w-]+) --all$", workshop, re.M)
        self.assertTrue(examples, "Show how to retrieve a workshop playbook with page markers.")
        for reader, key in examples:
            result = run(reader, "ui-design", key, "--all", cwd=UI)
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertIn(" D1-", result.stdout)
            clean = re.sub(r"(?m)^--- END .*\n--- PAGE .*\n", "", result.stdout)
            source = UI / "references/playbooks" / (key + ".txt")
            self.assertIn(source.read_text(encoding="utf-8").strip(), clean)

    def test_missing_bundled_source_does_not_become_a_summary_only(self):
        reader, source = self.copy_package(UI)
        key = "craft/instruments/direct-manipulation"
        (source / "references/playbooks" / (key + ".txt")).unlink()
        topic = run(reader, "ui-design", "controls", "--all")
        self.assertEqual(0, topic.returncode, topic.stderr)
        self.assertIn(f"{key} |", topic.stdout)
        result = run(reader, "ui-design", "controls", key, "--all")
        self.assertNotEqual(0, result.returncode)
        self.assertIn(key, result.stderr)
        self.assertIn("playbooks", result.stderr)
        self.assertFalse(result.stdout)

        (source / "references").rename(source / "unavailable")
        opening = run(reader, "ui-design")
        self.assertEqual(0, opening.returncode, opening.stderr)
        self.assertEqual(run(READER, "ui-design").stdout, opening.stdout)
        self.assertNotEqual(0, run(reader, "ui-design", "controls").returncode)

    def test_rejects_swapped_truncated_and_overlapping_card_ranges(self):
        reader, source = self.copy_package(UI)
        index = source / "references/collections/brand/index.tsv"
        with index.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream, delimiter="\t"))
        first, second = rows[:2]
        self.assertEqual(first["file"], second["file"])
        ranges = [(second["start"], second["lines"]),
                  (first["start"], int(first["lines"]) - 1),
                  (first["start"], int(first["lines"]) + int(second["lines"]))]
        for start, length in ranges:
            with self.subTest(start=start, length=length):
                with index.open("w", encoding="utf-8", newline="") as stream:
                    writer = csv.DictWriter(stream, fieldnames=first.keys(), delimiter="\t")
                    writer.writeheader()
                    writer.writerow(dict(first, start=start, lines=length))
                    writer.writerows(rows[1:])
                result = run(reader, "ui-design", first["id"])
                self.assertNotEqual(0, result.returncode)
                self.assertIn(first["id"], result.stderr)
                self.assertFalse(result.stdout)

    def test_ui_opens_with_the_vocabulary_and_keeps_an_explicit_inventory(self):
        self.assertTrue(READER.is_file(), "No complete reader for the six indexes")
        pages = run(READER, "ui-design", "--all")
        self.assertEqual(0, pages.returncode, pages.stderr)
        catalog = (UI / "CATALOG.md").read_text(encoding="utf-8").strip()
        clean = re.sub(r"(?m)^--- END .*\n--- PAGE .*\n", "", pages.stdout)
        self.assertIn(catalog, clean)
        self.assertEqual(0, pages.stdout.count("UI source inventory"))
        self.assertFalse(re.search(r"(?m)^\S+/\S+ \| ", pages.stdout))
        terms = {term.casefold() for group in catalog.split("\n## [")[1:]
                 for term in group.split("\n\n")[1].strip().rstrip(".").split(", ")}
        self.assertEqual(253, len(terms))
        self.assertIn("recognition over recall", terms)
        self.assertIn("iterative usability refinement", terms)

        inventory = run(READER, "ui-design", "inventory", "--all")
        self.assertEqual(0, inventory.returncode, inventory.stderr)
        listing = inventory.stdout
        self.assertIn("craft/uizze/contract", listing)
        expected = set()
        for shelf in SHELVES:
            with (UI / "references/collections" / shelf / "index.tsv").open(encoding="utf-8") as f:
                expected.update(row["id"] for row in csv.DictReader(f, delimiter="\t"))
        exposed = [line.split()[0] for line in listing.splitlines() if "/" in line.split(" ")[0]
                   and line.split("/")[0] in {"craft", "style", "meng", "brand", "data"}]
        self.assertCountEqual(expected, exposed)
        self.assertIn("Motion Sensitivity", listing)

    def test_first_ui_page_reaches_the_last_term_and_the_next_lookup(self):
        result = run(READER, "ui-design")
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("iterative usability refinement.", result.stdout)
        self.assertIn("creative_catalog.py ui-design", result.stdout)
        self.assertIn("--check", result.stdout)
        self.assertIn("--- END 1/1 O1-", result.stdout)

    def test_ui_topics_open_the_actual_guides_and_related_title_lists(self):
        result = run(READER, "ui-design", "navigation", "learning", "evaluation", "--all")
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("data/ux-guidelines/6 | Breadcrumbs", result.stdout)
        self.assertIn("meng/ui/segmented-field-menu | segmented field menu", result.stdout)
        self.assertIn("craft/uizze/blind-critique |", result.stdout)
        self.assertNotIn("brand/linear.app |", result.stdout)
        self.assertNotIn("data/ux-guidelines/103 |", result.stdout)
        clean = re.sub(r"(?m)^--- END .*\n--- PAGE .*\n", "", result.stdout)
        for guide in ("navigation", "learning", "evaluation"):
            body = (UI / f"references/methods/{guide}.md").read_text(encoding="utf-8").strip()
            self.assertEqual(1, clean.count(body), guide)

        controls = run(READER, "ui-design", "controls", "--all")
        self.assertEqual(0, controls.returncode, controls.stderr)
        self.assertIn("craft/instruments/direct-manipulation |", controls.stdout)
        self.assertIn("data/ux-guidelines/103 | Dragging Movements", controls.stdout)
        self.assertIn("grabbed off center", controls.stdout)
        self.assertNotIn("style/", controls.stdout)
        self.assertNotIn("BUNDLED TEXT", controls.stdout)

    def test_follow_up_keys_open_the_linked_guidance(self):
        methods = UI / "references/methods"
        links = {}
        for guide in methods.glob("*.md"):
            found = re.findall(r"\[`([^`]+)`\]\(([^)]+)\)", guide.read_text(encoding="utf-8"))
            self.assertTrue(found, f"{guide.stem} needs a route for a related design question.")
            for key, target in found:
                path = (methods / target).resolve()
                self.assertEqual(links.setdefault(key, path), path)
        for key, path in links.items():
            with self.subTest(key=key):
                result = run(READER, "ui-design", key, "--all")
                self.assertEqual(0, result.returncode, result.stderr)
                clean = re.sub(r"(?m)^--- END .*\n--- PAGE .*\n", "", result.stdout)
                self.assertIn(path.read_text(encoding="utf-8").strip(), clean)

    def test_topics_point_to_supporting_chapters_and_open_them_only_on_request(self):
        chapters = {
            "controls": ["craft/instruments/gesture-drag-chapter"],
            "composition": ["craft/workshop/chapters/" + name for name in ("direction", "imagery", "glass")],
            "motion": ["craft/workshop/chapters/" + name for name in ("patterns", "recipes", "troubleshooting")],
        }
        for topic, keys in chapters.items():
            with self.subTest(topic=topic):
                guide = run(READER, "ui-design", topic, "--all")
                self.assertEqual(0, guide.returncode, guide.stderr)
                self.assertNotIn("BUNDLED TEXT", guide.stdout)
                for key in keys:
                    self.assertIn(f"../playbooks/{key}.txt", guide.stdout)

    def test_every_indexed_source_is_discoverable_from_a_topic_or_sublist(self):
        topics = [p.stem for p in (UI / "references/methods").glob("*.md")]
        self.assertEqual(12, len(topics))
        selection = run(READER, "ui-design", *topics, "--all")
        self.assertEqual(0, selection.returncode, selection.stderr)
        self.assertIn("style/ | Browse 134 titles", selection.stdout)
        self.assertNotIn("style/skeumorphism |", selection.stdout)
        self.assertIn("data/ux-guidelines/133 | Preserve Input After Failed Submit", selection.stdout)
        grouped = re.findall(r"^(\S+/) \| Browse ", selection.stdout, re.M)
        lists = run(READER, "ui-design", *sorted(set(grouped)), "--all")
        self.assertEqual(0, lists.returncode, lists.stderr)
        self.assertIn("style/skeumorphism |", lists.stdout)
        reachable = set(re.findall(r"^(\S+/[^/\s]+) \| ", selection.stdout + lists.stdout, re.M))
        expected = set()
        for shelf in SHELVES:
            with (UI / "references/collections" / shelf / "index.tsv").open(encoding="utf-8") as f:
                expected.update(row["id"] for row in csv.DictReader(f, delimiter="\t"))
        self.assertSetEqual(expected, reachable)

    def test_damaged_ui_map_never_silently_hides_an_instruction(self):
        reader, source = self.copy_package(UI)
        path = source / "references/topics.tsv"
        text = path.read_text(encoding="utf-8")
        line = next(row for row in text.splitlines(keepends=True)
                    if row.startswith("craft/instruments/direct-manipulation\t"))
        for replacement in ("", line + line, "unknown/source\tcontrols\n",
                            "craft/instruments/direct-manipulation\ttypo\n", "not-a-list/\tcontrols\n"):
            with self.subTest(replacement=replacement):
                path.write_text(text.replace(line, replacement), encoding="utf-8")
                broken = run(reader, "ui-design", "controls")
                self.assertNotEqual(0, broken.returncode)
                self.assertIn("topics.tsv", broken.stderr)
                self.assertFalse(broken.stdout)

    def test_full_selected_guides_and_unbundled_disclosure(self):
        examples = (
            ("video-generator", "camera", VIDEO / "references/methods/camera.md"),
            ("video-generator", "components", VIDEO / "references/components.md"),
            ("ui-design", "controls", UI / "references/methods/controls.md"),
            ("ui-design", "motion", UI / "references/methods/motion.md"),
            ("ui-design", "references/motion", UI / "references/motion.md"),
            ("ui-design", "craft/instruments/direct-manipulation",
             UI / "references/playbooks/craft/instruments/direct-manipulation.txt"),
        )
        for name, key, guide in examples:
            result = run(READER, name, key, "--all")
            self.assertEqual(0, result.returncode, result.stderr)
            clean = re.sub(r"(?m)^--- END .*\n--- PAGE .*\n", "", result.stdout)
            self.assertIn(guide.read_text(encoding="utf-8").strip(), clean)
        link = run(READER, "ui-design", "brand/linear.app", "--all")
        self.assertEqual(0, link.returncode, link.stderr)
        self.assertIn("CARD ONLY", link.stdout)
        self.assertIn("linear.app/DESIGN.md", link.stdout)
        self.assertNotIn("BUNDLED TEXT", link.stdout)
        bad = run(READER, "video-generator", "camera", "../SKILL")
        self.assertNotEqual(0, bad.returncode)
        self.assertIn("Unknown reference", bad.stderr)
        self.assertFalse(bad.stdout)

    def test_check_requires_every_current_overview_and_detail_page(self):
        # Markers are visible at the end of each bounded page. Check their scope,
        # not an agent's internal attention or quality of judgment.
        keys = ("controls", "craft/instruments/direct-manipulation")
        overview, detail = self.markers(), self.markers(*keys)
        self.assertTrue(overview)
        self.assertGreater(len(detail), 2)
        valid = run(READER, "ui-design", *keys, "--check", *overview, *detail)
        self.assertEqual(0, valid.returncode, valid.stderr)
        self.assertIn("local pages", valid.stdout)
        for bad in [overview[1:] + detail, overview + detail[:-1],
                    overview + detail + [detail[0]], overview + self.markers("motion")]:
            check = run(READER, "ui-design", *keys, "--check", *bad)
            self.assertNotEqual(0, check.returncode)
            self.assertIn("page", check.stderr)
        self.assertNotEqual(0, run(READER, "ui-design", "--page", 0).returncode)

    def test_full_design_check_needs_the_plan_and_application_record(self):
        keys = ("composition", "references/full-design")
        partial = self.markers() + self.markers(*keys)
        missing = run(READER, "ui-design", *keys, "--check", *partial)
        self.assertNotEqual(0, missing.returncode)
        self.assertIn("references/application", missing.stderr)
        alias = ("composition", "application")
        missing = run(READER, "ui-design", *alias, "--check", *self.markers(), *self.markers(*alias))
        self.assertNotEqual(0, missing.returncode)
        self.assertIn("references/full-design", missing.stderr)
        record = "references/application"
        complete = run(READER, "ui-design", *keys, record, "--check", *partial, *self.markers(record))
        self.assertEqual(0, complete.returncode, complete.stderr)

    def test_ui_check_identifies_which_sources_still_need_external_text(self):
        keys = ("composition", "brand/linear.app", "craft/workshop/composition")
        check = run(READER, "ui-design", *keys, "--check", *self.markers(), *self.markers(*keys))
        self.assertEqual(0, check.returncode, check.stderr)
        gaps = [line for line in check.stdout.splitlines() if "CARD ONLY" in line]
        self.assertEqual(1, len(gaps))
        self.assertIn("brand/linear.app", gaps[0])
        self.assertNotIn("craft/workshop/composition", gaps[0])

    def test_ui_check_accepts_incremental_reads_but_never_just_a_list(self):
        overview = self.markers()
        for selection in [(), ("inventory",), ("style/",)]:
            marks = overview + (self.markers(*selection) if selection else [])
            result = run(READER, "ui-design", *selection, "--check", *marks)
            self.assertNotEqual(0, result.returncode, selection)
            self.assertIn("topic", result.stderr)

        keys = ("controls", "access", "craft/instruments/direct-manipulation")
        controls, access, card = (self.markers(key) for key in keys)

        def check(*marks):
            return run(READER, "ui-design", *keys, "--check", *overview, *marks)

        valid = check(*controls, *access, *card)
        self.assertEqual(0, valid.returncode, valid.stderr)
        self.assertIn("controls", valid.stdout)
        for missing, rest in [("access", controls + card), (keys[-1], controls + access),
                              ("controls", self.markers("systems") + access + card)]:
            problem = check(*rest)
            self.assertNotEqual(0, problem.returncode)
            self.assertIn(missing, problem.stderr)

    def test_changed_topic_cannot_reuse_markers_from_before_the_edit(self):
        reader, source = self.copy_package(UI)
        before = self.markers(reader=reader) + self.markers("navigation", reader=reader)
        guide = source / "references/methods/navigation.md"
        guide.write_text("# Other guidance\n", encoding="utf-8")
        result = run(reader, "ui-design", "navigation", "--check", *before)
        self.assertNotEqual(0, result.returncode)
        self.assertIn("navigation", result.stderr)

    def test_a_changed_or_missing_guide_cannot_use_old_page_markers(self):
        reader, source = self.copy_package(VIDEO)
        guide = source / "references/methods/editing.md"

        previous = (self.markers(reader=reader, skill="video-generator")
                    + self.markers("editing", reader=reader, skill="video-generator"))
        self.assertTrue(previous)
        guide.write_text("# Revised editing\n\nRead the new example.\n", encoding="utf-8")
        stale = run(reader, "video-generator", "editing", "--check", *previous)
        self.assertNotEqual(0, stale.returncode)
        self.assertIn("D1", stale.stderr)
        guide.rename(guide.with_suffix(".missing"))
        missing = run(reader, "video-generator", "editing")
        self.assertNotEqual(0, missing.returncode)
        self.assertIn("editing", missing.stderr)
        self.assertFalse(missing.stdout)

    def test_film_vocabulary_and_long_source_reassemble_in_order(self):
        for skill, ids, expected in (
            ("video-generator", [], VIDEO / "CATALOG.md"),
            ("ui-design", ["craft/instruments/direct-manipulation"],
             UI / "references/playbooks/craft/instruments/direct-manipulation.txt"),
        ):
            parts = []
            number = 1
            while True:
                page = run(READER, skill, *ids, "--page", number)
                self.assertEqual(0, page.returncode, page.stderr)
                body = page.stdout.splitlines(keepends=True)
                footer = re.fullmatch(r"--- END (\d+)/(\d+) \S+ ---\n", body[-1])
                self.assertIsNotNone(footer)
                self.assertEqual(number, int(footer[1]))
                parts.extend(body[1:-1])
                if number == int(footer[2]):
                    break
                number += 1
                self.assertLess(number, 100)
            self.assertIn(expected.read_text(encoding="utf-8").strip(), "".join(parts))
