# Windows Codex handoff

## Current status

The Windows PC acceptance run below confirmed that a repository edit reached the signed-in Codex profile and the resumed conversation followed it. The trial watcher was stopped after restoration.

The polling failure was reproduced at the same read on a hosted Windows runner. The regression test now waits on the synchronized `check` operation and verifies the delivered bytes once it is current. A brief Windows sharing conflict retries the full sync from the latest source and personal rules. An ordinary access denial still surfaces. Both the CLI and its checker use the resolved checkout path for section ownership.

At commit `cd14aaf`, all seven profile tests passed on Windows Server 2022 in each of three consecutive runs, including a real file handle held open during replacement. Linux validation also passed. These checks used disposable profiles. [Original failing Windows job](https://github.com/kylecoogan/ai-instruction-system/actions/runs/47490989526/job/145583424306) · [Passing Windows job](https://github.com/kylecoogan/ai-instruction-system/actions/runs/47491251973/job/145584264871)

## Completed test · deliver a repository edit to the active profile

Previous Windows runs established two facts. A resumed CLI conversation followed an edit to the active profile’s `AGENTS.md`. Editing the repository’s `SYSTEM_PROMPT.md` alone never reached that profile. Test the complete path using the same signed-in Windows profile and the **actual checkout Kyle edits**. The handoff worktree supplies the tools. Record the Windows result on this branch.

### Delivery tool

`scripts/sync_codex_profile.py` mirrors the local source into a marked section of the effective global `AGENTS.md`. Personal content follows the section. The tool records which checkout owns the section and detects edits inside it. It includes the checkout path so Codex can resolve relative instruction links. Commands take a source path; `--codex-home` optionally selects a profile. The default is the current Codex home.

| Command | Effect |
| --- | --- |
| `check` | Compares source and destination. `current` exits 0, `stale` exits 1. |
| `apply` | Delivers the current local source once. A second apply with identical inputs leaves the file as it is. |
| `watch` | Runs in the foreground and delivers a source version after two identical reads roughly one second apart. An editor save or Git pull can change the local source. Remote-only edits first require a local pull. |
| `remove` | Removes the owned section, retaining the personal content outside it. |

### Windows acceptance run

1. Fetch this branch in the existing handoff worktree. First run `py -3 -m unittest discover -s tests -p test_sync_codex_profile.py -v` on Windows. Confirm the intended profile, precedence, and source path outside the handoff worktree. Save the original bytes and hashes of the source and profile privately. Check whether the profile already contains a managed section. Preview `apply` against a temp Codex home containing a copy of the profile; confirm one section, intact personal rules, and that the combined content fits the actual Codex instruction budget.
2. Set `$source` to the real checkout’s `SYSTEM_PROMPT.md`. Run `$run = py -3 scripts/global_prompt_check.py prepare "$source"`. Launch `py -3 scripts/sync_codex_profile.py watch "$source"` in a separately managed process; retain its process handle so it can be stopped during cleanup. Use the same Codex home and Python for all phases. The edits in the following steps go **only into the repository source**. Use a `try/finally` around all live edits.
3. Insert `$run\A.txt` into the source. After saving, poll `py -3 scripts/sync_codex_profile.py check "$source"` until it reports `current`. Bound the wait and inspect the watcher if delivery fails. Run `py -3 scripts/global_prompt_check.py initial "$run"`. Replace only A’s block with `$run\B.txt`. Wait for `current` again. Run `py -3 scripts/global_prompt_check.py changed "$run"`. Do not manually copy either revision into the profile, call `apply` during these two measurements, or supply a receipt in chat.
4. Restore the source and verify the watcher delivers the restoration. Stop that watcher even on error. If this trial introduced the managed section, run `py -3 scripts/sync_codex_profile.py remove "$source"`. If there was an existing section, restore its exact pre-test state. Preserve concurrent personal edits and flag any hash mismatch for review. Run `py -3 scripts/global_prompt_check.py restored "$run"` and compare both files with their original bytes. Atomic replacement can change the profile’s file ID; report it separately from byte restoration. Remove private recovery material only after verifying cleanup. A trial does not enable startup at sign-in.
5. Post the Windows CLI version, both delivery checks, the initial/resumed/fresh receipts as A/B/absent, session identity checks, and cleanup. For success, require initial A, resumed B under the same ID, fresh B under a different ID, and a fresh reply with neither receipt after restoration. Inspect unexpected tool use before attributing receipts to automatic delivery. If a step fails, report it and the restoration state. Keep personal paths, original instructions, and session IDs local.

**Repo-to-profile Windows result:** 2026-12-04, `codex-cli 0.175.0-alpha.12`. The live acceptance run passed. The watcher delivered both local `SYSTEM_PROMPT.md` edits into the active profile’s `AGENTS.md`: `check` reported `current` for A and B. The initial chat returned A. After the edit, the resumed chat returned B with the original session ID, and a fresh chat returned B with a different ID. All four replies completed without tool calls. The fresh post-restore reply contained neither receipt.

The watcher also delivered the restored source (`current`). It was stopped, and the trial section and recovery files were removed. Both files matched their original SHA-256 hashes. The source kept its file ID. Atomic replacement changed the profile file ID while preserving its path and original personal content.

Windows unit tests: 3 of 4 passed on each of two runs. In `test_watcher_reads_replacement_file_and_leaves_source_alone`, the test’s polling read of the disposable profile raised `PermissionError: [Errno 13] Permission denied` at line 95 on both runs.

## Completed test · edit the active global profile directly

**Direct profile-level Windows result:** 2026-12-04, `codex-cli 0.175.0-alpha.12`. All four turns completed without tool calls. The initial chat returned A. After the profile’s `AGENTS.md` changed to B between CLI invocations, the resumed chat returned B with its original session ID. A fresh chat with a different ID also returned B. The resumed chat therefore followed the updated global instruction on its next reply in this run. After restoration, another fresh chat returned neither receipt. The original SHA-256, file identity, and resolved target all matched. The temporary run directory was removed.

## Completed test · edit the repository’s global prompt source

**Global Windows result:** 2026-12-04, `codex-cli 0.175.0-alpha.12`, existing Windows profile. The user edits the repository’s `SYSTEM_PROMPT.md`. Codex loads a separate profile-level `AGENTS.md` directly. No link, configured pointer, or automatic sync from the repository prompt was found. Edits were made only to the repository source. No manual sync or configuration change was applied.

All four replies completed without tool calls. Receipts were absent on the initial A turn, the resumed turn after B, the fresh turn after B, and the fresh post-restore turn. The resumed chat kept the original session ID. Both fresh chats had distinct IDs. Neither the initial A nor the fresh B control showed delivery, so refresh on resume is inconclusive. The repository prompt was restored byte for byte. The profile’s `AGENTS.md` retained its original bytes and file identity. The temporary run directory was removed.

## Completed project-level test

2026-12-04 — Windows, existing profile, `codex-cli 0.175.0-alpha.12`, checkout `d8e1885`. All three replies completed. The initial chat returned A. After the project’s `AGENTS.md` changed to B, the resumed chat returned B with the original session ID. A fresh chat returned B with a different session ID. In this run, the resumed chat followed the updated project instruction on its next reply. The separate skill check read `verify-outcome` by file path, observed 5 where the test expected 2, and correctly reported that the requirement was unmet. The fixture stayed clean. No blockers.

The original test procedure and historical context are preserved in [the previous handoff](https://github.com/kylecoogan/ai-instruction-system/blob/a0570160d9f6cde75d95db304b0d49a15d33d209/WINDOWS-HANDOFF.md). Tandem remains a separate integration effort in [PR 185](https://github.com/kylecoogan/tandem/pull/185).

## Suggested skills

Use `verify-outcome` when judging the controls and `diagnosing-bugs` when tracing a delivery or runtime failure.
