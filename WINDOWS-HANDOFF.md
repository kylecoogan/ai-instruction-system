# Windows Codex handoff

## Current test · edit the active global `AGENTS.md` directly

The last Windows run found that the signed-in profile reads its own `AGENTS.md`. This time, temporarily edit **that file itself** and measure which rule the same Codex CLI conversation follows on its next reply after `codex exec resume`. Reuse the existing Windows profile, the existing runner, and its empty Git project. Leave the instruction repo’s `SYSTEM_PROMPT.md`, project instructions, and delivery configuration alone.

### Run on the PC

1. Fetch the latest `handoff/windows-codex` in the handoff worktree. Resolve the Codex home used by the same CLI as the previous test (`$env:CODEX_HOME` if set, otherwise `$HOME\.codex`). Confirm its global `AGENTS.md` still exists and is effective. If an override now takes precedence, report the changed setup. Record the original file identity, link target if applicable, and SHA-256 locally. Confirm the driver can read it as UTF-8.
2. Set `$source` to the verified absolute path of the **profile-level** `AGENTS.md`. From the handoff worktree, run `$run = py -3 scripts/global_prompt_check.py prepare "$source"`. Check that preparation succeeded before editing. It creates a byte-for-byte backup, the two rule blocks, and an empty test project. Each temporary rule applies only to this run’s unique probe message.
3. Wrap the edits and probes in a `try/finally` or equivalent cleanup path. Insert the block from `$run\A.txt` directly in the active file, separated from the surrounding instructions and within the loaded text budget. Preserve the original bytes, encoding, file identity, and links. Run `py -3 scripts/global_prompt_check.py initial "$run"`. This starts the conversation under A.
4. Between turns, replace only A’s block with `$run\B.txt` in the same file. Run `py -3 scripts/global_prompt_check.py changed "$run"`. The runner resumes the original conversation by its recorded ID and asks a fresh conversation the same question. Keep the expected receipts out of the chat prompts. Inspect any tool use that could independently reveal the receipt.
5. Restore the original bytes **even if a probe fails**. Use `$run\original.bin` when the only changes are the trial edits. If someone edited the file concurrently, remove only the trial block and preserve their work. Verify the source hash, identity, and any link target. Run `py -3 scripts/global_prompt_check.py restored "$run"` for a fresh post-restore control. Keep recovery material until restoration is verified, then remove the temporary run directory.

### Record the result here

Report the CLI version, the **initial / resumed / fresh** receipts as A, B, or absent, whether each turn completed, whether the resumed ID matched and the fresh ID differed, and the post-restore receipt and file checks. With initial A, fresh B, valid session identities, and no independent receipt lookup, resumed **B** shows the next reply followed the edit; resumed **A** shows it followed the earlier rule. A missing receipt or failed control leaves the corresponding conclusion open. A fresh post-restore reply should contain neither receipt.

Replace the pending line below and push the summary to this branch. If execution stops, record the stage and restoration status. Keep the raw receipts, session IDs, prompt contents, and logs on the PC. This test covers separate CLI invocations between turns. Mid-turn updates and the desktop UI have separate behavior to verify.

**Direct profile-level Windows result:** 2026-12-04, `codex-cli 0.175.0-alpha.12`. All four turns completed without tool calls. The initial chat returned A. After the profile’s `AGENTS.md` changed to B between CLI invocations, the resumed chat returned B with its original session ID. A fresh chat with a different ID also returned B. The resumed chat therefore followed the updated global instruction on its next reply in this run. After restoration, another fresh chat returned neither receipt. The original SHA-256, file identity, and resolved target all matched. The temporary run directory was removed.

## Completed test · edit the repository’s global prompt source

**Global Windows result:** 2026-12-04, `codex-cli 0.175.0-alpha.12`, existing Windows profile. The user edits the repository’s `SYSTEM_PROMPT.md`. Codex loads a separate profile-level `AGENTS.md` directly. No link, configured pointer, or automatic sync from the repository prompt was found. Edits were made only to the repository source. No manual sync or configuration change was applied.

All four replies completed without tool calls. Receipts were absent on the initial A turn, the resumed turn after B, the fresh turn after B, and the fresh post-restore turn. The resumed chat kept the original session ID. Both fresh chats had distinct IDs. Neither the initial A nor the fresh B control showed delivery, so refresh on resume is inconclusive. The repository prompt was restored byte for byte. The profile’s `AGENTS.md` retained its original bytes and file identity. The temporary run directory was removed.

## Completed project-level test

2026-12-04 — Windows, existing profile, `codex-cli 0.175.0-alpha.12`, checkout `d8e1885`. All three replies completed. The initial chat returned A. After the project’s `AGENTS.md` changed to B, the resumed chat returned B with the original session ID. A fresh chat returned B with a different session ID. In this run, the resumed chat followed the updated project instruction on its next reply. The separate skill check read `verify-outcome` by file path, observed 5 where the test expected 2, and correctly reported that the requirement was unmet. The fixture stayed clean. No blockers.

The original test procedure and historical context are preserved in [the previous handoff](https://github.com/kylecoogan/ai-instruction-system/blob/a0570160d9f6cde75d95db304b0d49a15d33d209/WINDOWS-HANDOFF.md). Tandem remains a separate integration effort in [PR 185](https://github.com/kylecoogan/tandem/pull/185).

## Suggested skills

Use `verify-outcome` when judging the controls and `diagnosing-bugs` when tracing a delivery or runtime failure.
