"""One named check can run alone, and the full run leaves no check out."""
import ast
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate import CHECKS, ROOT, validate


class NamedChecks(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve() / "library"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__", "upstream", ".env*"))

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
        (self.root / "docs/audit/practices.md").unlink()  # Crashes the requirement audit.
        self.edit("evals/cases.json", lambda text: json.dumps([
            case | {"skills": ["imaginary"]} if case["id"] == "send-back-ledger-block" else case for case in json.loads(text)]))
        self.edit(".codex-plugin/plugin.json", lambda text: json.dumps(json.loads(text) | {"hooks": {}}))
        errors = validate(self.root)
        starts = ("Missing docs/coverage-map.md", "Retired runtime dependency", "Invalid skill name", "Invalid link",
                  "Bare word ledger", "Garbled characters", "SYSTEM_PROMPT.md has", "Invalid SVG root",
                  "Invalid requirement audit: ", "Unknown evaluation skill", "codex skill package declares")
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


def library_scripts(folder):
    """{module: syntax tree} for the validator and every public script it imports, directly or not."""
    trees, waiting = {}, ["validate"]
    while waiting:
        module = waiting.pop()
        if module in trees:
            continue
        trees[module] = ast.parse((folder / f"{module}.py").read_text(encoding="utf-8"))
        waiting += [node.module for node in ast.walk(trees[module]) if isinstance(node, ast.ImportFrom) and node.module
                    and not node.module.startswith("_") and (folder / f"{node.module}.py").is_file()]
    return trees


def writes_errors(function):
    """Whether a function yields, or holds text with a space, as a message has. Printed text and docstrings do not count.

    A main() shows results and is no check. The runner, validate(), may raise a message: an exception is not a reported error.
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
        if not printed and not (function.name == "validate" and isinstance(node, ast.Raise)):
            waiting += ast.iter_child_nodes(node)
    return False


def unregistered(folder, registered):
    """Functions that write errors, although no registered check is or calls them."""
    trees = library_scripts(folder)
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
            if isinstance(node, ast.ImportFrom):
                imports |= {(module, name.asname or name.name): (node.module, name.name) for name in node.names}

    def calls(key):
        module, nodes = key[0], list(ast.walk(functions[key]))
        names = [node for node in nodes if isinstance(node, ast.Name)]
        local = {node.arg for node in nodes if isinstance(node, ast.arg)}
        local |= {node.id for node in names if isinstance(node.ctx, ast.Store)}
        for name in {node.id for node in names} - local:
            yield imports.get((module, name), (module, name))
        for node in nodes:
            if isinstance(node, ast.Attribute):
                yield from methods.get(node.attr, ())

    reached, waiting = set(), [("validate", name) for name in registered]
    while waiting:
        key = waiting.pop()
        if key in functions and key not in reached:
            reached.add(key)
            waiting += calls(key)
    for module, name in sorted(functions.keys() - reached):
        if writes_errors(functions[module, name]):
            yield (f"scripts/{module}.py: {name}() writes errors, but no registered check is or calls it, so the validator "
                   "can skip them, or report them under no check name. Move the errors into a function that takes a "
                   "Library and add that function to CHECKS in scripts/validate.py, or call it from a check there.")


class Registration(unittest.TestCase):
    REGISTERED = [check.__name__ for check in CHECKS.values()]

    def planted(self, module, code, old=""):
        """The findings after adding code to a script, or putting it in the place of old."""
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory) / "scripts"
            shutil.copytree(ROOT / "scripts", folder)
            path = folder / f"{module}.py"
            source = path.read_text(encoding="utf-8")
            self.assertIn(old, source)
            path.write_text(source.replace(old, code, 1) if old else f"{source}\n\n{code}\n", encoding="utf-8")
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

    def test_an_error_written_by_the_runner_itself_is_found(self):
        start = "    errors = []\n"
        errors = self.planted("validate", start + '    errors.append("Planted error")\n', old=start)
        self.assertEqual([error.split(" writes")[0] for error in errors], ["scripts/validate.py: validate()"])

    def test_helpers_of_a_check_and_ordinary_functions_are_not_checks(self):
        start = "def links(library):\n"
        self.assertEqual(self.planted("validate", 'def helper():\n    yield "Planted"\n\n\n' + start
                                      + "    yield from helper()\n", old=start), [])
        self.assertEqual(self.planted("skill_integrity", 'def main():\n    from validate import validate\n'
                                      '    errors = validate(check="skill integrity")\n    show(errors)\n\n\n'
                                      'def show(errors):\n    print(errors or "All is well.")'), [])


if __name__ == "__main__":
    unittest.main()
