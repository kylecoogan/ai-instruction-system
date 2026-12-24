"""One named check can run alone, and the full run leaves no check out."""
import ast
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from evals.throwaway_library import copy_library
from scripts.validate import CHECKS, ROOT, validate


class NamedChecks(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve() / "library"
        copy_library(self.root)

    def edit(self, file, change):
        path = self.root / file
        path.write_text(change(path.read_text(encoding="utf-8")), encoding="utf-8")

    def test_one_named_check_reports_only_its_own_errors(self):
        self.edit("docs/architecture.svg", lambda _: "<svg/>")
        self.edit("README.md", lambda text: text + "\n[Missing](no-such-file.md)\n")
        self.assertEqual(validate(self.root, check="links"), ["Invalid link README.md: no-such-file.md"])
        self.assertEqual(validate(self.root, check="architecture diagram"), ["Invalid SVG root or viewBox"])
        self.assertEqual(validate(self.root, check="garbled text"), [])

    def test_without_a_name_the_errors_of_every_check_are_reported_in_order(self):
        (self.root / "docs/coverage-map.md").unlink()
        (self.root / "upstream.lock.json").touch()
        self.edit("skills/tdd/SKILL.md", lambda text: text.replace("name: tdd", "name: other"))
        self.edit("SYSTEM_PROMPT.md", lambda text: text + "\n\ufffd ledger " + "word " * 2000)
        self.edit("docs/architecture.svg", lambda _: "<svg/>")
        (self.root / "docs/audit/practices.md").unlink()  # Stops the requirement audit.
        self.edit("evals/cases.json", lambda text: json.dumps([
            case | {"skills": ["imaginary"]} if case["id"] == "send-back-ledger-block" else case for case in json.loads(text)]))
        self.edit(".codex-plugin/plugin.json", lambda text: json.dumps(json.loads(text) | {"hooks": {}}))
        errors = validate(self.root)
        starts = ("Missing docs/coverage-map.md", "Retired runtime dependency", "Invalid skill name", "Invalid link",
                  "Bare word ledger", "Garbled characters", "SYSTEM_PROMPT.md has", "Invalid SVG root",
                  "Cannot read ", "Unknown evaluation skill", "codex skill package declares")
        self.assertEqual([start for start in starts if not any(e.startswith(start) for e in errors)], [], errors)
        found = [next(i for i, error in enumerate(errors) if error.startswith(start)) for start in starts]
        self.assertEqual(found, sorted(found), errors)
        self.assertEqual(errors, [error for name in CHECKS for error in validate(self.root, check=name)])

    def test_an_unknown_name_is_an_error_that_lists_the_valid_names(self):
        for name in ("link", "", "Links"):
            with self.subTest(name), self.assertRaises(ValueError) as raised:
                validate(self.root, check=name)
            self.assertIn(repr(name), str(raised.exception))
            for valid in ("links", "skill metadata", "source reviews", "failure ledger"):
                self.assertIn(valid, str(raised.exception))


# Scripts that no check uses, each with the reason why its messages are not errors of this library.
# A check that is added later to one of these scripts is not noticed, and tests/error_reach.py leaves these scripts out.
NOT_CHECKS = {
    "creative_catalog": "prints the method catalogs of two skills for an agent to read",
    "pacific_time": "prints the current time",
    "ref_check": "compares a branch of the project under review with its remote",
    "review_scope": "identifies the changes under review in any project",
    "skill_check": "compares an installed copy of the skills with GitHub",
    "sync_profiles": "writes the standing policy into the user's profiles",
}


# The functions that run the checks, and where they may write a message of their own.
RUNNER = {"validate": ast.Raise, "run_checks": ast.ExceptHandler}


def writes_errors(function):
    """Whether a function yields, or holds text with a space, as a message has. Printed text and docstrings do not count.

    A main() shows results and is no check. The runner may report that a check crashed: run_checks() does so where it catches
    the crash, and validate() may raise a message, because an exception is not a reported error.
    A message kept in a constant outside the function is not seen.
    """
    if function.name == "main":
        return False
    waiting = function.body[ast.get_docstring(function) is not None:]
    while waiting:
        node = waiting.pop()
        if isinstance(node, (ast.Yield, ast.YieldFrom)):
            return True
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and " " in node.value:
            return True
        printed = isinstance(node, ast.Call) and getattr(node.func, "id", None) == "print"
        if not printed and not isinstance(node, RUNNER.get(function.name, ())):
            waiting += ast.iter_child_nodes(node)
    return False


def outside_functions(tree):
    """The nodes that run when the script is loaded, except its imports, which use nothing yet."""
    nodes, waiting = [], [tree]
    while waiting:
        node = waiting.pop()
        if not isinstance(node, (ast.FunctionDef, ast.Import, ast.ImportFrom)):
            nodes.append(node)
            waiting += ast.iter_child_nodes(node)
    return nodes


def unregistered(folder, registered):
    """Scripts that no registered check uses, and functions that write errors, although no registered check is or calls them.

    A check uses a script when it, a function it calls or the code outside functions beside them names something from there.
    """
    trees = {path.relative_to(folder).with_suffix("").as_posix().replace("/", "."): ast.parse(path.read_text(encoding="utf-8"))
             for path in sorted(folder.rglob("*.py"))}
    functions, methods, imports = {}, {}, {}
    for module, tree in trees.items():
        for node in tree.body:
            if isinstance(node, ast.FunctionDef):
                functions[module, node.name] = node
            elif isinstance(node, ast.ClassDef):
                for item in node.body:
                    if isinstance(item, ast.FunctionDef):
                        functions[module, f"{node.name}.{item.name}"] = item
                        methods.setdefault(item.name, []).append((module, f"{node.name}.{item.name}"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module:
                imports |= {(module, name.asname or name.name): (node.module, name.name) for name in node.names}
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                imports |= {(module, name.asname or name.name): (name.name, None) for name in node.names}

    def references(module, nodes):
        names = [node for node in nodes if isinstance(node, ast.Name)]
        local = {node.arg for node in nodes if isinstance(node, ast.arg)}
        local |= {node.id for node in names if isinstance(node.ctx, ast.Store)}
        for name in {node.id for node in names} - local:
            yield imports.get((module, name), (module, name))
        for node in nodes:
            if isinstance(node, ast.Attribute):
                if not node.attr.startswith("__"):  # super().__init__() would reach every class.
                    yield from methods.get(node.attr, ())
                source = imports.get((module, getattr(node.value, "id", None)), (None, ""))
                if source[1] is None:  # The name stands for a whole module.
                    yield source[0], node.attr

    reached, used, waiting = set(), set(), list(registered)
    while waiting:
        key = waiting.pop()
        if key[0] in trees and key[0] not in used:
            used.add(key[0])
            waiting += [(module, None) for module, _ in references(key[0], outside_functions(trees[key[0]]))]
        if key in functions and key not in reached:
            reached.add(key)
            waiting += references(key[0], list(ast.walk(functions[key])))
        # Python itself calls these methods of a class.
        waiting += [method for method in functions.keys() - reached
                    if method[0] == key[0] and method[1].startswith(f"{key[1]}.__")]
    for module in sorted(trees.keys() - used - NOT_CHECKS.keys()):
        yield (f"scripts/{module.replace('.', '/')}.py is used by no registered check, so the validator would skip any check in "
               "it. If it checks this library, call it from a check in CHECKS in scripts/validate.py. If it does something "
               "else, add it with the reason to NOT_CHECKS in tests/test_named_checks.py.")
    for module, name in sorted(functions.keys() - reached):
        if module in used and writes_errors(functions[module, name]):
            yield (f"scripts/{module.replace('.', '/')}.py: {name}() writes errors, but no registered check is or calls it, so the validator "
                   "can skip them, or report them under no check name. Move the errors into a function that takes a "
                   "Library and add that function to CHECKS in scripts/validate.py, or call it from a check there.")


class Registration(unittest.TestCase):
    REGISTERED = [(check.__module__.removeprefix("scripts."), check.__name__) for check in CHECKS.values()]

    def planted(self, module, code, old="", files={}):
        """The findings after adding code to a script, or putting it in the place of old, and adding new scripts."""
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory) / "scripts"
            shutil.copytree(ROOT / "scripts", folder)
            path = folder / f"{module}.py"
            source = path.read_text(encoding="utf-8")
            self.assertIn(old, source)
            path.write_text(source.replace(old, code, 1) if old else f"{source}\n\n{code}\n", encoding="utf-8")
            for name, text in files.items():
                (folder / name).parent.mkdir(exist_ok=True)
                (folder / f"{name}.py").write_text(text, encoding="utf-8")
            return list(unregistered(folder, self.REGISTERED))

    def test_every_check_is_registered(self):
        errors = list(unregistered(ROOT / "scripts", self.REGISTERED))
        self.assertEqual(errors, [], "\n".join(errors))

    def test_a_planted_check_that_is_not_registered_is_named(self):
        for module, code in (
                ("validate", 'def planted(library):\n    yield "Planted"'),
                ("validate", 'def planted(library):\n    errors = [f"Missing {n}" for n in "ab"]\n    return errors'),
                ("validate", 'def planted(library):\n    raise ValueError("Planted error")'),
                ("validate", 'class Extra:\n    def planted(self):\n        return ["Planted error"]'),
                ("skill_integrity", 'def planted(root):\n    return ["Planted error"]'),
                ("audit_trace", 'def planted(root):\n    yield "Planted"')):
            with self.subTest(module=module, code=code):
                errors = self.planted(module, code)
                self.assertEqual(len(errors), 1, errors)
                self.assertRegex(errors[0], rf"^scripts/{module}\.py: (Extra\.)?planted\(\) writes errors")
                self.assertIn("add that function to CHECKS", errors[0])

    def test_a_new_script_that_no_check_uses_is_named_whatever_it_holds(self):
        check = 'def planted(library):\n    yield "Planted"\n'
        for name in ("new_check", "_new_check", "more/new_check"):
            for code in (check, 'print("Checked.")\n'):
                for how in ("", "\n\nimport new_check\n"):
                    with self.subTest(name=name, code=code, how=how):
                        errors = self.planted("validate", how, files={name: code})
                        self.assertEqual([error.split()[0] for error in errors], [f"scripts/{name}.py"])
                        self.assertIn("call it from a check in CHECKS", errors[0])
                        self.assertIn("add it with the reason to NOT_CHECKS", errors[0])

    def test_a_check_called_through_a_plain_import_is_registered_and_the_one_beside_it_is_not(self):
        start = "def links(library):\n"
        for how in ("import _new_check", "import _new_check as other", "from . import _new_check"):
            with self.subTest(how):
                called = f"    yield from {how.split()[-1]}.planted(library)\n"
                files = {"_new_check": 'def planted(library):\n    yield "Planted"\n\n\n'
                                       'def beside(library):\n    yield "Planted"\n'}
                errors = self.planted("validate", f"{how}\n\n\n{start}{called}", old=start, files=files)
                self.assertEqual([error.split(" writes")[0] for error in errors], ["scripts/_new_check.py: beside()"])

    def test_a_script_whose_constant_or_class_a_check_uses_is_used(self):
        start = "def links(library):\n"
        files = {"_new": 'LIMIT = 3\n\n\nclass Limits:\n    def __init__(self):\n        raise ValueError("Wrong limits")\n'}
        for before, used in (("from _new import LIMIT", "LIMIT"), ("import _new", "_new.LIMIT"), ("import _new", "_new.Limits()"),
                             ("from _new import Limits", "Limits()"), ("import _new\n\nHIGHEST = _new.LIMIT", "HIGHEST")):
            with self.subTest(before=before, used=used):
                errors = self.planted("validate", f"{before}\n\n\n{start}    used = {used}\n", old=start, files=files)
                found = [error.split(" writes")[0] for error in errors]
                # The class writes an error, which only a check that uses the class can report.
                self.assertEqual(found, [] if "Limits" in used else ["scripts/_new.py: Limits.__init__()"])
        errors = self.planted("validate", "import _new", files=files)
        self.assertEqual([error.split(",")[0] for error in errors], ["scripts/_new.py is used by no registered check"])

    def test_every_exception_names_a_script(self):
        self.assertEqual([name for name in NOT_CHECKS if not (ROOT / f"scripts/{name}.py").is_file()], [],
                         "Remove these entries from NOT_CHECKS: the scripts are gone.")

    def test_an_error_written_by_the_runner_itself_is_found(self):
        for start, runner in (("    errors, reported = [], set()\n", "run_checks"),
                              ("    library = Library(root, source, base_ref)\n", "validate")):
            with self.subTest(runner):
                errors = self.planted("validate", start + '    errors = ["Planted error"]\n', old=start)
                self.assertEqual([error.split(" writes")[0] for error in errors], [f"scripts/validate.py: {runner}()"])

    def test_helpers_of_a_check_and_ordinary_functions_are_not_checks(self):
        start = "def links(library):\n"
        self.assertEqual(self.planted("validate", 'def helper():\n    yield "Planted"\n\n\n' + start
                                      + "    yield from helper()\n", old=start), [])
        self.assertEqual(self.planted("skill_integrity", 'def main():\n    from validate import validate\n'
                                      '    errors = validate(check="skill integrity")\n    show(errors)\n\n\n'
                                      'def show(errors):\n    print(errors or "All is well.")'), [])


if __name__ == "__main__":
    unittest.main()
