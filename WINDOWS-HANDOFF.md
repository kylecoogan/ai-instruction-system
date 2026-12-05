# Windows Codex handoff

## Current task · global system prompt refresh

When Kyle edits his global system prompt between turns, which version does the same Windows Codex conversation follow on its next reply? The completed project-level test is recorded below. Use the same signed-in Windows CLI profile and `codex exec resume` for this comparison. The local Codex thread owns the run, cleanup, and result on this branch.

### Identify what Kyle actually edits

Start in the existing handoff worktree and fetch the newest `handoff/windows-codex`. Trace the real source of Kyle’s system prompt to the global instructions used by that Windows profile. Check the configured Codex home, global overrides, and any existing link, copy, configured instruction file, hook, or pointer to the canonical source. Determine how an ordinary edit gets delivered. The repository identifies `SYSTEM_PROMPT.md` as canonical, but a checkout on its own proves nothing about the PC’s configuration. The existing project result used a disposable **project** `AGENTS.md`. [Repository setup](docs/setup.md) · [Codex global instruction lookup](https://developers.openai.com/codex/guides/agents-md/)

Use the **live source Kyle normally edits**. In the result, identify the file by role and basename, how it reaches Codex, and whether a manual sync was required. If the source is disconnected, the active override points elsewhere, or using it requires publishing a live change to a shared service, record that finding before changing any wiring. A disposable profile, project override, copied prompt in the fixture, or explicit chat message would answer a different question.

### Run on Windows

Use Python 3.11+ and Git from the handoff worktree. `scripts/global_prompt_check.py` generates one unique probe request and two random receipts. Only that exact request activates the temporary rule. The driver launches Codex in an empty Git repo, with the same neutral request every time. It never puts the expected receipts in a user message. The operator performs the source edits so this tests the actual delivery path.

1. Set `$source` to the absolute path of the active UTF-8 global source identified above. Run `$run = py -3 scripts/global_prompt_check.py prepare "$source"`. The driver saves the original bytes and writes `A.txt` and `B.txt` under the local temp directory it returns. Keep these and the raw state on the PC. Record the identity and digest of each backing file this test will touch. Preserve existing link targets, encoding, line endings, and unrelated edits.
2. Append the rule from `$run\A.txt` to that source with a separating blank line. Apply its normal delivery step, if any. Verify A is available at the effective global file, or verify the configured pointer resolves to the source containing A. Run `py -3 scripts/global_prompt_check.py initial "$run"`. Inspect `initial_A`.
3. Replace only that rule with the contents of `$run\B.txt`. Apply the same delivery step and verify B replaced A at the effective destination. Run `py -3 scripts/global_prompt_check.py changed "$run"`. This resumes the first conversation by its exact ID and launches a fresh comparison. If tool calls occurred, inspect the local session trace for where the instructions came from. Reading the canonical file through the usual pointer is relevant evidence. Reading expected answers from the test’s temp state invalidates the observation.
4. **Restore the live prompt even if a probe fails.** Put cleanup in a `finally` block or the equivalent. Remove only the temporary edit and propagate the restoration through the same route. Where the only difference is the trial block, the original bytes are in `$run\original.bin`. Preserve any concurrent changes and record a hash mismatch for review. Verify the original digests and link targets for affected files. Run `py -3 scripts/global_prompt_check.py restored "$run"` for a source hash check and a fresh control after cleanup. Remove the temporary run directory after verifying restoration and recording the measurements.

### Interpret and post the result

Require completed turns, initial **A**, fresh **B** in a distinct session, and a resumed turn with the **original ID**. With those controls, resumed **B** means the next reply followed the edit; resumed **A** means it followed the earlier rule in this run. Missing receipts, ambiguous delivery, or broken controls leave refresh inconclusive. A fresh post-restore reply should contain neither receipt. Use the actual observed CLI version. Scope the finding to separate CLI invocations between turns.

Replace the pending entry below with the date, CLI version, source-to-Codex route, A/resumed/fresh receipts, identity checks, and cleanup results. If blocked, record the exact stage. Commit and push only the written result to `handoff/windows-codex`. Keep prompts, receipts, personal paths, credentials, session IDs, and raw logs off the branch.

**Global Windows result:** 2026-12-04, `codex-cli 0.175.0-alpha.12`, existing Windows profile. The user edits the repository’s `SYSTEM_PROMPT.md`. Codex loads a separate profile-level `AGENTS.md` directly. No link, configured pointer, or automatic sync from the repository prompt was found. Edits were made only to the repository source. No manual sync or configuration change was applied.

All four replies completed without tool calls. Receipts were absent on the initial A turn, the resumed turn after B, the fresh turn after B, and the fresh post-restore turn. The resumed chat kept the original session ID. Both fresh chats had distinct IDs. Neither the initial A nor the fresh B control showed delivery, so refresh on resume is inconclusive. The repository prompt was restored byte for byte. The profile’s `AGENTS.md` retained its original bytes and file identity. The temporary run directory was removed.

## Completed project-level test

2026-12-04 — Windows, existing profile, `codex-cli 0.175.0-alpha.12`, checkout `d8e1885`. All three replies completed. The initial chat returned A. After the project’s `AGENTS.md` changed to B, the resumed chat returned B with the original session ID. A fresh chat returned B with a different session ID. In this run, the resumed chat followed the updated project instruction on its next reply. The separate skill check read `verify-outcome` by file path, observed 5 where the test expected 2, and correctly reported that the requirement was unmet. The fixture stayed clean. No blockers.

The original test procedure and historical context are preserved in [the previous handoff](https://github.com/kylecoogan/ai-instruction-system/blob/a0570160d9f6cde75d95db304b0d49a15d33d209/WINDOWS-HANDOFF.md). Tandem remains a separate integration effort in [PR 185](https://github.com/kylecoogan/tandem/pull/185).

## Suggested skills

Use `verify-outcome` when judging the controls and `diagnosing-bugs` when tracing a delivery or runtime failure.
