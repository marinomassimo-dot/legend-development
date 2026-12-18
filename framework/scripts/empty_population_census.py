#!/usr/bin/env python3
"""Census of checks that would print the same thing if the population they examine were empty (principle 3a of harness_development_principles.md). Read-only, print-only.

Why this exists (ADV-660, 2026-12-18). Six times in one day a check reported a pass while examining nothing or the wrong set: a suite that walked the disk instead of the index, a suite with no
`__main__` that counted zero tests, `paired rows 0` printed for a library with nothing to pair, `if expected and hashes != expected` skipping an empty comparand, a count of commits read as work at
risk, and a test that slept 0.3 s for a state it never observed. This tool looks for the same shapes by search instead of by accident, and prints the DENOMINATOR of every line: how many suites,
tests, loops and tools it examined. A line that says "0 found" beside "0 examined" is not a clean line, and the tool says so.

    python3 framework/scripts/empty_population_census.py              # the whole tree: test suites (tracked or untracked, not ignored) and tools
    python3 framework/scripts/empty_population_census.py --list 30    # name up to 30 candidates per shape (default 8)
    python3 framework/scripts/empty_population_census.py --root DIR   # another tree

What it looks for (static, by the syntax tree; each is a CANDIDATE for a human to read, never a verdict):
  1. assertion-free tests: a `test_*` function with no assert call, no `raise` and no `skipTest`. It passes when nothing raises, so it is only as good as the callee's count.
  2. vacuous loops: a `for` over a glob, a directory listing or a walk whose body asserts, in a function that never asserts the population itself (a length, a truth test of the list or a name
     bound to it) outside the loop. If the glob matches nothing it is green.
  3. sleeps in tests: `time.sleep(x)` with x of 0.1 s or more, or not a literal. A sleep stands for a state; the state may not have arrived (CI #4141, 2026-12-18).
  4. optional comparands in tools: `if expected and X != expected` and its relatives. An empty comparand skips the comparison without saying so.
  5. script-style suites (no test function): counted and not flagged: `classify_suite` already reads any output of a script as having run, and a suite with no output is ZERO_TESTS.
The landing gate's own denominator is printed by `safe_push.py` (`LANDING COVERAGE:`). Exit code 0 always: this is a census, not a gate.
"""
from __future__ import annotations

import argparse
import ast
import re
import subprocess
import sys
from pathlib import Path

GLOBBY = ("glob", "rglob", "iterdir", "walk", "listdir", "scandir", "ls-files")
OPTIONAL = re.compile(r"^\s*(?:el)?if\s+(?:expected|digest|pinned|checksum|sha\w*)\w*\s+and\s+[^:]*?(?:!=|==)[^:]*:", re.M)
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}


def call_name(node: ast.AST) -> str:
    if isinstance(node, ast.Call):
        f = node.func
        return f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")
    return ""


def is_assertion(node: ast.AST) -> bool:
    if isinstance(node, (ast.Assert, ast.Raise)):
        return True
    name = call_name(node)
    return bool(name) and (name.startswith("assert") or name in {"fail", "skipTest", "exit", "_exit"})


def has_assertion(fn: ast.AST) -> bool:
    return any(is_assertion(n) for n in ast.walk(fn)) or any(
        isinstance(n, ast.With) and any(call_name(i.context_expr).startswith("assert") for i in n.items) for n in ast.walk(fn))


def test_functions(tree: ast.AST) -> list[ast.AST]:
    return [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test")]


def bindings(fn: ast.AST) -> dict[str, str]:
    """name -> source of the value bound to it by a plain assignment inside the function (one level is enough for `files = sorted(d.glob(..))`)."""
    out: dict[str, str] = {}
    for n in ast.walk(fn):
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            out[n.targets[0].id] = ast.unparse(n.value)
    return out


def vacuous_loops(fn: ast.AST) -> list[str]:
    """`for` statements over a glob-like iterable, with an assertion in the body, in a function with no assertion or guard about the population outside the loop. The population is proved when
    something outside the loop (an assertion, or an `if` that skips, asserts, raises or returns) mentions the iterable, a name bound to it, `len(`, or a name the loop body counts into."""
    bound = bindings(fn)
    loops = []
    for n in ast.walk(fn):
        if not isinstance(n, ast.For):
            continue
        text = ast.unparse(n.iter)
        expanded = text + " " + " ".join(bound.get(x.id, "") for x in ast.walk(n.iter) if isinstance(x, ast.Name))
        if text.startswith("ast.walk") or not any(g in expanded for g in GLOBBY) or not any(is_assertion(x) for b in n.body for x in ast.walk(b)):
            continue
        inside = {id(x) for b in n.body for x in ast.walk(b)}
        counted = {t.id for b in n.body for x in ast.walk(b) for t in ([x.target] if isinstance(x, ast.AugAssign) else x.targets if isinstance(x, ast.Assign) else [])
                   if isinstance(t, ast.Name)}
        names = {x.id for x in ast.walk(n.iter) if isinstance(x, ast.Name)} | {k for k, v in bound.items() if v and v in text} | counted
        proof = False
        for x in ast.walk(fn):
            if id(x) in inside:
                continue
            if isinstance(x, ast.If):
                guard = ast.unparse(x.test)
                if any(is_assertion(y) or isinstance(y, ast.Return) for b in x.body for y in ast.walk(b)) and (text in guard or any(re.search(rf"\b{re.escape(k)}\b", guard) for k in names)):
                    proof = True
            elif is_assertion(x):
                seen = ast.unparse(x)
                if "len(" in seen or text in seen or any(re.search(rf"\b{re.escape(k)}\b", seen) for k in names):
                    proof = True
        if not proof:
            loops.append(f"line {n.lineno}: for ... in {text[:70]}")
    return loops


def sleeps(fn: ast.AST) -> list[str]:
    found = []
    for n in ast.walk(fn):
        if call_name(n) == "sleep" and isinstance(n, ast.Call) and n.args:
            arg = n.args[0]
            value = arg.value if isinstance(arg, ast.Constant) and isinstance(arg.value, (int, float)) else None
            if value is None or value >= 0.1:
                found.append(f"line {n.lineno}: sleep({'?' if value is None else value})")
    return found


def scan_suite(source: str) -> dict:
    """Candidates in one suite's source: assertion-free tests, vacuous loops, sleeps; `tests` is the denominator; `script_style` is true when there is no test function."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return {"tests": 0, "script_style": False, "unparsed": True, "assertion_free": [], "vacuous": [], "sleeps": []}
    tests = test_functions(tree)
    return {"tests": len(tests), "script_style": not tests, "unparsed": False,
            "assertion_free": [t.name for t in tests if not has_assertion(t)],
            "vacuous": [f"{t.name} {loop}" for t in tests for loop in vacuous_loops(t)],
            "sleeps": [f"{t.name} {s}" for t in tests for s in sleeps(t)]}


def scan_tool(source: str) -> list[str]:
    return [f"line {source.count(chr(10), 0, m.start()) + 1}: {m.group(0).strip()[:90]}" for m in OPTIONAL.finditer(source)]


def python_files(root: Path) -> list[str]:
    if (root / ".git").exists():
        done = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "*.py"], cwd=root, capture_output=True, text=True)
        if done.returncode == 0:
            return sorted(p for p in done.stdout.split("\0") if p)
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*.py") if not SKIP_DIRS & set(p.relative_to(root).parts))


def census(root: Path, listing: int = 8) -> list[str]:
    files = python_files(root)
    suites = [f for f in files if Path(f).name.startswith("test_")]
    tools = [f for f in files if not Path(f).name.startswith("test_")]
    total = {"tests": 0, "script": 0, "unparsed": 0}
    shapes: dict[str, list[str]] = {"assertion_free": [], "vacuous": [], "sleeps": []}
    for f in suites:
        got = scan_suite((root / f).read_text(encoding="utf-8", errors="replace"))
        total["tests"] += got["tests"]
        total["script"] += got["script_style"] and not got["unparsed"]
        total["unparsed"] += got["unparsed"]
        for key in shapes:
            shapes[key] += [f"{f}::{x}" for x in got[key]]
    optional: list[str] = []
    for f in tools:
        optional += [f"{f}: {x}" for x in scan_tool((root / f).read_text(encoding="utf-8", errors="replace"))]
    out = [f"POPULATION: {len(files)} python file(s): {len(suites)} suite(s) with {total['tests']} test function(s), {total['script']} script-style suite(s), {total['unparsed']} unparsed; {len(tools)} tool(s)"]
    if not suites or not total["tests"]:
        out.append("NOTHING EXAMINED: no suite or no test function was found under this root, so every count below is 0 of 0 and says nothing about the tree")
    rows = (("assertion-free tests (pass when nothing raises)", shapes["assertion_free"], f"of {total['tests']} test function(s)"),
            ("loops over a glob or listing, asserting, with no assertion about the population", shapes["vacuous"], f"in {len(suites)} suite(s)"),
            ("sleeps of 0.1 s or more, or of unknown length, in tests", shapes["sleeps"], f"in {total['tests']} test function(s)"),
            ("optional comparands in tools (`if expected and X != expected`)", optional, f"in {len(tools)} tool(s)"))
    for title, items, of in rows:
        out.append(f"{len(items)} {title}, {of}")
        out += [f"    {x}" for x in items[:listing]] + ([f"    ... {len(items) - listing} more"] if len(items) > listing else [])
    out.append("Candidates to read, never verdicts: the callee may count, the glob may be proved elsewhere, the comparand may be optional by design. Print-only; no gate.")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=None, help="tree to examine (default: the checkout holding this file)")
    parser.add_argument("--list", type=int, default=8, help="candidates named per shape (default 8)")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[2]
    if not root.is_dir():
        print(f"REFUSED: {root} is not a directory")
        return 2
    print("\n".join(census(root, args.list)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
