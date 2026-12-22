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


def run(*args):
    return subprocess.run([sys.executable, "-B", "-X", "utf8", *map(str, args)],
                          text=True, encoding="utf-8", capture_output=True, cwd=ROOT, timeout=30)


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

    def test_every_ui_identifier_is_visible_before_selection(self):
        self.assertTrue(READER.is_file(), "No complete reader for the six indexes")
        pages = run(READER, "ui-design", "--all")
        self.assertEqual(0, pages.returncode, pages.stderr)
        listing = pages.stdout
        self.assertIn("recognition over recall", listing)
        self.assertIn("craft/uizze/contract", listing)
        expected = set()
        for shelf in SHELVES:
            with (UI / "references/collections" / shelf / "index.tsv").open(encoding="utf-8") as f:
                expected.update(row["id"] for row in csv.DictReader(f, delimiter="\t"))
        exposed = [line.split()[0] for line in listing.splitlines() if "/" in line.split(" ")[0]
                   and line.split("/")[0] in {"craft", "style", "meng", "brand", "data"}]
        self.assertCountEqual(expected, exposed)
        self.assertIn("Motion Sensitivity", listing)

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
        def tags(*keys):
            doc = run(READER, "ui-design", *keys, "--all")
            self.assertEqual(0, doc.returncode, doc.stderr)
            return re.findall(r"^--- END \d+/\d+ (\S+) ---$", doc.stdout, re.M)
        guide = "craft/instruments/direct-manipulation"
        inventory, detail = tags(), tags(guide)
        self.assertGreater(len(inventory), 2)
        self.assertGreater(len(detail), 2)
        valid = run(READER, "ui-design", guide, "--check", *inventory, *detail)
        self.assertEqual(0, valid.returncode, valid.stderr)
        self.assertIn("local pages", valid.stdout)
        for bad in [inventory[1:] + detail, inventory + detail[:-1],
                    inventory + detail + [detail[0]], inventory + tags("motion")]:
            check = run(READER, "ui-design", guide, "--check", *bad)
            self.assertNotEqual(0, check.returncode)
            self.assertIn("page", check.stderr)
        self.assertNotEqual(0, run(READER, "ui-design", "--page", 0).returncode)

    def test_a_changed_or_missing_guide_cannot_use_old_page_markers(self):
        reader, source = self.copy_package(VIDEO)
        guide = source / "references/methods/editing.md"

        def markers(*ids):
            response = run(reader, "video-generator", *ids, "--all")
            self.assertEqual(0, response.returncode, response.stderr)
            return re.findall(r"^--- END \d+/\d+ (\S+) ---$", response.stdout, re.M)

        previous = markers() + markers("editing")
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
