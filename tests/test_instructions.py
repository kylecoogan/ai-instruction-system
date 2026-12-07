import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from evals.prepare_review import prepare
from scripts.validate import ROOT, validate


class InstructionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def errors_include(self, text):
        errors = validate(self.root)
        self.assertTrue(any(text in err for err in errors), errors)

    def write_json(self, file, update):
        file = self.root / file
        data = json.loads(file.read_text(encoding="utf-8"))
        update(data)
        file.write_text(json.dumps(data), encoding="utf-8")

    def test_real_review_fixture(self):
        target = self.root.parent / "counter-review"
        base, head = prepare(target)
        self.assertNotEqual(base, head)

        def git(*args):
            return subprocess.check_output(["git", "-C", str(target), *args], text=True).strip()
        self.assertEqual(git("rev-parse", "fixture-base"), base)
        self.assertEqual(git("rev-list", "--count", "fixture-base..HEAD"), "1")
        self.assertEqual(git("diff", "--name-only", "fixture-base..HEAD"), "records.py")
        with self.assertRaises(FileExistsError):
            prepare(target)

    def test_offline_checkout(self):
        self.assertEqual(validate(self.root), [])

    def test_missing_core_skill(self):
        (self.root / "skills/blind-review/SKILL.md").unlink()
        self.errors_include("Missing skill: blind-review")

    def test_name_must_match_folder(self):
        file = self.root / "skills/verify-outcome/SKILL.md"
        text = file.read_text(encoding="utf-8").replace("name: verify-outcome", "name: other")
        file.write_text(text, encoding="utf-8")
        self.errors_include("Invalid skill name")

    def test_flat_skills_only(self):
        group = self.root / "skills/extra/nested"
        group.mkdir(parents=True)
        (group / "SKILL.md").write_text("example", encoding="utf-8")
        self.errors_include("Nested skill group")

    def test_broken_reference_and_heading(self):
        file = self.root / "SYSTEM_PROMPT.md"
        with file.open("a", encoding="utf-8") as stream:
            stream.write("\n[Missing](no-such-file.md) [Missing section](README.md#no-such-heading)\n")
        errors = validate(self.root)
        self.assertTrue(any("Invalid link" in e for e in errors), errors)
        self.assertTrue(any("Missing heading" in e for e in errors), errors)

    def test_fenced_link_example_is_not_a_resource(self):
        with (self.root / "README.md").open("a", encoding="utf-8") as stream:
            fence = chr(96) * 3
            stream.write(f"\n{fence}md\n[example](fictional-file.md)\n{fence}\n")
        self.assertEqual(validate(self.root), [])

    def test_license_text(self):
        (self.root / "provenance/LICENSE-mattpocock").write_text("MIT", encoding="utf-8")
        self.errors_include("Source license")

    def test_deleted_source_record(self):
        def omit_resource(ledger):
            row = next(r for r in ledger["files"] if r["source"].endswith("/mocking.md"))
            ledger["files"].remove(row)

        self.write_json("provenance/upstream.json", omit_resource)
        self.errors_include("source inventory")

    def test_outside_skill_companions_are_part_of_the_frozen_inventory(self):
        def change_companions(ledger):
            ledger["files"] = [row for row in ledger["files"] if row["source"] != "docs/engineering/ask-matt.md"]
            next(row for row in ledger["files"] if row["source"] == "docs/productivity/handoff.md")["blob"] = "a" * 40

        self.write_json("provenance/upstream.json", change_companions)
        self.errors_include("source inventory")

    def test_missing_migration_destination(self):
        def replace_destination(ledger):
            row = next(r for r in ledger["files"] if "destination" in r)
            row["destination"] = "../outside"
        self.write_json("provenance/upstream.json", replace_destination)
        self.errors_include("Missing migration destination")

    def test_retired_materializer(self):
        (self.root / "scripts/materialize_upstream.py").touch()
        self.errors_include("Retired runtime dependency")

    def test_native_package_points_to_canonical_skills(self):
        self.write_json(".codex-plugin/plugin.json", lambda p: p.update(skills="./elsewhere/"))
        self.errors_include("codex plugin must expose")

    def test_marketplace_cannot_redirect_to_another_checkout(self):
        self.write_json(".agents/plugins/marketplace.json",
                        lambda m: m["plugins"][0]["source"].update(path="../other"))
        self.errors_include("Marketplace entry")

    def test_user_invocation_policy_survives_packaging(self):
        file = self.root / "skills/implement/agents/openai.yaml"
        file.write_text("policy:\n  allow_implicit_invocation: true\n", encoding="utf-8")
        self.errors_include("Explicit invocation policy")

    def test_readme_requires_the_original_diagram(self):
        doc = self.root / "README.md"
        text = doc.read_text(encoding="utf-8")
        doc.write_text(text.replace('src="docs/architecture.svg"', 'src="other.svg"'), encoding="utf-8")
        self.assertIn("README must embed docs/architecture.svg", validate(self.root))

    def test_malformed_diagram(self):
        (self.root / "docs/architecture.svg").write_text("<svg>", encoding="utf-8")
        self.errors_include("Invalid SVG")

    def test_undefined_triage_role(self):
        file = self.root / "skills/to-tickets/SKILL.md"
        file.write_text(file.read_text(encoding="utf-8") + "\nGive it the `waiting-on-nothing` role.\n", encoding="utf-8")
        self.errors_include("Undefined triage role in skills/to-tickets/SKILL.md: waiting-on-nothing")

    def test_blind_gate_removal(self):
        file = self.root / "skills/blind-review/SKILL.md"
        file.write_text(file.read_text(encoding="utf-8").replace("without saying finished", ""), encoding="utf-8")
        self.errors_include("without saying finished")

    def test_unresolvable_evaluation(self):
        self.write_json("evals/cases.json", lambda cases: cases[0]["skills"].append("imaginary"))
        self.errors_include("Unknown evaluation skill")

    def test_source_audit_reports_missing_checkout(self):
        self.assertTrue(any("Invalid provenance" in e for e in validate(self.root, self.root / "absent")))


if __name__ == "__main__":
    unittest.main()
