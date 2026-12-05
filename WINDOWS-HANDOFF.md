# Windows Codex handoff

Kyle wants the local Codex thread to own the Windows checks for his instruction system. Use this branch as the shared record between that thread and ChatGPT. Tandem is under refactor. This check runs independently of Tandem.

## Where we left off

- The Windows thread reports that Codex used the existing profile to run a deliberately failing nonblank-line counter test. It saw 5 instead of 2 and correctly reported the bug. The original checker stopped while setting up a disposable profile. Another device login is unnecessary for the next check.
- A separate Linux run saw the enabled plugin skill `ai-instruction-system:verify-outcome` in the native catalog and matched its installed bytes to the checkout. That run stopped at sandbox startup before a model turn. It supplies no Windows session evidence.
- The instruction checkout used for those tests was `b6271fb4d36f075dc1a4fe9a281c67ef7712d45d`. Tandem's separate integration work is tracked in [PR 185](https://github.com/kylecoogan/tandem/pull/185).
- The unanswered question is what a resumed Windows Codex conversation does after its project's `AGENTS.md` changes between turns. A fresh conversation in the same project provides the comparison. Global prompt updates and edits during a running turn are outside this experiment.

## Next action on the PC

1. Check whether the local thread has already completed the A/B experiment. If it has a report containing the initial, resumed, and fresh observations, interpret that report first. A standalone fixture test or a setup-error report leaves the question open.
2. If a run is needed, fetch `handoff/windows-codex` from this private repository and use a separate worktree for the branch so the current checkout and local edits stay in place. The updated checker is included at `scripts/native_codex_check.py`. Use the existing signed-in Windows Codex profile and the Python 3.11+ interpreter that works on the PC. From the new worktree in PowerShell:

   ```powershell
   $report = Join-Path $env:TEMP ("native-codex-" + [guid]::NewGuid() + ".json")
   py -3 scripts/native_codex_check.py . --existing-profile --out $report
   Get-Content -Raw $report
   ```

   This mode exercises the skill through an explicit file path. The separate receipt experiment writes project instructions under a disposable Git project, starts a conversation under A, changes the rule to B, resumes the original conversation by ID, and starts a fresh conversation. Codex records those sessions in the current profile.
3. Check `turn_completed` and `receipt_seen` for each turn, `matches_prior_session` for the resume, and `fresh_session_distinct_from_initial` for the fresh session. Initial A and fresh B are the controls. If both controls and session identity checks hold, report whether the resumed conversation followed A or B. A missing receipt, failed turn, or broken control leaves that conclusion open.
4. Replace the pending line below with a short dated result on this same branch and push that one-file update. Include the CLI version, the three receipts, the session-identity checks, and any blocker. Keep the raw JSON on the PC. That branch update lets the other thread independently read the result.

## Windows result

Pending. The local thread has reported the bug-catching behavior. No A/B observations have been relayed yet.

## Suggested skills

Use `verify-outcome` to tie the claim to the three observed replies. Use `diagnosing-bugs` if the existing-profile run stops before those replies.
