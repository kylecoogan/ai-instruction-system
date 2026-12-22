---
name: git-guardrails-claude-code
description: Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git operations, add git safety hooks, or block git push/reset in Claude Code.
---

# Setup Git Guardrails

For an explicitly requested Claude Code setup, add a Bash PreToolUse hook to catch the listed commands. Confirm the host hook schema and test a harmless matching input before reporting coverage. The hook scans for the commands a shell would run, so quoting, redirections, global options and flag order do not get past it. It cannot see through variables, scripts, aliases saved in git config, programs or languages other than POSIX-style shells that run git, or text a group of commands pipes into a shell. Use branch protection on the remote for a guarantee.

## What Gets Blocked

- `git push` (all variants including `--force`)
- `git reset --hard`
- `git clean` with `-f` or `--force` in any position (dry runs are allowed)
- `git branch -D` and `--delete --force`
- `git checkout .` / `git restore .` in any form that overwrites the whole working tree

When blocked, Claude sees a message telling it that it does not have authority to access these commands.

## Steps

### 1. Ask scope

Ask the user: install for **this project only** (`.claude/settings.json`) or **all projects** (`~/.claude/settings.json`)?

### 2. Copy the hook script

The bundled script is at: [scripts/block-dangerous-git.py](scripts/block-dangerous-git.py)

Copy it to the target location based on scope:

- **Project**: `.claude/hooks/block-dangerous-git.py`
- **Global**: `~/.claude/hooks/block-dangerous-git.py`

It needs Python 3.8 or newer. Check that `python3 --version` works in the shell Claude Code uses. On Windows, use `py -3` in the command below if `python3` is missing. Keep `|| exit 2`: Claude Code only blocks on exit code 2, so without it a missing Python or hook file would let every command through.

### 3. Add hook to settings

Add to the appropriate settings file:

**Project** (`.claude/settings.json`):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/block-dangerous-git.py\" || exit 2"
          }
        ]
      }
    ]
  }
}
```

**Global** (`~/.claude/settings.json`):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$HOME/.claude/hooks/block-dangerous-git.py\" || exit 2"
          }
        ]
      }
    ]
  }
}
```

If the settings file already exists, merge the hook into the existing `hooks.PreToolUse` array. Don't overwrite other settings.

### 4. Ask about customization

Ask if user wants to add or remove any patterns from the blocked list. Edit `git_danger` in the copied script accordingly, then test each changed pattern as below.

### 5. Verify

Run a quick test:

```bash
echo '{"tool_input":{"command":"git push origin main"}}' | python3 <path-to-script>; echo "exit $?"
echo '{"tool_input":{"command":"git status"}}' | python3 <path-to-script>; echo "exit $?"
```

The first should print a BLOCKED message and `exit 2`, the second only `exit 0`.
