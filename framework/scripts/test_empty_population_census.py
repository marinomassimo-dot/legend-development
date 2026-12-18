#!/usr/bin/env python3
"""Tests for empty_population_census.py: each shape it looks for, the denominators it prints, and the line that says nothing was examined (ADV-660, principle 3a)."""
from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import empty_population_census as epc  # noqa: E402


class Shapes(unittest.TestCase):
    def test_a_test_with_no_assertion_is_listed_and_one_with_an_assertion_is_not(self) -> None:
        got = epc.scan_suite("import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        run()\n    def test_b(self):\n        self.assertTrue(run())\n    def test_c(self):\n        assert run()\n")
        self.assertEqual((got["tests"], got["assertion_free"]), (3, ["test_a"]))

    def test_a_loop_over_a_glob_is_vacuous_unless_the_population_is_proved(self) -> None:
        bare = "def test_x(self):\n    for p in D.glob('*.tsv'):\n        self.assertFalse(bad(p))\n"
        counted = "def test_x(self):\n    files = sorted(D.glob('*.tsv'))\n    self.assertTrue(files)\n    for p in files:\n        self.assertFalse(bad(p))\n"
        length = "def test_x(self):\n    for p in D.glob('*.tsv'):\n        self.assertFalse(bad(p))\n    self.assertGreater(len(list(D.glob('*.tsv'))), 0)\n"
        counter = "def test_x(self):\n    n = 0\n    for p in D.glob('*.tsv'):\n        n += 1\n        self.assertFalse(bad(p))\n    self.assertTrue(n)\n"
        skipped = "def test_x(self):\n    files = sorted(D.glob('*.tsv'))\n    if not files:\n        self.skipTest('none')\n    for p in files:\n        self.assertFalse(bad(p))\n"
        self.assertEqual(len(epc.scan_suite(bare)["vacuous"]), 1)
        for name, text in (("counted", counted), ("length", length), ("counter", counter), ("skipped", skipped)):
            self.assertEqual(epc.scan_suite(text)["vacuous"], [], name)

    def test_a_loop_that_is_not_over_a_listing_or_does_not_assert_is_not_listed(self) -> None:
        self.assertEqual(epc.scan_suite("def test_x(self):\n    for n in ast.walk(tree):\n        self.assertTrue(n)\n")["vacuous"], [])
        self.assertEqual(epc.scan_suite("def test_x(self):\n    for n in (1, 2):\n        self.assertTrue(n)\n")["vacuous"], [])
        self.assertEqual(epc.scan_suite("def test_x(self):\n    for p in D.glob('*'):\n        print(p)\n    self.assertTrue(1)\n")["vacuous"], [])

    def test_a_sleep_of_a_tenth_of_a_second_or_more_or_of_unknown_length_is_listed(self) -> None:
        got = epc.scan_suite("def test_x(self):\n    time.sleep(0.3)\n    time.sleep(0.01)\n    time.sleep(n)\n    self.assertTrue(1)\n")
        self.assertEqual(len(got["sleeps"]), 2)

    def test_a_script_style_suite_is_counted_and_not_listed(self) -> None:
        got = epc.scan_suite("import sys\nassert 1 == 1\nprint('ok')\n")
        self.assertTrue(got["script_style"])
        self.assertEqual(got["assertion_free"], [])

    def test_an_optional_comparand_is_listed(self) -> None:
        self.assertEqual(len(epc.scan_tool("def f():\n    if expected and hashes[name] != expected:\n        raise ValueError\n    if expected and expected != value:\n        pass\n")), 2)
        self.assertEqual(epc.scan_tool("def f():\n    if expected is None or hashes[name] != expected:\n        raise ValueError\n"), [])


class Census(unittest.TestCase):
    def make(self, files: dict[str, str]) -> Path:
        tmp = Path(tempfile.mkdtemp(prefix="census-test-"))
        self.addCleanup(lambda: __import__("shutil").rmtree(tmp, ignore_errors=True))
        for name, text in files.items():
            (tmp / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp / name).write_text(text, encoding="utf-8")
        return tmp

    def test_every_line_carries_its_denominator(self) -> None:
        root = self.make({"test_a.py": "class T:\n    def test_a(self):\n        run()\n    def test_b(self):\n        assert run()\n", "tool.py": "if expected and x != expected:\n    pass\n"})
        out = "\n".join(epc.census(root))
        self.assertIn("POPULATION: 2 python file(s): 1 suite(s) with 2 test function(s), 0 script-style suite(s), 0 unparsed; 1 tool(s)", out)
        self.assertIn("1 assertion-free tests (pass when nothing raises), of 2 test function(s)", out)
        self.assertIn("1 optional comparands in tools (`if expected and X != expected`), in 1 tool(s)", out)
        self.assertNotIn("NOTHING EXAMINED", out)

    def test_an_empty_tree_says_nothing_was_examined_rather_than_reading_clean(self) -> None:
        out = "\n".join(epc.census(self.make({"README.md": "x"})))
        self.assertIn("POPULATION: 0 python file(s)", out)
        self.assertIn("NOTHING EXAMINED", out)                                        # the same output as a clean tree would be the shape this tool exists to find
        self.assertIn("0 assertion-free tests", out)

    def test_a_suite_that_has_no_test_function_does_not_count_as_examined_tests(self) -> None:
        out = "\n".join(epc.census(self.make({"test_script.py": "print('ok')\n"})))
        self.assertIn("1 script-style suite(s)", out)
        self.assertIn("NOTHING EXAMINED", out)

    def test_the_listing_is_bounded_and_the_count_is_not(self) -> None:
        text = "class T:\n" + "".join(f"    def test_{i}(self):\n        run()\n" for i in range(12))
        out = "\n".join(epc.census(self.make({"test_many.py": text}), listing=3))
        self.assertIn("12 assertion-free tests", out)
        self.assertIn("... 9 more", out)

    def test_the_command_line_prints_and_never_fails_the_caller(self) -> None:
        root = self.make({"test_a.py": "def test_a():\n    pass\n"})
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.assertEqual(epc.main(["--root", str(root)]), 0)
        self.assertIn("POPULATION:", buffer.getvalue())
        with redirect_stdout(io.StringIO()):
            self.assertEqual(epc.main(["--root", str(root / "absent")]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
