import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from evals import throwaway_git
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
        return "\n".join(list(validate_source_reviews(self.root)))

    def test_checked_in_humanlayer_entry_and_notice(self):
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(list(validate_source_reviews(root)), [])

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
            return throwaway_git.git(self.root, *args)

        git("init", "--quiet")
        git("add", "--", "accepted.md")
        git("commit", "--quiet", "-m", "Initial project")
        prior = git("rev-parse", "HEAD")
        second = dict(copy.deepcopy(self.first), id="second", source="https://example.org/b")
        extra = dict(copy.deepcopy(self.first), id="third", source="https://example.org/c")
        self.check(self.first, second)
        self.assertEqual(list(validate_source_reviews(self.root, prior)), [])  # Register introduced here.
        git("add", "--", "provenance/source-reviews.json")
        git("commit", "--quiet", "-m", "First review records")
        base = git("rev-parse", "HEAD")

        self.register.write_text(json.dumps({"reviews": [self.first, second, extra]}, indent=2,
                                            sort_keys=True), encoding="utf-8")
        self.assertEqual(list(validate_source_reviews(self.root, base)), [])
        changed = dict(self.first, reason="A different disposition rationale.")
        for label, rows in (("edit", [changed, second]), ("delete", [self.first]),
                            ("reorder", [second, self.first])):
            with self.subTest(label=label):
                self.assertEqual(self.check(*rows), "")  # Structurally valid in isolation.
                errors = list(validate_source_reviews(self.root, base))
                self.assertTrue(any("Source review history changed" in error for error in errors))

        self.assertTrue(any("Cannot read source review history" in e
                            for e in list(validate_source_reviews(self.root, "missing-ref"))))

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

    def test_each_planted_fault_in_a_review_is_named(self):
        item = self.first["items"][0]
        for message, fault in (
            ("source-a-first: expected a nonempty list of reviewed items", {"items": []}),
            ("source-a-first: each reviewed item needs a source path", {"items": [{"use": "exclude", "reason": "Unused."}]}),
            ("source-a-first: duplicate source item findings", {"items": [item, item]}),
            ("source-a-first: findings needs an exclusion reason", {"items": [{"path": "findings", "use": "exclude"}]}),
            ("source-a-first: findings needs a canonical destination", {"items": [{"path": "findings", "use": "reference"}]}),
            ("expected a review with a lowercase hyphenated ID", {"id": "Source A"}),
            ("source-a-first needs source", {"source": " "}),
            ("source-a-first needs license", {"license": ""}),
            ("source-a-first needs reason", {"reason": None}),
            ("source-a-first needs evidence", {"evidence": ""}),
            ("source-a-first has an invalid retrieval date", {"revision": "v1", "retrieved_on": "yesterday"}),
            ("source-a-first has an invalid review decision", {"decision": "maybe", "items": [
                {"path": "findings", "use": "exclude", "reason": "Unused."}]}),
            ("source-a-first has a missing or invalid evidence pointer", {"evidence": "missing.md"}),
        ):
            with self.subTest(message):
                errors = self.check(self.first | fault).splitlines()
                self.assertEqual(len(errors), 1, errors)
                self.assertIn(f"Invalid source review register: {message}", errors[0])

    def test_register_must_hold_a_reviews_list(self):
        for document in ([], {"reviews": {}}):
            with self.subTest(document=document):
                self.register.write_text(json.dumps(document), encoding="utf-8")
                self.assertEqual(list(validate_source_reviews(self.root)),
                                 ["Invalid source review register: expected a reviews list"])

    def test_invalid_register_in_history(self):
        throwaway_git.git(self.root, "init", "--quiet")
        self.register.write_text("{}", encoding="utf-8")
        throwaway_git.git(self.root, "add", "--", "provenance/source-reviews.json")
        throwaway_git.git(self.root, "commit", "--quiet", "-m", "Damaged register")
        base = throwaway_git.git(self.root, "rev-parse", "HEAD")
        self.assertEqual(self.check(self.first), "")
        self.assertEqual(list(validate_source_reviews(self.root, base)), [
            f"Cannot read source review history at {base}: invalid review register at {base}"])

    def test_invalid_history_and_document(self):
        self.assertIn("duplicate review ID", self.check(self.first, copy.deepcopy(self.first)))
        self.first["retrieved_on"] = "2026-02-31"
        self.assertIn("needs a revision or ISO retrieval date", self.check(self.first))
        self.register.write_text("{", encoding="utf-8")
        self.assertIn("Invalid source review register", list(validate_source_reviews(self.root))[0])
