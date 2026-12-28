import tempfile
import unittest
from pathlib import Path

from scripts.skill_integrity import invocation_errors, skill_integrity
from scripts.validate import LINK, ROOT, prose


ASKED = "Only at the user's request: by name, by a yes to your suggestion, or as a step of a skill they started. Teach the user."


class SkillIntegrityTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()
        self.one = self.write("skills/first/SKILL.md", "One")
        self.two = self.write("skills/second/SKILL.md", "Two")

    def write(self, relative, text):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def errors(self):
        entries = set((self.root / "skills").glob("*/SKILL.md"))
        bodies = {p: prose(p.read_text(encoding="utf-8")) for p in self.root.rglob("*.md")}
        return list(skill_integrity(self.root, entries, bodies, LINK))

    def test_defaults_and_both_directions(self):
        for claude, codex, valid in (
            ("", None, True), ("false", "true", True), ("true", "false", True),
            ("true", None, False), ("", "false", False), ("false", "false", False),
            ("true", "true", False), ("yes", "true", False), ("true", '"false"', False),
        ):
            with self.subTest(claude=claude, codex=codex):
                config = self.one.parent / "agents/openai.yaml"
                config.unlink(missing_ok=True)
                if codex is not None:
                    self.write("skills/first/agents/openai.yaml", f"policy:\n  allow_implicit_invocation: {codex}\n")
                header = f"disable-model-invocation: {claude}" if claude else ""
                self.assertEqual(list(invocation_errors(self.one, header)) == [], valid)

    def test_a_description_that_waits_for_a_request_needs_the_codex_setting(self):
        for description, codex, valid in (
            (ASKED, "false", True), (f'"{ASKED}"', "false", True),
            (ASKED, "true", False), (ASKED, None, False), (f"Teach. {ASKED}", "false", False),
            ("Only at the user's request. Teach.", "false", False),
        ):
            with self.subTest(description=description, codex=codex):
                config = self.one.parent / "agents/openai.yaml"
                config.unlink(missing_ok=True)
                if codex is not None:
                    self.write("skills/first/agents/openai.yaml", f"policy:\n  allow_implicit_invocation: {codex}\n")
                self.assertEqual(list(invocation_errors(self.one, f"description: {description}")) == [], valid)

    def test_both_flags_removed_from_a_reviewed_explicit_skill(self):
        # Independent of the implementation constant: actual explicit declarations in 101d856, plus reframe.
        historical = ("grill-with-docs implement implement-spec improve-codebase-architecture "
                      "reframe retro teach to-questionnaire to-spec to-tickets triage wait-what wayfinder").split()
        for name in historical:
            with self.subTest(name=name):
                skill = self.write(f"skills/{name}/SKILL.md", "Existing user-invoked skill")
                self.assertTrue(any("Explicit invocation" in e for e in invocation_errors(skill, "")))

    def test_rejects_ambiguous_or_misnested_flags(self):
        for config in ("policy:\n  allow_implicit_invocation: false\n  allow_implicit_invocation: true",
                       "interface:\n  allow_implicit_invocation: false",
                       "policy:\n  nested:\n    allow_implicit_invocation: false",
                       "policy: {allow_implicit_invocation: false}", "policy:\npolicy:\n"):
            with self.subTest(config=config):
                self.write("skills/first/agents/openai.yaml", config)
                self.assertTrue(list(invocation_errors(self.one, "")))
        self.write("skills/first/agents/openai.yaml", "policy:\n  allow_implicit_invocation: false")
        for header in ("disable-model-invocation: true\ndisable-model-invocation: true",
                       "  disable-model-invocation: true", 'disable-model-invocation: "true"'):
            self.assertTrue(list(invocation_errors(self.one, header)))

    def test_resources_must_be_reachable_from_native_entrypoints(self):
        self.one.write_text("[guide](guide.md)", encoding="utf-8")
        self.write("skills/first/guide.md", "[template](sample.sh) ![diagram](plot.svg)")
        self.write("skills/first/sample.sh", "example")
        self.write("skills/first/plot.svg", "<svg/>")
        self.write("skills/first/agents/openai.yaml", "interface:\n  display_name: One")
        self.write("skills/first/LICENSE-example", "notice")
        self.assertEqual(self.errors(), [])
        self.one.write_text("Disconnected", encoding="utf-8")
        self.write("skills/first/a.md", "[B](b.md)")
        self.write("skills/first/b.md", "[A](a.md)")
        self.write("docs/historical.md", "[old method](../skills/first/a.md)")
        self.assertEqual(len([x for x in self.errors() if "Unreachable" in x]), 5)

    def test_operational_names_and_destinations(self):
        for phrase in ("Use the `second` skill.", "Invoke `missing-peer`.", "Follow ask-matt.",
                       "Load the `stale-name` skill.", "Invoke missing-peer.", "Load skill handoff.",
                       "Consult [second](SKILL.md).", "Use [first](../second/SKILL.md).",
                       "Use [second](https://example.org/old)."):
            with self.subTest(phrase=phrase):
                self.one.write_text(phrase, encoding="utf-8")
                self.assertTrue(self.errors())
        self.one.write_text("Use [second](../second/SKILL.md).\n```md\nInvoke missing-peer.\n```\n"
                            "Apply the `ready-for-agent` triage label. The `prototype` ticket is HITL.",
                            encoding="utf-8")
        self.assertEqual(self.errors(), [])

    def test_merged_capabilities_keep_their_conditional_resources(self):
        for owner, required in {
            "verify-outcome": ("references/methods.md", "references/verification.md"),
            "manage-context": ("references/handoff.md", "references/workflow.md", "references/phase-boundaries.md"),
            "technical-documentation": ("references/library-docs/overview.md",),
        }.items():
            folder = ROOT / "skills" / owner
            # A jointly deleted file and pointer cannot produce a dangling link or an orphan.
            for path in required:
                with self.subTest(owner=owner, path=path):
                    self.assertTrue((folder / path).is_file())

    def test_merged_guide_must_be_linked_from_its_decision_point(self):
        owner = "skills/verify-outcome"
        guide = self.write(f"{owner}/references/methods.md", "Select a method.")
        self.write(f"{owner}/references/verification.md", "Check a critical invariant.")
        runtime = "[runtime](references/verification.md)"
        self.write(f"{owner}/SKILL.md", runtime + " [methods](references/methods.md)")
        self.assertEqual(self.errors(), [])

        self.write(f"{owner}/SKILL.md", runtime)
        self.one.write_text("[methods](../verify-outcome/references/methods.md)", encoding="utf-8")
        misplaced = self.errors()
        self.assertEqual(len(misplaced), 1, misplaced)
        self.assertIn("references/methods.md", misplaced[0])
        self.assertIn("verify-outcome", misplaced[0])

        self.one.write_text("One", encoding="utf-8")
        guide.unlink()
        self.assertEqual(self.errors(), misplaced)
