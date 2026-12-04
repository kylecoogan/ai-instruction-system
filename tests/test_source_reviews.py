import copy
import hashlib
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.source_reviews import validate_source_reviews
from scripts.validate import ROOT, validate


class SourceReviewTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        (self.root / "provenance").mkdir()
        (self.root / "accepted.md").write_bytes(b"local procedure\n")
        self.register = self.root / "provenance/source-reviews.json"
        self.first = {
            "id": "source-a-first",
            "source": "https://example.org/a",
            "retrieved_on": "2026-01-30",
            "license": "unknown",
            "decision": "accept",
            "reason": "Independent guidance follows the reported observation.",
            "evidence": "accepted.md",
            "items": [{"path": "findings", "use": "reference", "destination": "accepted.md"}],
        }

    def check(self, *reviews):
        self.register.write_text(json.dumps({"reviews": reviews}), encoding="utf-8")
        return "\n".join(validate_source_reviews(self.root))

    def test_checked_in_humanlayer_entry_and_notice(self):
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(validate_source_reviews(root), [])

    def test_library_validator_rejects_a_damaged_register(self):
        read_text = Path.read_text
        register = ROOT / "provenance/source-reviews.json"

        def read_with_damaged_register(path, *args, **kwargs):
            return "{" if path == register else read_text(path, *args, **kwargs)

        with patch.object(Path, "read_text", read_with_damaged_register):
            self.assertTrue(any("Invalid source review register" in error for error in validate(ROOT)))

    def test_independent_sources_and_multiple_revisions(self):
        second = dict(copy.deepcopy(self.first), id="source-b", source="https://example.org/b")
        replacement = dict(self.first, id="source-a-second", supersedes="source-a-first",
                           revision="v2", items=[{"path": "findings", "use": "exclude",
                                                   "reason": "The result was withdrawn."}],
                           decision="reject")
        self.first["items"][0]["destination"] = "retired.md"
        self.assertEqual(self.check(self.first, second, replacement), "")
        self.assertIn("earlier current review of the same source", self.check(second, replacement))
        replacement["supersedes"] = second["id"]
        self.assertIn("earlier current review of the same source", self.check(second, replacement))

    def test_preserve_prior_rows_and_append_new_decisions(self):
        def git(*args):
            return subprocess.check_output(
                ["git", "-C", str(self.root), "-c", "user.name=Fixture",
                 "-c", "user.email=fixture@example.invalid", *args],
                stderr=subprocess.PIPE, text=True,
            ).strip()

        git("init", "--quiet")
        git("add", "--", "accepted.md")
        git("commit", "--quiet", "-m", "Initial project")
        prior = git("rev-parse", "HEAD")
        second = dict(copy.deepcopy(self.first), id="second", source="https://example.org/b")
        extra = dict(copy.deepcopy(self.first), id="third", source="https://example.org/c")
        self.check(self.first, second)
        self.assertEqual(validate_source_reviews(self.root, prior), [])  # Register introduced here.
        git("add", "--", "provenance/source-reviews.json")
        git("commit", "--quiet", "-m", "First review records")
        base = git("rev-parse", "HEAD")

        self.register.write_text(json.dumps({"reviews": [self.first, second, extra]}, indent=2,
                                            sort_keys=True), encoding="utf-8")
        self.assertEqual(validate_source_reviews(self.root, base), [])
        changed = dict(self.first, reason="A different disposition rationale.")
        for label, rows in (("edit", [changed, second]), ("delete", [self.first]),
                            ("reorder", [second, self.first])):
            with self.subTest(label=label):
                self.assertEqual(self.check(*rows), "")  # Structurally valid in isolation.
                errors = validate_source_reviews(self.root, base)
                self.assertTrue(any("Source review history changed" in error for error in errors))

        self.assertTrue(any("Cannot read source review history" in e
                            for e in validate_source_reviews(self.root, "missing-ref")))

    def test_copy_requires_known_rights_and_verified_blob(self):
        self.first["revision"] = "4" * 40
        item = self.first["items"][0]
        item["use"] = "copy"
        self.assertIn("needs a full Git blob ID", self.check(self.first))
        item["blob"] = hashlib.sha1(b"blob 16\0local procedure\n").hexdigest()
        self.assertIn("unresolved reuse rights", self.check(self.first))
        self.first["license"] = "MIT"
        self.assertEqual(self.check(self.first), "")
        (self.root / "accepted.md").write_bytes(b"local procedure\r\n")
        self.assertEqual(self.check(self.first), "")
        item["blob"] = "0" * 40
        self.assertIn("differs from source blob", self.check(self.first))

    def test_rejected_reuse_and_unsafe_destination(self):
        self.first["decision"] = "defer"
        self.assertIn("needs an accepted use", self.check(self.first))
        self.first["decision"] = "accept"
        self.first["items"][0]["destination"] = "../outside.md"
        self.assertIn("missing or unsafe destination", self.check(self.first))

    def test_invalid_history_and_document(self):
        self.assertIn("duplicate review ID", self.check(self.first, copy.deepcopy(self.first)))
        self.first["retrieved_on"] = "2026-02-31"
        self.assertIn("needs a revision or ISO retrieval date", self.check(self.first))
        self.register.write_text("{", encoding="utf-8")
        self.assertIn("Invalid source review register", validate_source_reviews(self.root)[0])
