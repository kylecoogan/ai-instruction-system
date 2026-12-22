"""Claude Code PreToolUse hook: block destructive git commands. Python 3.8+, no dependencies.

Reads the hook JSON on stdin. Exit 2 blocks the command, exit 0 lets it run. Anything that cannot be
read is blocked. A small scanner finds the commands a shell would run, so quoting, comments, redirections
and heredocs neither hide a command nor turn plain text into one.
This catches mistakes. It cannot see through variables, scripts, aliases saved in git config, or programs
that run git themselves.
"""
import json
import re
import sys

MAX_NESTING = 8
# Words that come before a command without being one.
PREFIX = re.compile(r"(?:if|then|elif|else|while|until|do|time|!|\{|[A-Za-z_]\w*\+?=.*)\Z", re.S)
SHELLS = {"sh", "bash", "zsh", "dash", "ksh"}
# Their arguments are text or names. For any other program (sudo, xargs, find -exec) a word "git" starts a command.
TEXT_PROGRAMS = {"echo", "printf", "grep", "egrep", "fgrep", "rg", "ag", "ack", "sed", "awk", "man", "tldr", "which",
                 "where", "whereis", "type", "test", "[", "[["}
# They run a command given as one quoted argument.
STRING_RUNNERS = {"eval", "watch", "parallel", "su", "ssh"}
GIT_GLOBAL_VALUES = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--config-env", "--attr-source"}
# Options that take a value, so the value is not mistaken for a flag or a path.
SHORT_VALUES = {"clean": "e", "restore": "sU", "checkout": "bBU", "branch": "u", "reset": "U"}
LONG_VALUES = {"--exclude", "--source", "--set-upstream-to", "--pathspec-from-file"}
WHOLE_TREE = re.compile(r"(?::/|:\([\w,]*\)|\$PWD|\$\{PWD\})?[./*]*\Z|:[!^]|:\(exclude\)")


class Scanner:
    """Collect in `commands` the words of every command in shell text, including nested ones."""

    def __init__(self, text, commands, depth=0):
        if depth > MAX_NESTING:
            raise ValueError("commands nested too deeply")
        self.text, self.commands, self.depth = text, commands, depth
        self.words, self.word, self.quoted, self.target = [], None, False, None
        self.heredocs, self.input, self.line = [], [], []

    def nested(self, text):
        Scanner(text, self.commands, self.depth + 1).scan()

    def add(self, text):
        self.word = (self.word or "") + text

    def end_word(self):
        if self.word is None:
            return
        if self.target is None:
            self.words.append(self.word)
        elif self.target == "<<<":
            self.input.append(self.word)
        elif self.target.startswith("<<"):
            self.heredocs.append((self.word, self.quoted, self.target == "<<-"))
        self.word, self.quoted, self.target = None, False, None

    def end_command(self):
        self.end_word()
        if self.words:
            self.commands.append(self.words)
            self.line.append(self.words)
        self.words, self.target = [], None

    def end_line(self):
        """Text piped or redirected into a shell is a script."""
        self.end_command()
        if any(program(word) in SHELLS for words in self.line for word in words):
            printed = [" ".join(words[1:]).replace("\\n", "\n") for words in self.line
                       if program(words[0]) in ("echo", "printf")]
            for text in self.input + printed:
                self.nested(text)
        self.input, self.line = [], []

    def scan(self, i=0, closing=False):
        """Scan from i to the end, or to the parenthesis that closes a substitution. Return where it stopped."""
        text, level = self.text, 0
        while i < len(text):
            char = text[i]
            if text.startswith("\\\n", i):
                i += 2
            elif char == "\\":
                self.add(text[i + 1:i + 2])
                i += 2
            elif text.startswith("$'", i) or char == "'":
                i = self.single_quoted(i)
            elif char == '"':
                self.add("")
                self.quoted = True
                i = self.double_quoted(i + 1)
            elif char == "`" or text.startswith("$(", i):
                self.add("$()")
                i = self.substitution(i)
            elif char == "#" and self.word is None:
                end = text.find("\n", i)
                i = len(text) if end < 0 else end
            elif char in " \t\r":
                self.end_word()
                i += 1
            elif char == "\n":
                self.end_command()
                i = self.heredoc_bodies(i + 1)
                self.end_line()
            elif char in "<>" or text.startswith("&>", i):
                i = self.redirection(i)
            elif char in ";|&()":
                self.end_command()
                i += 1
                if char == "(":
                    level += 1
                elif char == ")":
                    if closing and level == 0:
                        break
                    level = max(0, level - 1)
            else:
                self.add(char)
                i += 1
        self.end_line()
        return i

    def single_quoted(self, i):
        ansi = self.text[i] == "$"
        match = re.compile(r"\$'((?:\\.|[^'\\])*)'" if ansi else r"'([^']*)'", re.S).match(self.text, i)
        if not match:  # Unbalanced: read on as commands rather than hide them.
            return i + 1
        self.add(match[1])
        self.quoted = True
        return match.end()

    def double_quoted(self, i, closing='"'):
        """Add quoted text up to the closing quote, scanning the substitutions a shell runs inside it."""
        text, start = self.text, i
        value = ""
        while i < len(text):
            if text[i] == closing:
                self.add(value)
                return i + 1
            if text[i] == "\\":
                value += text[i + 1:i + 2]
                i += 2
            elif text[i] == "`" or text.startswith("$(", i):
                value += "$()"
                i = self.substitution(i)
            else:
                value += text[i]
                i += 1
        return start if closing else i  # Unbalanced quote: read on as commands.

    def substitution(self, i):
        if self.text[i] == "`":
            match = re.compile(r"`((?:\\.|[^`\\])*)`", re.S).match(self.text, i)
            if not match:
                return i + 1
            self.nested(re.sub(r"\\([`\\$])", r"\1", match[1]))
            return match.end()
        return Scanner(self.text, self.commands, self.depth + 1).scan(i + 2, closing=True)

    def redirection(self, i):
        if self.word is not None and re.fullmatch(r"\d+|\{\w+\}", self.word) and not self.quoted:
            self.word = None  # A file descriptor such as the 2 in 2>&1.
        self.end_word()
        if self.text.startswith(("<(", ">("), i):
            self.add("$()")
            return self.substitution(i)
        operator = re.compile(r"&>>?|<<<|<<-|<<|<>|<&|>>|>&|>\||[<>]").match(self.text, i)[0]
        self.target = operator
        return i + len(operator)

    def heredoc_bodies(self, i):
        for tag, quoted, strip in self.heredocs:
            indent = r"\t*" if strip else ""
            end = re.compile(rf"^{indent}{re.escape(tag)}(?=\n|\)|\Z)", re.M).search(self.text, i)
            if not end:
                continue  # Not a real heredoc, such as the shift in $((1<<2)): read on as commands.
            body = self.text[i:end.start()]
            self.input.append(body)
            if not quoted:
                Scanner(body, self.commands, self.depth + 1).double_quoted(0, closing="")
            i = end.end()
        self.heredocs = []
        return i


def program(word):
    return re.sub(r"\.exe\Z", "", re.split(r"[/\\]", word)[-1].lower())


def options(name, args):
    """Split git arguments into short flags, long options and paths, dropping option values."""
    short, long, paths = set(), [], []
    values = SHORT_VALUES.get(name, "")
    words = iter(args)
    for word in words:
        if word == "--":
            paths.extend(words)
        elif word.startswith("--"):
            long.append(word)
            if word in LONG_VALUES:
                next(words, None)
        elif len(word) > 1 and word[0] == "-":
            for position, letter in enumerate(word[1:], 2):
                short.add(letter)
                if letter in values:
                    if position == len(word):
                        next(words, None)
                    break
        else:
            paths.append(word)
    return short, long, paths


def git_danger(args):
    """Name the destructive operation in the words after git, or return None. Customize the blocked list here."""
    while args and args[0].startswith("-"):
        if args[0] == "-c" and len(args) > 1 and args[1].lower().startswith("alias."):
            return "git -c alias (can hide another command)"
        args = args[2 if args[0] in GIT_GLOBAL_VALUES else 1:]
    if not args:
        return None
    name = args[0]
    short, long, paths = options(name, args[1:])

    def has(letter, option):
        # git accepts any unambiguous prefix of a long option, such as --har for --hard.
        return letter in short or any(len(word) > 2 and option.startswith(word) for word in long)

    if name == "push":
        return "git push"
    if name == "reset" and has("", "--hard"):
        return "git reset --hard"
    if name == "clean" and has("f", "--force") and not has("n", "--dry-run"):
        return "git clean --force"
    if name == "branch" and ("D" in short or has("d", "--delete") and has("f", "--force")):
        return "git branch -D"
    if name in ("checkout", "restore") and any(path and WHOLE_TREE.match(path) for path in paths):
        # restore --staged alone only unstages.
        if name == "checkout" or has("W", "--worktree") or not has("S", "--staged"):
            return f"git {name} of the whole working tree"
    return None


def command_danger(words, depth):
    while words and PREFIX.match(words[0]):
        words = words[1:]
    if not words or program(words[0]) in TEXT_PROGRAMS:
        return None
    if program(words[0]) in STRING_RUNNERS:
        found = danger(" ".join(words[1:]), depth + 1) or next(
            filter(None, (danger(word, depth + 1) for word in words[1:] if " " in word)), None)
        if found:
            return found
    for position, word in enumerate(words):
        rest = words[position + 1:]
        if program(word) == "git":
            return git_danger(rest)
        if program(word) in SHELLS:
            for index, option in enumerate(rest):
                if re.fullmatch(r"-[A-Za-z]*c[A-Za-z]*", option):
                    return next(filter(None, (danger(text, depth + 1) for text in rest[index + 1:])), None)
                if not option.startswith(("-", "+")):
                    break  # A script file. The words after it are only its arguments.
            return None
    return None


def danger(text, depth=0):
    """Name the first destructive git operation in shell text, or return None."""
    commands = []
    Scanner(text, commands, depth).scan()
    return next(filter(None, (command_danger(words, depth) for words in commands)), None)


def main():
    try:
        command = json.loads(sys.stdin.buffer.read())["tool_input"]["command"]
        if not isinstance(command, str):
            raise TypeError("command is not text")
        found = danger(command)
    except (ValueError, KeyError, TypeError, RecursionError) as error:
        print(f"BLOCKED: the git guardrail could not read this command ({ascii(error)}). Simplify the command, "
              "or check the hook's matcher and the Claude Code hook schema.", file=sys.stderr)
        return 2
    if found:
        print(f"BLOCKED: this command contains {found}. The user has not given you authority to run it. "
              "Ask the user to run it, or continue without it.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
