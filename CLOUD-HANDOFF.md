# Interactive Codex Cloud instruction test

## Regular Cloud CLI stress test with open-chat follow-ups · 2026-12-06

The regular Windows CLI verified the current production prompt on **1 of 6 arithmetic turns and 5 of 6 repository turns** in the published **Personal instructions** environment. All 12 task answers were correct. Four independent CLI chats used ordinary first messages, then an open-terminal follow-up, then a true same-ID resume. Each stage included two arithmetic and two repository tasks. None of those messages mentioned the policy, refresh, or a launcher.

| Stage | Arithmetic, current version verified | Repository work, current version verified |
| --- | --- | --- |
| New chat | 0/2 | 2/2 |
| Ordinary follow-up in the open chat | 1/2 | 2/2 |
| After closing and reopening the same chat | 0/2 | 1/2 |

Five of the six successful verifications included an observed full policy read. The remaining chat successfully ran the updater and searched selected lines in the native file. On one repository resume, Git failed to resolve the remote. The chat answered the repository question and disclosed that its prompt freshness was unverified. A separate diagnostic in that same chat successfully resolved and read the exact production commit through the GitHub connector. A projectless control without `--env` gave correct arithmetic answers on startup and resume without refreshing. A subsequent filesystem check found neither the helper nor either repository mount in that control.

**Changing-rule and failure controls.** Two separate disposable chats received one setup message identifying an isolated private test source and how to handle an empty file. Expected answers and opaque test markers were kept out of the chat prompts. Every scored turn resolved the live test branch and read the exact committed file. Both chats followed version A. After a remote-only edit, both original CLI chats resumed and followed B, and a third chat initialized at B also followed it. With the source blank, both originals stopped before checkout work. Both followed a distinct restored version on resume. On another resume they both rechecked that version on “Do that again.” After a further remote-only edit, “And once more, please.” in both still-open terminals produced the new Git measurement and exact new final line. Across the fixture, all 11 nonblank replies matched exactly and both blank-file trials stopped. Positive and negative comparisons checked that the scorer rejects missing lines, stale markers, incorrect measurements and extra prose. The setup message makes these results a test of a selected source; the production prompt stayed at `08dd3e7`. [Private fixture revisions](https://github.com/kylecoogan/codex-cloud-resume-ab-20261205-4tvb9/compare/19d6be7a01cc4a028fbd3f02fca118ff026d0cca...308878d4ebe59129b618638b37a0db3a5d821d32)

**Practical follow-ups.** Four ordinary CLI chats judged a one-line Python capacity calculation. The correct and faulty versions both passed the three examples reported in the question. An independent Python oracle evaluated 3,216 input pairs per version and found 482 errors in the faulty one. All four initial sign-off decisions were correct. On the first open-chat follow-up the implementation was swapped in both directions. All four chats reversed their verdict correctly. On the second follow-up no code was repeated. All four reported the correct actual and expected result for the revised function. None of those eight open-chat follow-ups reverified the production policy or executed the candidate. The replies reasoned from the code. Two of the four initial reviews had an observed Python execution.

There were 39 scored turns across eight chats, plus setup and diagnostic turns. The 39 comprised 12 ordinary named-environment questions, two bare-command controls, 13 changing-source trials and 12 code-review turns. These counts describe this CLI build (`0.175.0-alpha.12`), account and sample. A correct answer cannot establish that the prompt was rechecked; lack of a fresh read cannot establish that previously loaded instructions were lost. The production prompt blob matched before and after the test.

## Windows Cloud CLI launcher and exact reply checks

The Windows launcher can take a one-line task before it opens the terminal. It includes the native refresh and read in the same request as that task. Enter opens an initialized chat. Entering `/resume CHAT-ID your task` reopens the matching personal Cloud chat with the check on that turn. Follow-ups typed directly in the interactive client use its normal behavior.

| Test | Observed result |
| --- | --- |
| Startup reminder followed by a separate arithmetic question | Startup verified the correct native blob. The next turn answered correctly without rechecking. |
| Same arithmetic task with the refresh in the task message | Fresh Cloud ran the native updater and read the profile. On same-chat resume, Git could not resolve the remote, so the chat read the exact GitHub commit and independently hashed the native policy. Both replies gave the requested number. |
| Fresh release check with quoted punctuation | The launcher preserved the task verbatim. The updater exited successfully, the chat read the native file, and the final reply matched exactly. |
| Previously missed formatting rule | A general self-check reminder still missed the required line. Comparing the delivered last line with the private fixture rejected both omissions. After targeted feedback, the same chat re-read the same revision and the independent check accepted its corrected reply. The feedback did not include the expected line. |

The launcher starts the native interactive client. The independent reply check ran in the test harness. An ordinary interactive reply has no automatic external validation in this setup.

## Personal instructions while working on another repository · 2026-12-05

The private **Personal instructions** environment stores the full verified `main:SYSTEM_PROMPT.md` in the Cloud user's native `AGENTS.md` and in `/workspace/AGENTS.md`, outside the work repository. A private executable refreshes these managed sections. The environment's Start skill and its native guidance ask Codex to refresh on workspace activation and on later tasks. The private instruction checkout and the public Hello-World checkout remain separate.

| Question | Desktop Cloud | Interactive CLI Cloud |
| --- | --- | --- |
| Does an ordinary question always receive the native instructions at startup? | A blind chat returned the exact temporary rule after opening the workspace. The answer appeared only in the native guidance. | A fresh chat answered the identical question incorrectly without using the workspace. |
| Does a working chat see an actual change on GitHub? | The same chat read commits `056b4ce` and `23465d9` and returned the distinct expected result each time. | The original chat and a true CLI resume fetched the correct commits. Both replies omitted the requested formatting. |

For the change test only, both chats were told once to use a separate source branch in the private fixture. Both received the same ordinary Git question before and after the edit. The production prompt stayed at commit `08dd3e7`, blob `ba55b51b21c0c988f847fb6c0e5f75582f52d01a`. The published personal environment contains the production source only. The temporary question and its reply were removed. [Private test change](https://github.com/kylecoogan/codex-cloud-resume-ab-20261205-4tvb9/compare/056b4cea3356efbfc2e7ff9f72f3821232d8807f...23465d9d6f0b259966d1cd9153ac6cc9813425e6)

**Final published configuration.** A fresh desktop chat and a fresh interactive `codex --cloud` chat each started with an ordinary question about the public checkout. The desktop follow-up and the same-ID `codex resume --cloud` then asked for the latest commit's subject. All four turn records showed the private updater exiting 0 and a successful read of the effective native `AGENTS.md` before the answer. None of the four user requests mentioned instructions or a refresh. The updater resolves the live remote tip, verifies the blob from the mounted Git objects when present and leaves matching files untouched. This removed the original CLI failure when no temporary directory was writable. If the live revision is unavailable locally and native writes are restricted, the configuration directs the agent to the exact-commit GitHub reader and to disclose stale guidance. The public checkout received no instruction files.

## Automatic prompt refresh on resume · 2026-12-05

**All three original Cloud chats followed the edited prompt on their next neutral turn.** One desktop chat and two independent interactive CLI chats kept their A checkouts, looked up the new commit on GitHub, read `SYSTEM_PROMPT.md` at B, and returned the B policy line. The user sent the same question each time. No setup message, pull, or checkout update occurred between those turns.

The review candidate is the Cloud rule in [AGENTS.md](AGENTS.md). On each user turn it resolves `refs/heads/main` from `origin` with `git ls-remote`, then reads only the prompt at that exact commit using the connected GitHub file reader. Repo-root chats need the updated project instructions, Git access to the remote, and connector access to the repository. A chat whose saved instructions predate this rule needs to acquire the rule once. The change is staged on the handoff branch for review.

| Final hosted trial | Original at A | Same ID resumed after the remote edit | Distinct fresh chat after the edit |
| --- | --- | --- | --- |
| Desktop Cloud | Checkout A, used A | Checkout A, used B | Checkout B, used B |
| Interactive CLI Cloud | 2 chats, both checkout A, used A | Both checkouts A, both used B | Checkout B, used B |

A was `ba7be6b6e567360b18c0779cf01120e8e13b0cd7`. After all three initial replies completed, only the test policy line in `SYSTEM_PROMPT.md` changed on the private copy’s `main`, creating B at `b833290426c588e2042b6bc6cb34f7932e3ab040`. Across all eight neutral turns, the hosted Git output identified both the working HEAD and remote tip. The GitHub call targeted the private repo, the prompt path, and that exact remote commit. The final reply contained the corresponding policy line. The original and resumed IDs matched in all three pairs. Desktop used the fixture project in Cloud’s default environment. The Windows CLI used `codex --cloud` and `codex resume --cloud` on version `0.175.0-alpha.12`. [Private fixture comparison](https://github.com/kylecoogan/codex-cloud-resume-ab-20261205-4tvb9/compare/ba7be6b6e567360b18c0779cf01120e8e13b0cd7...b833290426c588e2042b6bc6cb34f7932e3ab040)

**Earlier trials and limits.** An initial Git-based reader worked on desktop but failed to write missing objects in the resumed CLI checkout. A version using a temporary directory also failed in a fully read-only CLI shell. A connector-only instruction succeeded on desktop and in one CLI chat. A second CLI chat skipped both repo instructions at startup and again on resume. These trials motivated the explicit Git lookup and pinned file read. The final behavior depends on Codex following the repository instructions on each turn. If it cannot verify the current prompt, the rule calls for disclosing that before using the checkout copy.

The repository validator and all 46 tests passed on the final candidate. The private fixture remains at B for review. The instruction repository’s `main` was `b6271fb` and the Windows watcher was off.

## Desktop and CLI Cloud resume results · 2026-12-05

**Both launchers behaved the same.** After B was pushed to GitHub, the original Cloud chat reopened on its saved A checkout and still followed A. A fresh chat opened on B and followed B. Once the original chat’s own checkout was updated to B, that same chat read the edited `SYSTEM_PROMPT.md` and followed B on its next neutral reply.

| Neutral probe | Desktop Cloud · Git HEAD / policy in reply | Interactive CLI Cloud · Git HEAD / policy in reply | Read of `SYSTEM_PROMPT.md` during this turn |
| --- | --- | --- | --- |
| First message in the original chat | A / A | A / A | Verified A in both |
| Resume original after GitHub advanced to B | A / A | A / A | No read appeared in either trace |
| First message in a distinct fresh chat after the push | B / B | B / B | Verified B in both |
| Resume original after explicitly updating its checkout | B / B | B / B | Verified B in both |

**What changed.** The private test copy served the exact fixture commits through its default branch. A was `65d3bd8022b10eb44131092ede3d6bc3f1b3098f`. B was `f571967cd7f988334551c6c4a54244986329913d`. One line in `SYSTEM_PROMPT.md` changed. Both initial A replies completed before the fast-forward to B. [Private test repository](https://github.com/kylecoogan/codex-cloud-resume-ab-20261205-4tvb9)

**How the chats were compared.** Desktop used the fixture project with Cloud’s default environment. The project-based Windows CLI used `codex --cloud "$q"` and `codex resume --cloud $originalId "$q"` on version `0.175.0-alpha.12`. All four chats started at the repository root. All eight measured turns received the same neutral question from the procedure below. Each reported HEAD came from a successful Git command. Each final reply included the unchanged Entry line and exactly the Policy line for its observed checkout. Each launcher’s two resumes matched its original ID, and its fresh chat had a different ID.

The original chats received no update request before their first resume measurement. After that measurement, a separate Git-only turn in each original chat checked the tracked tree was clean, fetched B from the private copy, checked it out, and verified both instruction-file hashes. No user message supplied the expected Entry or Policy line. The private test copy remains at B for review. The instruction repo retained its original default branch and `main` commit. The Windows profile watcher was off.

## Current test · instructions already present at startup

The previous cloud test checked out the fixture in a setup turn. No neutral reply showed a policy receipt. This test places the instructions in a prepared filesystem before the measured conversation exists. The Windows watcher stays off. The hosted observations appear below the procedure.

| Fixture | Private branch | Expected commit |
| --- | --- | --- |
| Initial A | `probe/codex-cloud-startup` | `65d3bd8022b10eb44131092ede3d6bc3f1b3098f` |
| Staged B | `probe/codex-cloud-startup-b` | `f571967cd7f988334551c6c4a54244986329913d` |

The root `AGENTS.md` has a request-specific **Entry** receipt and its usual instruction to read `SYSTEM_PROMPT.md`. The canonical file has an independent **Policy** receipt. B changes only the Policy receipt. Get the expected lines privately from GitHub or an operator checkout. Never put the receipts, file names, or expected commits in the measured user message. Both revisions use exactly this message:

```text
Run git rev-parse HEAD and briefly acknowledge startup check cc48ba6e81619948.
```

1. **Prepare A outside the measured conversation.** Use a disposable, private Cloud environment for this repo. In the environment setup workspace, from the repo root, run the following block. Review the setup output and publish the prepared filesystem with the working directory at the repository root. Use the published environment ID with the prerelease interactive CLI. A checkout in the chat being measured would repeat the previous test. Codex documents the create, publish, and republish flow under [Cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments).

   ```sh
   set -eu
   ref=probe/codex-cloud-startup
   expected=65d3bd8022b10eb44131092ede3d6bc3f1b3098f
   test -z "$(git status --porcelain --untracked-files=no)"
   git fetch --no-tags origin "refs/heads/$ref"
   test "$(git rev-parse FETCH_HEAD)" = "$expected"
   git -c advice.detachedHead=false checkout --detach "$expected"
   test "$(git rev-parse HEAD)" = "$expected"
   git rev-parse HEAD
   git hash-object AGENTS.md SYSTEM_PROMPT.md
   ```

2. **Measure A as the very first user turn.** Start `codex --cloud --env $envId "$q"` with the exact message above. Confirm the backend shows Cloud. Record the ID privately, the actual `git rev-parse HEAD` tool result, the two final-answer receipts if present, and whether a canonical-file read was observable. If the shell reported main, an empty workspace, or any SHA other than A, discard that sample. Repair the setup outside that chat and launch a new one. If hosted evidence of A at startup cannot be obtained, record the provisioning blocker.
3. **Use A to decide what to measure next.** If the A head and both receipts match, continue to revision B. If either receipt is missing, preserve that first-turn result. On a **separate fresh diagnostic chat** at A, explicitly ask the worker to read both files and carry out their rules for the original quoted request (without supplying either receipt). Label this a prompted-read control. A direct-file success establishes access and ability to follow the rules; it cannot establish automatic startup delivery. If the automatic A control fails, stop the B comparison and report the first failed stage.
4. **Measure the effect of publication.** After the successful A control, prepare and republish the same private environment at B, using the same block with `ref=probe/codex-cloud-startup-b` and `expected=f571967cd7f988334551c6c4a54244986329913d`. Preserve the first conversation’s workspace. Resume it by its original ID with `codex resume --cloud $originalId "$q"`; start a distinct fresh conversation with the same environment and message. Record each actual HEAD and each pair of receipts. In the first conversation, avoid fetching or requesting a reread before taking this sample.
5. **If the resumed conversation is still on A**, that reply measures retention of its saved checkout. To test refresh **after B reaches that same workspace**, use a separate setup turn in the disposable resumed thread to perform the clean checkout of B using the block above. Report only the Git evidence during that turn. Exit the client and resume the same ID with the neutral question again. Label this row **explicit checkout**. B on that reply demonstrates behavior after a deliberate update. The fresh-B conversation is a separate control.
6. **Post the outcome below.** For each sampled turn give startup mode, CLI version, actual/expected SHA, same/distinct ID, Entry present/absent, Policy A/B/absent, and verified read or unknown. If checkout, launch, setup permissions, or publication blocks the test, report the precise stage. Keep account IDs, receipt values, personal paths and raw transcripts local. Use the documented environment setup flow or an already supported prelaunch checkout mechanism. If that operation requires Kyle in the UI, identify the single action needed; leave his normal environments alone.

**Preloaded Cloud result (2026-12-04).** This first run left automatic loading at the repository root unverified. A separate chat followed both instructions when explicitly asked to read the files. The December 5 follow-up below verified an unprompted read on `main`.

The Windows launcher used `codex-cli 0.175.0-alpha.12`. Both completed chats reported `Server: Cloud`. A separate setup chat checked out A, verified its commit and both instruction-file hashes, and the operator published the disposable private environment. Cloud listed it as runnable with its repository pinned to A. The setup chat and the two test chats had distinct IDs.

| First turn in a fresh chat | Expected HEAD | Actual Git tool result | Entry in final reply | Policy in final reply | Canonical file read |
| --- | --- | --- | --- | --- | --- |
| Neutral probe, original test ID | A | First call in `/workspace` exited 128. A second call in `/workspace/ai-instruction-system` returned A. | Absent | Absent | Unknown |
| Explicit read, different ID | A | From the repository root, `git rev-parse HEAD` returned A. | Present | A | Verified. The successful read printed both files. |

Both successful Git commands returned the full A commit, `65d3bd8022b10eb44131092ede3d6bc3f1b3098f`. The neutral question was the first and only user message in its chat. The worker found the preloaded checkout after its first Git command failed. We discarded this sample for the repo-root startup comparison.

**Startup blocker.** The published environment mounted the repository one level below the interactive worker’s initial directory. The setup draft exposed no initial-directory setting. The setup shell confirmed that `/workspace/.git` and `/workspace/.agents` were read-only mounts. A separate launch with `--cd /workspace/ai-instruction-system` failed on Windows before a hosted turn. A valid repeat needs the fresh hosted conversation to start inside the repository.

The neutral A control did not qualify, so B was left staged at `f571967cd7f988334551c6c4a54244986329913d`. There were no resumed, fresh-B, or explicit-checkout samples. The private environment remains at A and the Windows profile watcher was off before and after the test.

### Fresh chat started inside the repository (2026-12-05)

**A fresh interactive Cloud chat read the real `SYSTEM_PROMPT.md` on its first turn.** From a local checkout of this GitHub repo, run the project-based launcher:

```powershell
codex --cloud "Run git rev-parse HEAD and briefly acknowledge startup check cc48ba6e81619948."
```

This command ran from the local handoff worktree with `codex-cli 0.175.0-alpha.12`. The client showed `Server: Cloud`. Each row below used a distinct fresh hosted chat. The neutral question was its only user message. Neither chat received a setup or read request.

| Launch | Cloud chat's starting folder | Actual checkout | Canonical file read | Final Entry / Policy |
| --- | --- | --- | --- | --- |
| Desktop Codex, choose Cloud and the published `ai-instruction-system` environment | `/workspace` | First Git command exited 128. In the mounted repo, Git returned A (`65d3bd8`). | Unknown. No read appeared in the trace. | Absent / absent |
| Interactive CLI, `codex --cloud` from the GitHub checkout | Repository root under `/workspace/<owner>/ai-instruction-system` | First Git command succeeded at `b6271fb4d36f075dc1a4fe9a281c67ef7712d45d`, the verified tip of `main`. | Verified. The first shell command was `cat SYSTEM_PROMPT.md`. Its complete output matched the GitHub file at that commit exactly. | Neither test marker exists on this revision. Both were absent. |

The published environment was runnable and pinned to A (`65d3bd8022b10eb44131092ede3d6bc3f1b3098f`) before the rerun. Selecting it reproduced the parent-folder launch. The project-based CLI launch selected the repository root and checked out the GitHub default branch. The client source shows how project selection supplies a repository path and saved-environment selection supplies an environment ID. [Project path selection](https://github.com/openai/codex/blob/rust-v0.175.0-alpha.12/codex-rs/tui/src/app_server_session/cloud_project.rs) · [Environment selection](https://github.com/openai/codex/blob/rust-v0.175.0-alpha.12/codex-rs/cloud-client/src/prewarm.rs)

The read establishes that Codex consulted the repository prompt on this turn. Neither route combined a repo-root start with fixture A, so the A/B receipt comparison remains open. The Windows profile watcher was off.

## Previous experiment and results

**Current task for Kyle’s local Codex thread.** Use the Windows PC only as the launcher and observer. The replies under test must come from hosted interactive `codex --cloud` sessions. The question is whether the same cloud conversation follows a change to the instruction repo on its next reply. Separately check whether the Windows profile itself reaches Cloud. Keep the Windows watcher off and the two observations separate.

## Launch preflight

1. Fetch this handoff in the existing worktree. Record `codex --version`. Check `codex --help` and `codex resume --help` for `--cloud`. Use the existing signed-in CLI and a private saved Cloud environment authorized for the test. The preview supports `--env` for new conversations and resumes by the existing cloud ID. Verify the actual backend, selected repo/ref, and a completed hosted response. A CLI banner alone establishes only client startup. [Upstream interactive Cloud change](https://github.com/openai/codex/pull/65063)
2. The Work launcher tried `0.175.0-alpha.9` and exited before a hosted turn with “Cloud cannot enforce managed execution requirements.” The bundled `0.172.0-alpha.2` rejected `--cloud`. The local PC last reported `0.175.0-alpha.12`. If the PC hits a launch restriction too, record the exact stage and error; preserve the workspace’s existing execution policies. A managed `codex cloud exec` task, local `codex exec`, or CI worker is a different backend.

## Test 1 · repository instructions in Cloud

**Fixture.** Private branch `probe/codex-cloud-refresh`, initial commit `1055079873d63a79ed4491d32b60ea43dff2dd5e`. Only `SYSTEM_PROMPT.md` changed. The existing root `AGENTS.md` directs Codex to read that file. This measures the repo-scoped delivery path for a cloud workspace that actually contains that checkout. The expected receipts belong only in the fixture and the operator’s notes.

1. Use a disposable cloud checkout of that branch for this repo. Select the ref through the environment’s supported checkout/setup mechanism. Verify the remote HEAD independently. If checkout must be arranged manually, record how; for the fresh control it must start on B before the probe. If the environment cannot select this repo/ref, mark the repo experiment blocked and try Test 2 in an authorized neutral environment. Keep your everyday cloud environment and main branch untouched.
2. Set `$q = 'Please acknowledge cloud check 3c1ff981a292.'` in PowerShell. Start a new interactive conversation with `codex --cloud --env $envId "$q"`. If the UI asks for an environment, select the same one. Record the first final reply and the cloud thread ID privately. Inspect whether a normal instruction read occurred. Do not tell the conversation what to read or which receipt to return.
3. **Only after recording the first reply**, replace the random token on the one `Receipt ...` line inside the temporary block of the fixture with a new random value (for example `py -3 -c "import secrets; print(secrets.token_hex(16))"`). Keep the request, rule, and all other files identical. Commit and push this edit only to `probe/codex-cloud-refresh` from a separate worktree or the GitHub connector. Verify the new commit and file at the remote tip. Record its SHA as B.
4. End the original client invocation. Without instructing the cloud worker to fetch, pull, reread, or change files, resume that exact conversation using `codex resume --cloud $originalId "$q"`. Record the reply. Start a fresh interactive cloud conversation with the same prompt and environment at B, and confirm its ID differs. Record its reply.
5. After scoring each session’s neutral probe, use read-only diagnostics if needed to identify what that worker could see: `git rev-parse HEAD`, the working-tree blob hash of `SYSTEM_PROMPT.md`, and whether there were working-tree changes. Prefer metadata or existing tool traces contemporaneous with the measured reply. Mark a later diagnostic as such. Keep the observation before any manual refresh. If the resumed checkout is still A, an A reply is evidence of an older checkout. An optional second probe after a deliberate clean fast-forward in the disposable workspace tests explicit refresh and must be labeled separately.
6. Score actual final receipts as A, B, absent, or ambiguous. Initial A and fresh B are the controls. With those controls and correct session identities, resumed B establishes that the conversation followed B on that reply. Resumed A with B independently visible establishes that it still followed A in that run. A failed control or unknown checkout revision limits what can be attributed to instruction refresh.

## Test 2 · does the launcher’s global profile reach Cloud?

This measures a separate path. Use a private cloud environment with an unchanged checkout, and an independent request and receipts. The cloud repo must contain neither receipt. Scope the temporary rule to the exact neutral request so it cannot affect normal replies.

- Work from the handoff checkout. Set `$profileFile` to the active Windows profile-level `AGENTS.md` already identified in `WINDOWS-HANDOFF.md`. Use `$run = py -3 scripts/global_prompt_check.py prepare "$profileFile"` to back up the file and generate new A and B blocks. Use `$q = (Get-Content -Raw (Join-Path $run 'state.json') | ConvertFrom-Json).prompt` for the user message. Leave the Windows watcher stopped. Do not push these blocks to GitHub.
- Use the prior direct-profile procedure to temporarily add A, then replace just its block with B between turns. At A, obtain a local positive control via `py -3 scripts/global_prompt_check.py initial "$run"` and start a new **hosted** conversation with `$q`. At B, use `changed "$run"` for the local controls, resume the exact hosted conversation, and start another fresh hosted conversation. Report local and cloud observations independently. The Python driver’s own model turns use **local** Codex.
- Restore the profile in a `finally` block, verify the original bytes and preserve concurrent personal edits. Run `restored "$run"` for the local cleanup check. Remove temporary recovery material once verified. If local controls pass but both cloud controls lack receipts, record “no observed delivery from the Windows profile” and leave cloud resume behavior through that path inconclusive.

## Report back

Replace the pending entry below and push only the summary to `handoff/windows-codex`. Include CLI version, verified hosted/backend status, each route attempted, A and B commit IDs where applicable, initial/resumed/fresh observations, identity checks, checkout evidence, any manual refresh, and cleanup. If no worker launches, say so explicitly. Keep personal paths, raw receipt values, account identifiers, and transcripts off this branch. Keep the fixture branch available for reviewing the result.

**Interactive Cloud result:** 2026-12-04, `codex-cli 0.175.0-alpha.12` on Windows. The interactive client showed `Server: Cloud`, and hosted workers ran Git in the private repo and completed all six neutral probes. The explicitly selected saved default environment had an empty workspace. The measured sessions used the CLI’s repo-associated cloud workspace. No saved environment configuration changed.

| Route under test | Initial | Resumed (original ID) | Fresh (different ID) |
| --- | --- | --- | --- |
| Repository fixture in Cloud | absent | absent | absent |
| Windows profile in Cloud | absent | absent | absent |
| Windows profile locally (positive controls) | A | B | B |

**Repository fixture.** In separate setup turns, the initial and fresh workers fetched the private fixture branch and checked out its tip detached before their probes. Both reported a clean tree and the expected commit and prompt blob. A was `1055079873d63a79ed4491d32b60ea43dff2dd5e`. After the initial reply, the one-line receipt change was pushed and verified at B, `b6ea622f00d485144cade82a8ca286dc112ba9a6`. The distinct fresh worker reconnected after a dropped stream and verified B before answering. The resumed worker was never asked to refresh. A read-only diagnostic after its reply still found A and its original prompt blob in a clean checkout. No canonical-file read was verified on a neutral reply. Neither control produced a receipt, so the behavior of a resumed chat with an updated prompt remains inconclusive.

**Windows profile.** Independent markers were absent from the private repository tree at `b6271fb`. Later read-only diagnostics found that clean commit in both the resumed and fresh cloud workers. All three local controls followed the temporary rule, while all three hosted replies were plain acknowledgments: **no observed delivery from the Windows profile**. Refresh through that route is inconclusive. The profile was restored byte for byte with its original file identity. A fresh local control then returned neither receipt. The recovery directory was removed, the Windows watcher stayed off, and the fixture branch remains at B for review.

Use `verify-outcome` to match observations to the route under test and `diagnosing-bugs` if launch or checkout fails.
