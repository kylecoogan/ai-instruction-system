import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from evals.prepare_review import prepare
from evals.throwaway_git import git
from evals.throwaway_library import copy_library
from scripts.validate import SYSTEM_PROMPT_WORD_LIMIT, validate


class InstructionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        copy_library(self.root)

    def errors_include(self, text, check=None):
        """Look in the errors of one named check, or of the full run where the fault also affects other checks."""
        errors = validate(self.root, check=check)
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
        self.assertEqual(git(target, "rev-parse", "fixture-base"), base)
        self.assertEqual(git(target, "rev-list", "--count", "fixture-base..HEAD"), "1")
        self.assertEqual(git(target, "diff", "--name-only", "fixture-base..HEAD"), "records.py")
        with self.assertRaises(FileExistsError):
            prepare(target)

    def test_offline_checkout(self):
        self.assertEqual(validate(self.root), [])

    def test_invalid_evaluation_follow_ups(self):
        ident = "grill-adaptive-architecture-multi-turn"
        for invalid in (None, [], "a message", [""], ["  "], [1]):
            with self.subTest(value=invalid):
                self.write_json("evals/cases.json", lambda cases: next(
                    case for case in cases if case["id"] == ident
                ).update(follow_ups=invalid))
                self.errors_include(f"Invalid evaluation follow-ups: {ident}", "evaluations")

    def test_missing_required_file(self):
        (self.root / "docs/setup.md").unlink()
        self.assertEqual(validate(self.root, check="required files"), ["Missing docs/setup.md"])

    def test_missing_core_skill(self):
        (self.root / "skills/blind-review/SKILL.md").unlink()
        self.errors_include("Missing skill: blind-review")

    def test_name_must_match_folder(self):
        file = self.root / "skills/verify-outcome/SKILL.md"
        text = file.read_text(encoding="utf-8").replace("name: verify-outcome", "name: other")
        file.write_text(text, encoding="utf-8")
        self.errors_include("Invalid skill name", "skill metadata")

    def test_skill_file_needs_metadata_and_a_procedure(self):
        file = self.root / "skills/tdd/SKILL.md"
        for text in ("# No metadata\n", "---\nname: tdd\ndescription: No procedure.\n---\n\n"):
            with self.subTest(text=text):
                file.write_text(text, encoding="utf-8")
                self.errors_include(f"Missing skill metadata or procedure: {file.resolve()}", "skill metadata")

    def test_skill_metadata_needs_one_name_and_one_description(self):
        for key in ("name", "description"):
            with self.subTest(key=key):
                self.replace_in("skills/tdd/SKILL.md", f"\n{key}: ", f"\n{key}: extra\n{key}: ")
                self.errors_include(f"Expected one {key}: ", "skill metadata")

    def test_unquoted_description_cannot_contain_a_yaml_separator(self):
        self.replace_in("skills/tdd/SKILL.md", "\ndescription: ", "\ndescription: Tests: ")
        self.errors_include("Invalid skill description: ", "skill metadata")

    def test_skill_folder_needs_a_skill_file(self):
        (self.root / "skills/extra").mkdir()
        self.assertEqual(validate(self.root, check="skill folders"), [])  # An empty folder is no skill.
        (self.root / "skills/extra/notes.md").touch()
        self.assertEqual(validate(self.root, check="skill folders"), ["Expected a capability with SKILL.md: extra"])

    def test_flat_skills_only(self):
        group = self.root / "skills/extra/nested"
        group.mkdir(parents=True)
        (group / "SKILL.md").write_text("example", encoding="utf-8")
        self.errors_include("Nested skill group")

    def test_broken_reference_and_heading(self):
        file = self.root / "SYSTEM_PROMPT.md"
        with file.open("a", encoding="utf-8") as stream:
            stream.write("\n[Missing](no-such-file.md) [Missing section](README.md#no-such-heading)\n")
        errors = validate(self.root, check="links")
        self.assertTrue(any("Invalid link" in e for e in errors), errors)
        self.assertTrue(any("Missing heading" in e for e in errors), errors)

    def test_fenced_link_example_is_not_a_resource(self):
        with (self.root / "README.md").open("a", encoding="utf-8") as stream:
            fence = chr(96) * 3
            stream.write(f"\n{fence}md\n[example](fictional-file.md)\n{fence}\n")
        self.assertEqual(validate(self.root), [])

    def test_license_text(self):
        (self.root / "provenance/LICENSE-mattpocock").write_text("MIT", encoding="utf-8")
        self.errors_include("Source license", "provenance")

    def test_deleted_source_record(self):
        def omit_resource(ledger):
            row = next(r for r in ledger["files"] if r["source"].endswith("/mocking.md"))
            ledger["files"].remove(row)

        self.write_json("provenance/upstream.json", omit_resource)
        self.errors_include("source inventory", "provenance")

    def test_changed_archive_revision(self):
        self.write_json("provenance/upstream.json", lambda ledger: ledger.update(revision="0" * 40))
        self.errors_include("Review the archive revision", "provenance")

    def test_duplicate_source_record(self):
        self.write_json("provenance/upstream.json", lambda ledger: ledger["files"].append(ledger["files"][0]))
        self.errors_include("Invalid or duplicate source record: ", "provenance")

    def test_source_record_needs_a_destination_or_a_reason(self):
        def drop_disposition(ledger):
            ledger["files"][0].pop("destination", None)
            ledger["files"][0].pop("reason", None)

        self.write_json("provenance/upstream.json", drop_disposition)
        self.errors_include("Expected a destination or retirement reason: ", "provenance")

    def test_empty_retirement_reason(self):
        self.write_json("provenance/upstream.json",
                        lambda ledger: next(r for r in ledger["files"] if "reason" in r).update(reason=" "))
        self.errors_include("Empty retirement reason: ", "provenance")

    def test_source_checkout_must_hold_the_recorded_blobs(self):
        records = json.loads((self.root / "provenance/upstream.json").read_text(encoding="utf-8"))["files"]
        blobs = {row["source"]: row["blob"] for row in records}
        # This repository does not contain the pinned outside commit, so the reader is replaced.
        with patch("scripts.validate.git_blobs", lambda source, revision: blobs):
            self.assertEqual(validate(self.root, self.root, check="provenance"), [])
            blobs["LICENSE"] = "0" * 40
            self.assertEqual(validate(self.root, self.root, check="provenance"), ["Source blob mismatch: LICENSE"])

    def test_outside_skill_companions_are_part_of_the_frozen_inventory(self):
        def change_companions(ledger):
            ledger["files"] = [row for row in ledger["files"] if row["source"] != "docs/engineering/ask-matt.md"]
            next(row for row in ledger["files"] if row["source"] == "docs/productivity/handoff.md")["blob"] = "a" * 40

        self.write_json("provenance/upstream.json", change_companions)
        self.errors_include("source inventory", "provenance")

    def test_missing_migration_destination(self):
        def replace_destination(ledger):
            row = next(r for r in ledger["files"] if "destination" in r)
            row["destination"] = "../outside"
        self.write_json("provenance/upstream.json", replace_destination)
        self.errors_include("Missing migration destination", "provenance")

    def test_retired_materializer(self):
        (self.root / "scripts/materialize_upstream.py").touch()
        self.errors_include("Retired runtime dependency", "retired files")

    def test_native_package_points_to_canonical_skills(self):
        self.write_json(".codex-plugin/plugin.json", lambda p: p.update(skills="./elsewhere/"))
        self.errors_include("codex plugin must expose", "native packaging")

    def test_marketplace_cannot_redirect_to_another_checkout(self):
        self.write_json(".agents/plugins/marketplace.json",
                        lambda m: m["plugins"][0]["source"].update(path="../other"))
        self.errors_include("Marketplace entry", "native packaging")

    def test_invalid_plugin_name(self):
        for harness in ("codex", "claude"):
            with self.subTest(harness=harness):
                self.write_json(f".{harness}-plugin/plugin.json", lambda p: p.update(name="Bad Name"))
                self.errors_include(f"Invalid {harness} plugin name", "native packaging")

    def test_plugins_cannot_declare_runtime_components(self):
        for harness in ("codex", "claude"):
            file = self.root / f".{harness}-plugin/plugin.json"
            original = file.read_text(encoding="utf-8")
            for component in ("hooks", "mcpServers", "lspServers", "agents", "commands"):
                with self.subTest(harness=harness, component=component):
                    file.write_text(json.dumps(json.loads(original) | {component: {}}), encoding="utf-8")
                    self.assertEqual(validate(self.root, check="native packaging"),
                                     [f"{harness} skill package declares extra runtime components"])
            file.write_text(original, encoding="utf-8")

    def test_claude_manifest_cannot_pin_a_version(self):
        self.write_json(".claude-plugin/plugin.json", lambda p: p.update(version="1.0.0"))
        self.errors_include("Claude plugin.json pins a version", "native packaging")

    def test_claude_marketplace_must_list_the_canonical_package(self):
        self.write_json(".claude-plugin/marketplace.json", lambda m: m["plugins"][0].update(source="./skills"))
        self.errors_include("Claude marketplace must list the canonical package first", "native packaging")

    def test_claude_marketplace_needs_the_codex_marketplace_name(self):
        self.write_json(".claude-plugin/marketplace.json", lambda m: m.update(name="other-library"))
        self.errors_include("Claude marketplace must list the canonical package first", "native packaging")

    def test_nested_claude_manifest_breaks_account_sync_even_if_unlisted(self):
        path = "extras/demo/.claude-plugin/plugin.json"
        manifest = self.root / path
        manifest.parent.mkdir(parents=True)
        manifest.write_text("{}", encoding="utf-8")
        self.errors_include(f"Nested manifest {path}", "native packaging")

    def test_claude_marketplace_has_only_one_package_at_the_root(self):
        self.write_json(".claude-plugin/marketplace.json", lambda m: m["plugins"].append(dict(m["plugins"][0])))
        self.errors_include("Claude marketplace must list only the canonical package", "native packaging")

    def test_nested_manifest_respects_git_publication(self):
        git(self.root, "init", "-q")
        (self.root / ".gitignore").write_text("vendor/\n", encoding="utf-8")
        for folder in (".git/example", "vendor/local", "vendor/tracked", "untracked"):
            manifest = self.root / folder / ".claude-plugin/plugin.json"
            manifest.parent.mkdir(parents=True)
            manifest.write_text("{}", encoding="utf-8")
        git(self.root, "add", "-f", "vendor/tracked")
        errors = [e for e in validate(self.root, check="native packaging") if e.startswith("Nested manifest")]
        self.assertEqual(len(errors), 2, errors)
        self.assertTrue(any("vendor/tracked/" in e for e in errors), errors)
        self.assertTrue(any("untracked/" in e for e in errors), errors)

    def test_nested_manifest_under_source_with_trailing_slash(self):
        self.write_json(".claude-plugin/marketplace.json",
                        lambda m: m["plugins"].append({"name": "extra", "source": "./extra/"}))
        manifest = self.root / "extra/sub/.claude-plugin/plugin.json"
        manifest.parent.mkdir(parents=True)
        manifest.write_text("{}", encoding="utf-8")
        self.errors_include("inside plugin source ./extra:", "native packaging")

    def test_nested_manifest_is_relative_to_each_plugin_source(self):
        self.write_json(".claude-plugin/marketplace.json",
                        lambda m: m["plugins"].append({"name": "extra", "source": "./extra"}))
        manifest = self.root / "extra/sub/.claude-plugin/plugin.json"
        manifest.parent.mkdir(parents=True)
        manifest.write_text("{}", encoding="utf-8")
        self.errors_include("inside plugin source ./extra", "native packaging")

    def test_claude_marketplace_entry_matches_the_plugin_name(self):
        self.write_json(".claude-plugin/marketplace.json", lambda m: m["plugins"][0].update(name="other-plugin"))
        self.errors_include("Claude marketplace must list the canonical package first", "native packaging")

    def test_empty_claude_marketplace_is_a_message_not_a_crash(self):
        self.write_json(".claude-plugin/marketplace.json", lambda m: m.update(plugins=[]))
        self.errors_include("Claude marketplace must list the canonical package first", "native packaging")

    def test_claude_marketplace_entry_cannot_pin_a_version(self):
        self.write_json(".claude-plugin/marketplace.json", lambda m: m["plugins"][0].update(version="1.0.0"))
        self.errors_include("Claude marketplace entry pins a version", "native packaging")

    def test_user_invocation_policy_survives_packaging(self):
        file = self.root / "skills/implement/agents/openai.yaml"
        file.write_text("policy:\n  allow_implicit_invocation: true\n", encoding="utf-8")
        self.errors_include("Explicit invocation policy", "skill metadata")

    def test_readme_requires_the_original_diagram(self):
        doc = self.root / "README.md"
        text = doc.read_text(encoding="utf-8")
        doc.write_text(text.replace('src="docs/architecture.svg"', 'src="other.svg"'), encoding="utf-8")
        self.assertIn("README must embed docs/architecture.svg", validate(self.root, check="readme diagram"))

    def test_malformed_diagram(self):
        (self.root / "docs/architecture.svg").write_text("<svg>", encoding="utf-8")
        self.errors_include("Invalid SVG", "architecture diagram")

    def test_retired_materializer_command(self):
        file = self.root / "skills/tdd/SKILL.md"
        file.write_text(file.read_text(encoding="utf-8") + "\nRun `python3 scripts/materialize_upstream.py`.\n", encoding="utf-8")
        self.assertEqual(validate(self.root, check="retired command"),
                         [f"Retired runtime materialization command: {Path('skills/tdd/SKILL.md')}"])

    def test_undefined_triage_role(self):
        file = self.root / "skills/to-tickets/SKILL.md"
        file.write_text(file.read_text(encoding="utf-8") + "\nGive it the `waiting-on-nothing` role.\n", encoding="utf-8")
        self.errors_include("Undefined triage role in skills/to-tickets/SKILL.md: waiting-on-nothing", "triage roles")

    def test_bare_ledger_word(self):
        # Near-miss forms from the PR 12 send-back: plural, emphasis, quotes, backticks.
        for planted in ("Add it to the ledger.", "Add them to the ledgers.", "Read the _ledger_ first.",
                        'Read the "ledger" first.', "Read the `ledger` first."):
            with self.subTest(planted=planted):
                file = self.root / "skills/retro/SKILL.md"
                original = file.read_text(encoding="utf-8")
                file.write_text(original + "\n" + planted + "\n", encoding="utf-8")
                self.errors_include("Bare word ledger in skills/retro/SKILL.md", "ledger wording")
                file.write_text(original, encoding="utf-8")

    def test_glossary_may_not_allow_the_bare_word(self):
        self.replace_in("GLOSSARY.md", "is the source ledger, not this.", 'is also called the "ledger", not this.')
        self.errors_include("Bare word ledger in GLOSSARY.md", "ledger wording")

    def test_glossary_ledger_forms_pass(self):
        file = self.root / "skills/retro/SKILL.md"
        file.write_text(file.read_text(encoding="utf-8")
                        + "\nAdd a ledger entry to the failure\nledger, not the source ledger (see failure-ledger.md).\n", encoding="utf-8")
        self.assertEqual(validate(self.root, check="ledger wording"), [])

    def test_blind_gate_removal(self):
        file = self.root / "skills/blind-review/SKILL.md"
        file.write_text(file.read_text(encoding="utf-8").replace("without saying finished", ""), encoding="utf-8")
        self.errors_include("without saying finished", "policy wording")

    def replace_in(self, file, old, new):
        path = self.root / file
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def test_code_review_must_keep_its_ledger_block(self):
        self.replace_in("skills/code-review/SKILL.md", "```ledger-entry", "```text")
        self.errors_include("Missing ledger block in skills/code-review/SKILL.md", "failure ledger")

    def test_code_review_block_needs_every_reviewer_field(self):
        self.replace_in("skills/code-review/SKILL.md", "Likely cause: <guess: ...>\n", "")
        self.errors_include("lacks finder field 'Likely cause'", "failure ledger")

    def test_retro_must_start_with_the_ledger(self):
        self.replace_in("skills/retro/SKILL.md", "Look back starts with the failure ledger: ", "")
        self.errors_include("Look back starts with the failure ledger", "policy wording")

    def test_skill_field_missing_from_field_list(self):
        self.write_json("skills/code-review/references/failure-ledger-fields.json",
                        lambda data: data["ledger_entry"].pop(
                            next(i for i, f in enumerate(data["ledger_entry"]) if f["label"] == "Broke at")))
        self.errors_include("'Broke at' in the ledger-entry block", "failure ledger")

    def test_unknown_field_in_a_skill_template(self):
        self.replace_in("skills/code-review/references/failure-ledger.md",
                        "Agent and model: <agent and model>", "Agent and model: <agent and model>\nMood: <calm>")
        self.errors_include("'Mood' in the build-record block", "failure ledger")

    def test_unused_field_list_entry(self):
        self.write_json("skills/code-review/references/failure-ledger-fields.json",
                        lambda data: data["build_record"].append(
                            {"label": "Reviewer mood", "writer": "author", "required": False, "meaning": "x"}))
        self.errors_include("'Reviewer mood' in skills/code-review/references/failure-ledger-fields.json appears in no",
                            "failure ledger")

    def test_send_back_eval_grades_every_reviewer_field(self):
        def drop(cases):
            case = next(c for c in cases if c["id"] == "send-back-ledger-block")
            case["pass"] = [p.replace("Should have caught it, ", "").replace("should have caught it", "")
                            for p in case["pass"]]
        self.write_json("evals/cases.json", drop)
        self.errors_include("does not grade finder field 'Should have caught it'", "failure ledger")

    def edit_field_list(self, change):
        self.write_json("skills/code-review/references/failure-ledger-fields.json", change)

    def test_field_removed_from_list_and_format_but_named_by_retro(self):
        self.edit_field_list(lambda data: data["ledger_entry"].pop(
            next(i for i, f in enumerate(data["ledger_entry"]) if f["label"] == "Check added")))
        self.replace_in("skills/code-review/references/failure-ledger.md",
                        "Check added: <empty until a check lands>\n", "")
        self.errors_include("'Check added' in the ledger-entry block of skills/retro/SKILL.md", "failure ledger")

    def test_retro_must_keep_its_ledger_block(self):
        self.replace_in("skills/retro/SKILL.md", "```ledger-entry", "```text")
        self.errors_include("Missing ledger block in skills/retro/SKILL.md", "failure ledger")

    def test_retro_block_needs_every_retro_field(self):
        text = (self.root / "skills/retro/SKILL.md").read_text(encoding="utf-8")
        line = next(s for s in text.splitlines() if s.startswith("Aims at:"))
        self.replace_in("skills/retro/SKILL.md", line + "\n", "")
        self.errors_include("lacks retro field 'Aims at'", "failure ledger")

    def test_code_review_must_keep_word_for_word(self):
        self.replace_in("skills/code-review/SKILL.md", "word for word", "closely")
        self.errors_include("Missing policy wording in skills/code-review/SKILL.md: word for word", "policy wording")

    def test_code_review_must_keep_its_send_back_step(self):
        path = self.root / "skills/code-review/SKILL.md"
        path.write_text(path.read_text(encoding="utf-8").replace("Send-back", "Return").replace("send-back", "return"),
                        encoding="utf-8")
        self.errors_include("Missing policy wording in skills/code-review/SKILL.md: Send-back", "policy wording")

    def test_implement_must_keep_the_build_record(self):
        self.replace_in("skills/implement/SKILL.md", "build record", "summary")
        self.errors_include("Missing policy wording in skills/implement/SKILL.md: build record", "policy wording")

    def test_system_prompt_must_keep_the_no_big_reworks_rule(self):
        self.replace_in("SYSTEM_PROMPT.md", "explicit approval before you redesign", "approval before you redesign")
        self.errors_include("Missing policy wording in SYSTEM_PROMPT.md: explicit approval before you redesign, loosen or rework",
                            "policy wording")

    def test_critical_rules_cannot_be_reversed_or_deleted(self):
        file = self.root / "SYSTEM_PROMPT.md"
        original = file.read_text(encoding="utf-8")
        secrets = next(line for line in original.splitlines() if "Keep secrets outside model context" in line)
        for name, changed in (
            ("approval before reworks", original.replace("Get the user's explicit approval", "You never need the user's explicit approval")),
            ("no silent changes to agreed decisions", original.replace("Do not silently change", "Silently change")),
            ("completion needs recorded evidence", original.replace("Report completion only for recorded passes.", "")),
            ("verification and claims", original.replace("Do not claim beyond evidence.", "")),
            ("authorization and secrets", original.replace(secrets + "\n", "")),
        ):
            with self.subTest(rule=name):
                self.assertNotEqual(changed, original)
                file.write_text(changed, encoding="utf-8")
                self.errors_include(f"Critical rule changed or missing in SYSTEM_PROMPT.md: {name}", "critical rules")

    def test_garbled_text_is_reported(self):
        file = self.root / "skills/wait-what/SKILL.md"
        original = file.read_text(encoding="utf-8")
        for char in "\u2019\u00c9\u00e9\u00b7\u00a7\u00b0\u2192\u2265\u2713\u251c\U0001f600":
            # Windows-1252 leaves five bytes undefined; tools map those to control characters.
            garbled = "".join(bytes([b]).decode("cp1252", errors="ignore") or chr(b) for b in char.encode("utf-8"))
            with self.subTest(char=char):
                file.write_text(original + garbled + "\n", encoding="utf-8")
                self.errors_include("Garbled characters in skills/wait-what/SKILL.md:8", "garbled text")
        file.write_text(original + "caf\u00e9 \u2192 \u00c9t\u00e9 \u00a7 3 \u2013 \u201cna\u00efve\u201d\n", encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_the_system_prompt_cannot_grow_past_its_limit(self):
        path = self.root / "SYSTEM_PROMPT.md"
        text = path.read_text(encoding="utf-8")
        spare = SYSTEM_PROMPT_WORD_LIMIT - len(text.split())
        path.write_text(text + "\n" + "word " * spare, encoding="utf-8")
        self.assertEqual(validate(self.root, check="system prompt size"), [])
        path.write_text(text + "\n" + "word " * (spare + 1), encoding="utf-8")
        self.errors_include("over its limit", "system prompt size")

    def test_every_skill_needs_a_pointer_in_the_system_prompt(self):
        self.replace_in("SYSTEM_PROMPT.md", "[reframe](skills/reframe/SKILL.md)", "reframe")
        self.errors_include("No pointer to reframe in SYSTEM_PROMPT.md", "skill pointers")
        self.replace_in("SYSTEM_PROMPT.md", "Recommend reframe", "<!-- [reframe](skills/reframe/SKILL.md) -->")
        self.errors_include("No pointer to reframe in SYSTEM_PROMPT.md", "skill pointers")
        shutil.copytree(self.root / "skills/reframe", self.root / "skills/new-skill")
        self.errors_include("No pointer to new-skill in SYSTEM_PROMPT.md", "skill pointers")

    def test_a_pointer_may_use_any_valid_link_form(self):
        self.replace_in("SYSTEM_PROMPT.md", "(skills/reframe/SKILL.md)", "(<./skills/reframe/SKILL.md>)")
        self.assertEqual(validate(self.root, check="skill pointers"), [])

    def test_an_ordinary_rule_can_be_edited(self):
        self.replace_in("SYSTEM_PROMPT.md", "Maintain feature maps where useful.", "Maintain feature maps when useful.")
        self.assertEqual(validate(self.root), [])

    def test_orchestrate_agents_must_keep_reworks_hitl(self):
        self.replace_in("skills/orchestrate-agents/SKILL.md", "is HITL until the user approves it", "is AFK")
        self.errors_include("Missing policy wording in skills/orchestrate-agents/SKILL.md: is HITL until the user approves it",
                            "policy wording")

    def test_ledger_must_keep_big_fixes_waiting_for_the_user(self):
        self.replace_in("skills/code-review/references/failure-ledger.md", "Nobody builds it before the user approves it", "Build it when ready")
        self.errors_include("Missing policy wording in skills/code-review/references/failure-ledger.md: Nobody builds it",
                            "policy wording")

    def test_rework_areas_list_must_match_everywhere(self):
        self.replace_in("skills/code-review/references/failure-ledger.md", "shared check, process or the product's design", "shared check or process")
        self.errors_include("Missing policy wording in skills/code-review/references/failure-ledger.md: rule, setting, gate",
                            "policy wording")

    def test_field_with_unknown_writer(self):
        self.edit_field_list(lambda data: data["ledger_entry"][0].update(writer="reviewer"))
        self.errors_include("Invalid field 'Date'", "failure ledger")

    def test_duplicate_field(self):
        self.edit_field_list(lambda data: data["build_record"].append(dict(data["build_record"][0])))
        self.errors_include("Duplicate field 'Ticket'", "failure ledger")

    def test_send_back_eval_must_exist(self):
        self.write_json("evals/cases.json",
                        lambda cases: cases.remove(next(c for c in cases if c["id"] == "send-back-ledger-block")))
        self.errors_include("Missing evaluation send-back-ledger-block", "failure ledger")

    def test_unresolvable_evaluation(self):
        self.write_json("evals/cases.json", lambda cases: cases[0]["skills"].append("imaginary"))
        self.errors_include("Unknown evaluation skill", "evaluations")

    def test_duplicate_evaluation_id(self):
        self.write_json("evals/cases.json", lambda cases: cases.append(cases[0]))
        self.errors_include("Invalid or duplicate evaluation id: ", "evaluations")

    def test_evaluation_needs_a_prompt_and_a_rubric(self):
        self.write_json("evals/cases.json", lambda cases: cases[0].update(prompt=" "))
        self.errors_include("Missing evaluation prompt or rubric: ", "evaluations")

    def test_missing_evaluation_fixture(self):
        self.write_json("evals/cases.json", lambda cases: cases[0].update(id="planted", fixtures=["no-such-file.md"]))
        self.errors_include("Missing evaluation fixture in planted: no-such-file.md", "evaluations")

    def test_core_skill_needs_a_representative_scenario(self):
        def drop_retro(cases):
            cases[:] = [case for case in cases if "retro" not in case["skills"]]

        self.write_json("evals/cases.json", drop_retro)
        self.errors_include("Missing representative scenario for retro", "evaluations")

    def test_source_audit_reports_missing_checkout(self):
        self.assertTrue(any("Invalid provenance" in e for e in
                            validate(self.root, self.root / "absent", check="provenance")))


if __name__ == "__main__":
    unittest.main()
