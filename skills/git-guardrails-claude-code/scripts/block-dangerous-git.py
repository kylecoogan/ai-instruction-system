"""Claude Code PreToolUse hook: block destructive git commands. Python 3.8+, no dependencies.

Reads the hook JSON on stdin. Exit 2 blocks the command, exit 0 lets it run. Anything that cannot be
read is blocked. The command is split the way a shell splits it, so spacing, flag order and global
options do not matter, and quoted text such as a commit message is not mistaken for a command.
This catches mistakes. It cannot see through variables, scripts, aliases saved in git config or other tools.
"""
import json
import re
import shlex
import sys

# Options before the subcommand that take their value as the next word.
GLOBAL_VALUES = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--config-env", "--attr-source"}
KEYWORDS = {"if", "then", "elif", "else", "while", "until", "do", "!", "{"}
WRAPPERS = {"sudo", "doas", "env", "command", "builtin", "exec", "time", "nohup", "nice", "timeout", "xargs"}
SHELLS = {"sh", "bash", "zsh", "dash", "ksh", "eval"}
# A quoted heredoc that cat prints or saves is plain text, the usual way to write a commit message.
TEXT_HEREDOC = re.compile(r"\bcat\s*(>>?\s*\S+\s*)?<<-?\s*(['\"])(\w+)\2[ \t]*\n.*?\n[ \t]*\3\b", re.S)
WHOLE_TREE = {".", "./", ":/", ":/.", ":(top)", "*"}


def without_literals(command):
    """Drop text the shell never runs: quoted heredoc text and substitution marks inside single quotes."""
    command = TEXT_HEREDOC.sub("cat", command.replace("\\\n", ""))
    out, quote, escaped = [], "", False
    for char in command:
        if escaped:
            escaped = False
        elif char == "\\" and quote != "'":
            escaped = True
        elif quote == char:
            quote = ""
        elif not quote and char in "'\"":
            quote = char
        if quote == "'" and char in "`$":
            continue
        # An unquoted backtick starts or ends a command, so split there.
        out.append("\n" if char == "`" and not quote and not escaped else char)
    return "".join(out)


def segments(command):
    """Yield the words of each simple command, without redirection operators."""
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|()<>\n")
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    lexer.commenters = ""
    words = []
    for word in lexer:
        if word and set(word) <= set(";&|()<>\n"):
            if set(word) & set(";|()\n") or not set(word) & set("<>"):
                yield words
                words = []
        else:
            words.append(word)
    yield words


def has_long(args, option):
    """git accepts any unambiguous prefix of a long option, such as --har for --hard."""
    return any(len(arg) > 3 and option.startswith(arg) for arg in args)


def has_short(args, letter):
    return any(re.fullmatch(r"-[A-Za-z]+", arg) and letter in arg for arg in args)


def git_danger(args):
    while args and args[0].startswith("-"):
        if args[0] == "-c" and len(args) > 1 and args[1].lower().startswith("alias."):
            return "git -c alias (can hide another command)"
        args = args[2 if args[0] in GLOBAL_VALUES else 1:]
    if not args:
        return None
    name, args = args[0], args[1:]
    options = args[:args.index("--")] if "--" in args else args
    force = has_short(options, "f") or has_long(options, "--force")
    if name == "push":
        return "git push"
    if name == "reset" and has_long(options, "--hard"):
        return "git reset --hard"
    if name == "clean" and force and not (has_short(options, "n") or has_long(options, "--dry-run")):
        return "git clean --force"
    if name == "branch" and (has_short(options, "D") or force and (
            has_short(options, "d") or has_long(options, "--delete"))):
        return "git branch -D"
    if name in ("checkout", "restore") and WHOLE_TREE & set(args):
        staged = has_short(options, "S") or has_long(options, "--staged")
        worktree = has_short(options, "W") or has_long(options, "--worktree")
        if name == "checkout" or worktree or not staged:  # --staged alone only unstages
            return f"git {name} ."
    return None


def program(word):
    return re.sub(r"\.exe$", "", re.split(r"[/\\]", word)[-1].lower())


def danger(command, depth=0):
    """Return the name of the destructive operation in a shell command, or None."""
    if depth > 5:
        return "deeply nested command"
    for words in segments(without_literals(command)):
        for word in words:
            # Command substitution runs even inside double quotes.
            if "$(" in word or "`" in word:
                for inner in re.split(r"\$\(|`", word)[1:]:
                    found = nested(inner, depth)
                    if found:
                        return found
        while words and (words[0] in KEYWORDS or re.match(r"[A-Za-z_]\w*\+?=", words[0])):
            words = words[1:]
        if words and program(words[0]) in WRAPPERS:
            # Skip the wrapper's own options, whose shapes differ, by finding the program it runs.
            words = next((words[i:] for i, word in enumerate(words)
                          if program(word) == "git" or program(word) in SHELLS), [])
        if not words:
            continue
        if program(words[0]) == "git":
            found = git_danger(words[1:])
        elif program(words[0]) in SHELLS:
            found = nested(" ".join(words[1:]) if words[0] == "eval" else "\n".join(words[1:]), depth)
        else:
            found = None
        if found:
            return found
    return None


def nested(command, depth=0):
    """Check command text, falling back to a broad match when its quoting cannot be parsed."""
    try:
        return danger(command, depth + 1)
    except ValueError:
        if re.search(r"\bgit\b.*\b(push|reset|clean|branch|checkout|restore)\b", command, re.S):
            return "git command with quoting this hook cannot parse"
        return None


def main():
    try:
        command = json.load(sys.stdin)["tool_input"]["command"]
        if not isinstance(command, str):
            raise TypeError("command is not text")
    except (ValueError, KeyError, TypeError) as error:
        print(f"BLOCKED: the git guardrail could not read the hook input ({error!r}). "
              "Check the hook's matcher and the Claude Code hook schema.", file=sys.stderr)
        return 2
    found = nested(command)
    if found:
        print(f"BLOCKED: this command contains {found}. The user has not given you authority to run it. "
              "Ask the user to run it, or continue without it.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
