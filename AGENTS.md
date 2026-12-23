# Working on the instruction library

## Codex Cloud

At the start of **every user turn** in a repo-root desktop or CLI Cloud chat, including a resumed chat or a repeated question:

1. Run `git ls-remote --exit-code origin refs/heads/main` as the first shell command. Its first field is the commit containing the current standing policy.
2. Read `SYSTEM_PROMPT.md` at that exact commit from this project’s GitHub repository using the connected GitHub file reader (`github.fetch_file`, UTF-8). Discover the tool if needed. Apply the returned policy to this turn.

These are read-only operations. Preserve the saved checkout and any local edits. If the user requests offline work or the current policy cannot be verified, disclose that before using the checkout copy.

## Other environments and repository maintenance

In other environments, read [SYSTEM_PROMPT.md](SYSTEM_PROMPT.md) before working in this repository and apply its standing policies. Follow the [instruction integration procedure](skills/change-prompts/SKILL.md) when changing shared methodology. The design baseline and audit tables under `docs/audit/` are maintenance evidence. Open them when tracing a requirement or reviewing a source change.

For an experiment that commits, pushes or runs hooks, work in a copy made with `python evals/throwaway_git.py <repository> <new folder>`. A plain clone keeps the real checkout as `origin`; [this helper](evals/throwaway_git.py) copies the commits and removes the remotes. A push to a path or address that a command names still works, so the copy is not isolated.

This repository's [failure ledger](skills/code-review/references/failure-ledger.md) is the `ledger-entry` blocks in its pull request descriptions, plus the ones in pull request comments that no description repeats. An entry without a Retro result counts as not reviewed. The Retro writes its result into the entry.
