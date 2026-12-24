"""Run the tests, and fail when they never reach an error message of the scripts that check this library.

    python -m tests.error_reach

Limit: a message counts as reached when Python begins to build it. That does not prove that the check is right, that a test
looks at the message, or that every condition leading to it was tried. Tests that start a script as a separate process are
not followed. A message counts when a function holds its text, or yields, raises or appends it to a list named for errors.
A message without a space, or one that reaches the caller in another way, such as return [MESSAGE], is not seen. A main()
only shows results. Other text with a space, such as a pattern, counts too.

An exception covers every message in its statement. Its reason must fit on the comment's line.
"""
import ast
import io
import re
import sys
import tokenize
import unittest
from pathlib import Path

from .test_named_checks import NOT_CHECKS

ROOT = Path(__file__).resolve().parents[1]
EXCEPTION = re.compile(r"#\s*Untested error:\s*(.*)", re.I)


def checking_scripts(root=ROOT):
    """Every script except those that hold no check of this library, so that a new script is covered from the start."""
    folder = root / "scripts"
    return [path for path in sorted(folder.rglob("*.py")) if path.relative_to(folder).with_suffix("").as_posix() not in NOT_CHECKS]


class Trace:
    """Record which parts of the given files run, by exact position, so that two messages on one line stay apart.

    Only one trace can run in a process: the end of a second one would stop the first from recording.
    """

    def __init__(self, paths):
        self.reached = {str(path): set() for path in paths}

    def __enter__(self):
        monitoring, self.tool = sys.monitoring, sys.monitoring.COVERAGE_ID
        monitoring.use_tool_id(self.tool, "error reach")  # Refuses a second trace.
        positions = {}

        def started(code, _):
            if code.co_filename in self.reached:
                positions[code] = [((line, column), (end, end_column)) for line, end, column, end_column in code.co_positions()]
                monitoring.set_local_events(self.tool, code, monitoring.events.INSTRUCTION)
            return monitoring.DISABLE

        def executed(code, offset):
            self.reached[code.co_filename].add(positions[code][offset // 2])
            return monitoring.DISABLE

        monitoring.register_callback(self.tool, monitoring.events.PY_START, started)
        monitoring.register_callback(self.tool, monitoring.events.INSTRUCTION, executed)
        monitoring.set_events(self.tool, monitoring.events.PY_START)
        return self

    def __exit__(self, *_):
        sys.monitoring.free_tool_id(self.tool)


def message_text(node):
    """The text of a string that reads like a message, with ... for each inserted value, or None."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        text = node.value
    elif isinstance(node, ast.JoinedStr):
        text = "".join(part.value if isinstance(part, ast.Constant) else "..." for part in node.values)
    else:
        return None
    return text if re.search(r"\S\s+\S", text) and re.search(r"\w", text) else None


def gives_error(node):
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
        owner = node.func.value
        return node.func.attr in ("append", "extend") and "error" in getattr(owner, "attr", getattr(owner, "id", ""))
    return isinstance(node, ast.Yield) or isinstance(node, ast.Raise) and node.exc is not None


def error_messages(tree):
    """Yield (statement, node, text) for each message in a function, and for what gives an error without text."""
    def search(node, statement, inside):
        """Yield the messages below node."""
        if isinstance(node, ast.stmt):
            statement = node
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            return  # A docstring.
        if (isinstance(node, ast.Call) and getattr(node.func, "id", None) == "print"
                or isinstance(node, ast.FunctionDef) and node.name == "main"):
            return  # Results.
        text = message_text(node) if inside else None
        if text:
            yield statement, node, text
            return
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            children, inside = node.body if isinstance(node.body, list) else [node.body], True
        else:
            children = ast.iter_child_nodes(node)
        found = [message for child in children for message in search(child, statement, inside)]
        yield from found
        if inside and not found and gives_error(node):
            yield statement, node, ast.unparse(node)

    return search(tree, None, False)


def spans(code):
    """The position of every instruction in the code and in the functions inside it."""
    for line, end, column, end_column in code.co_positions():
        if None not in (line, end, column, end_column):
            yield (line, column), (end, end_column)
    for constant in code.co_consts:
        if hasattr(constant, "co_positions"):
            yield from spans(constant)


def span_of(node):
    return (node.lineno, node.col_offset), (node.end_lineno, node.end_col_offset)


def is_reached(statement, node, every, reached):
    (first, last), (start, end) = span_of(statement), span_of(node)
    parts = {span for span in every if start <= span[0] and span[1] <= end}
    if parts:
        return bool(parts & reached)
    # Python joins fixed texts into one value, such as a list of them: then the smallest part around the message counts.
    # In Python 3.12, a fixed text that a lambda returns therefore counts as soon as the lambda itself is made.
    around = [span for span in every if first <= span[0] <= start and end <= span[1] <= last]
    # Nothing around it either: Python dropped the statement, because it can never run.
    return bool(around) and max(around, key=lambda span: (span[0], [-number for number in span[1]])) in reached


def exceptions(source):
    """{line: (line of the comment, reason)} for each line that a comment excuses: its own, or the next when it stands alone."""
    found = {}
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        match = token.type == tokenize.COMMENT and EXCEPTION.match(token.string)
        if match:
            alone = token.line.lstrip().startswith("#")
            found[token.start[0] + alone] = token.start[0], match[1].strip()
    return found


def unreached_errors(path, trace, root=None):
    """Describe each problem in the script at path, named from root or else by its file name alone."""
    source = path.read_text(encoding="utf-8")
    every, reached = set(spans(compile(source, str(path), "exec"))), trace.reached[str(path)]
    excused, used = exceptions(source), set()
    place = path.relative_to(root or path.parent).as_posix()
    for statement, node, text in error_messages(ast.parse(source)):
        if is_reached(statement, node, every, reached):
            continue
        lines = [line for line in range(statement.lineno, node.end_lineno + 1) if line in excused]
        used.update(lines)
        if not lines:
            yield (f"{place}:{node.lineno}: no test reaches the error text or statement {text!r}. An error that never ran may crash, or stay silent "
                   "when it is needed. Add a test that plants this fault and looks for this message. Only for a defensive "
                   'branch that no test can reach, write "# Untested error: <why no test can reach it, on one line>" above it.')
    for line, (comment, reason) in excused.items():
        if line not in used:
            yield (f"{place}:{comment}: this exception excuses no unreached error, so it would hide one later. "
                   "Remove the comment.")
        elif not reason:
            yield (f"{place}:{comment}: this exception gives no reason, so nobody can judge it. "
                   "Write why no test can reach it, or add the test.")


def main(root=ROOT):
    if sys.version_info < (3, 12):
        sys.exit("This trace needs Python 3.12 or newer. The tests alone also run on 3.11: python -m unittest discover -s tests")
    scripts = checking_scripts(root)
    with Trace(scripts) as trace:
        # Show warnings as python -m unittest does.
        runner = unittest.TextTestRunner(verbosity=2, warnings=None if sys.warnoptions else "default")
        result = runner.run(unittest.TestLoader().discover(str(root / "tests")))
    if not result.wasSuccessful():
        sys.exit("Tests failed, so it was not checked whether they reach every error message.")
    errors = [error for path in scripts for error in unreached_errors(path, trace, root)]
    if errors:
        sys.exit("\n".join(errors))
    total = sum(1 for path in scripts for _ in error_messages(ast.parse(path.read_text(encoding="utf-8"))))
    print(f"The tests reach every error message ({total} texts and statements) in {', '.join(path.name for path in scripts)}.")


if __name__ == "__main__":
    main()
