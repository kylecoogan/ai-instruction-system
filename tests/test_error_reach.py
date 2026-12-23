"""An error message that no test reaches is found, and only an exception with a reason excuses it."""
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

from tests.error_reach import checking_scripts

ROOT = Path(__file__).resolve().parents[1]
# Its own process, because a trace inside the traced run of all tests would stop that one from recording.
TRACED = """
import runpy, sys
from pathlib import Path
from tests.error_reach import Trace, unreached_errors
path = Path(sys.argv[1])
with Trace([path]) as trace:
    exec(sys.argv[2], runpy.run_path(str(path)))
print(*unreached_errors(path, trace), sep="\\n", end="")
"""


@unittest.skipIf(sys.version_info < (3, 12), "the trace needs sys.monitoring from Python 3.12")
class ErrorReach(unittest.TestCase):
    def findings(self, source, use):
        """What is reported about a script with this source after the code in use has run its functions under the trace."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory).resolve() / "example.py"
            path.write_text(textwrap.dedent(source), encoding="utf-8")
            done = subprocess.run([sys.executable, "-B", "-c", TRACED, str(path), use], cwd=ROOT,
                                  capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return done.stdout.splitlines()

    def test_an_unreached_error_gets_its_place_the_reason_and_the_fix(self):
        source = '''\
            def check(value):
                if value < 0:
                    yield f"Negative value {value}"
                if value > 9:
                    yield (f"Large value {value}: "
                           "use one digit")
            '''
        found = self.findings(source, "list(check(-1))")
        self.assertEqual(len(found), 1, found)
        self.assertTrue(found[0].startswith("example.py:5: no test reaches the error text or statement 'Large value ...: use one digit'"), found)
        self.assertIn("Add a test that plants this fault", found[0])
        self.assertIn("# Untested error: ", found[0])
        self.assertEqual(self.findings(source, "list(check(-1)); list(check(10))"), [])

    def test_every_way_to_give_an_error_is_seen(self):
        statements = ('yield "Planted error"', 'return ["Planted error"]', 'raise ValueError("Planted error")', 'raise ValueError',
                      'errors.append("Planted error")', 'errors.append(message)', 'errors += [f"Planted {value}"]', 'yield message',
                      'yield from [f"Planted {n}" for n in "ab"]', 'return "One error", "Second error", "Third error"',
                      'sys.exit("Planted error")', 'errors.append(\n            "Planted error")')
        source = "\n".join(f"def check{number}(value, message='', errors=()):\n    if value:\n        {statement}"
                           for number, statement in enumerate(statements))
        call = "for number in range(12): list(globals()[f'check{number}'](0) or ())"
        found = self.findings(source, call)
        for statement in statements:
            with self.subTest(statement):
                line = source[:source.index(statement)].count("\n") + 1 + statement.count("\n")
                self.assertTrue(any(error.startswith(f"example.py:{line}: no test") for error in found), found)
        self.assertEqual(len(found), len(statements) + 2, found)  # One statement holds three messages.

    def test_a_message_that_one_line_builds_only_sometimes_is_seen(self):
        expressions = ('"First error" if value else "Second error"', 'value or "Second error"',
                       '[f"Second error {n}" for n in range(1 - value)]', '(lambda: f"Second error {value}") if value else 0')
        source = "\n".join(f"def check{number}(value):\n    return {expression}" for number, expression in enumerate(expressions))
        found = self.findings(source, "for number in range(4): globals()[f'check{number}'](1)")
        self.assertEqual([error.split(" error")[0] for error in found],
                         [f"example.py:{line}: no test reaches the" for line in (2, 4, 6, 8)])
        self.assertTrue(all("'Second error" in error for error in found), found)

    def test_an_error_in_code_that_python_drops_is_unreached(self):
        for code in ("return []\n    yield 'Dead error'", "if 0:\n        yield 'Dead error'",
                     "if not __debug__:\n        raise ValueError('Dead error')"):
            with self.subTest(code):
                found = self.findings(f"def check():\n    {code}\n", "check()")
                self.assertEqual(len(found), 1, found)

    def test_a_list_of_errors_may_belong_to_an_object(self):
        found = self.findings("def check(it, value):\n    if value:\n        it.errors.append(value)\n", "check(None, 0)")
        self.assertEqual(len(found), 1, found)

    def test_the_command_fails_for_an_unreached_error_and_for_a_failing_test(self):
        for value, expected, code, words in ((1, 1, 0, "The tests reach every error message"),
                                             (0, 0, 1, "scripts/more/example.py:3: no test reaches"),
                                             (1, 2, 1, "Tests failed, so it was not checked")):
            with self.subTest(words), tempfile.TemporaryDirectory() as directory:
                root = Path(directory).resolve()
                (root / "scripts/more").mkdir(parents=True)
                (root / "tests").mkdir()
                (root / "scripts/more/example.py").write_text(
                    "def check(value):\n    if value:\n        yield 'Planted error'\n", encoding="utf-8")
                (root / "tests/test_example.py").write_text(
                    "import runpy, unittest\nclass Example(unittest.TestCase):\n    def test(self):\n"
                    f"        check = runpy.run_path({str(root / 'scripts/more/example.py')!r})['check']\n"
                    f"        self.assertEqual(len(list(check({value}))), {expected})\n", encoding="utf-8")
                done = subprocess.run([sys.executable, "-B", "-c", "import sys; from pathlib import Path; from tests.error_reach "
                                       "import main; main(Path(sys.argv[1]))", str(root)], cwd=ROOT,
                                      capture_output=True, text=True, encoding="utf-8", timeout=60)
                self.assertEqual(done.returncode, code, done.stderr)
                self.assertIn(words, done.stdout + done.stderr)

    def test_text_that_reports_no_error_is_left_alone(self):
        source = '''\
            """A module."""
            LIMITS = "some module text"
            class Example:
                """A class."""
                def show(self):
                    """A function."""
                    print("All is well.")
                    return " ".join("ab")
            def main():
                return "Checked every file"
            '''
        self.assertEqual(self.findings(source, ""), [])

    def test_an_exception_needs_a_reason_and_an_unreached_error(self):
        def source(above="", beside=""):
            return f"def check(value):\n    if value:\n        {above}\n        yield 'Planted error'  {beside}\n"

        marked = "# Untested error: Python closes this file first."
        for text in (source(above=marked), source(beside=marked)):
            self.assertEqual(self.findings(text, "list(check(0))"), [])
            stale = self.findings(text, "list(check(1))")
            self.assertEqual(len(stale), 1, stale)
            self.assertIn("Remove the comment", stale[0])
        empty = self.findings(source(above="# Untested error:"), "list(check(0))")
        self.assertEqual(len(empty), 1, empty)
        self.assertIn("Write why no test can reach it", empty[0])

    def test_an_exception_beside_a_statement_does_not_excuse_the_next(self):
        source = '''\
            def check(value):
                if value:
                    yield "First error"  # Untested error: a reason.
                    yield "Second error"
            '''
        found = self.findings(source, "list(check(0))")
        self.assertEqual(len(found), 1, found)
        self.assertIn("'Second error'", found[0])

    def test_every_script_that_holds_checks_is_covered(self):
        names = {path.name for path in checking_scripts()}
        self.assertLessEqual({"validate.py", "source_reviews.py", "audit_trace.py", "skill_integrity.py"}, names)
        self.assertNotIn("pacific_time.py", names)


if __name__ == "__main__":
    unittest.main()
