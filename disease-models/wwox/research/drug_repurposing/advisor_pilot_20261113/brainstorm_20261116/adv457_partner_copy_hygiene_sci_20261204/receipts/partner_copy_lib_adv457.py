#!/usr/bin/env python3
"""ADV-457 shared library for the partner-copy build scripts (stdlib only, run with python3 -I).

A build script lists replacements as R(label, ids, points_to, old, new, count). The library:
  1. checks the frozen source's sha-256 (refuses if the source changed since it was read);
  2. finds every occurrence of every `old` in the source, asserts the count, asserts that no two
     occurrences overlap, and builds the copy in one pass (nothing else in the source is touched);
  3. writes the copy as a NEW file (never the source's path) and a per-document mapping TSV with one
     row per occurrence: source line, removed ids, what each pointed to, old and new fragment;
  4. runs the number and label check: the multiset of numbers and of outcome-label tokens of the
     source, minus those inside the removed fragments, plus those inside the new fragments, must
     equal the multiset of the copy, exactly; it prints every number or label that was removed
     (so each can be read by a person: all should be the digits of a removed id, a line reference
     or a removed fragment named in the mapping);
  5. checks the line-level diff: every changed line holds at least one listed occurrence;
  6. scans the copy for residual internal ids (ADV-n, RP-n, case-insensitive adv-n in file names,
     'ruling', bare 'ADV').
"""
import collections
import difflib
import hashlib
import os
import re
import sys
from dataclasses import dataclass

NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")
LABEL_RE = re.compile(r"\b(?:[A-Z]{2,}[A-Z0-9]*(?:-[A-Z0-9]+)*|[A-Z]\d+[a-z]?)\b")
RESIDUAL = {
    "ADV-n": re.compile(r"\bADV[- ]?\d+[A-Za-z]?\b"),
    "RP-n": re.compile(r"\bRP-\d+\b"),
    "adv-n in a file or folder name (case-insensitive)": re.compile(r"(?i)\badv\d+_|_adv\d+[_.]"),
    "bare ADV": re.compile(r"\bADV\b"),
    "ruling": re.compile(r"(?i)\bruling"),
    "ticket": re.compile(r"(?i)\bticket"),
}


@dataclass(frozen=True)
class R:
    label: str      # short name of the replacement
    ids: str        # the internal ids / letters / phrase removed (human readable)
    points_to: str  # what they pointed to (so nothing is lost for the programme)
    old: str
    new: str
    count: int      # expected number of occurrences in the frozen source


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def tokens(text):
    return collections.Counter(NUM_RE.findall(text)), collections.Counter(LABEL_RE.findall(text))


def find_all(text, sub):
    out, i = [], 0
    while True:
        j = text.find(sub, i)
        if j < 0:
            return out
        out.append(j)
        i = j + 1


def one_line(s):
    return s.replace("\t", " ").replace("\n", "\\n")


def build(doc, src, out, mapping, reps, expect_sha, extra_check=None):
    assert os.path.abspath(src) != os.path.abspath(out), "output must be a NEW file"
    got = sha256(src)
    assert got == expect_sha, f"{doc}: source changed since it was read: {got} != {expect_sha}"
    text = open(src, encoding="utf8").read()
    spans = []  # (start, end, new, rep)
    for r in reps:
        pos = find_all(text, r.old)
        assert len(pos) == r.count, f"{doc}: {r.label}: expected {r.count} occurrences, found {len(pos)}"
        for p in pos:
            spans.append((p, p + len(r.old), r.new, r))
    spans.sort(key=lambda s: s[0])
    for a, b in zip(spans, spans[1:]):
        assert a[1] <= b[0], f"{doc}: overlapping replacements {a[3].label} / {b[3].label}"
    parts, cur = [], 0
    for s, e, new, _ in spans:
        parts.append(text[cur:s])
        parts.append(new)
        cur = e
    parts.append(text[cur:])
    copy = "".join(parts)
    with open(out, "w", encoding="utf8") as f:
        f.write(copy)
    # mapping
    with open(mapping, "w", encoding="utf8") as f:
        f.write("doc\tsource_file\tsource_line\treplacement\tremoved_ids\tpointed_to\tsource_fragment\tcopy_fragment\n")
        for s, e, new, r in spans:
            line = text.count("\n", 0, s) + 1
            f.write("\t".join([doc, os.path.basename(src), str(line), r.label, one_line(r.ids),
                               one_line(r.points_to), one_line(r.old), one_line(new)]) + "\n")
    report = verify(doc, text, copy, spans)
    if extra_check:
        report += extra_check(text, copy)
    assert sha256(src) == expect_sha, "source was modified during the build"
    return report


def verify(doc, text, copy, spans):
    lines = []
    ok = True
    sn, sl = tokens(text)
    cn, cl = tokens(copy)
    rem_n, add_n = collections.Counter(), collections.Counter()
    rem_l, add_l = collections.Counter(), collections.Counter()
    for _, _, new, r in spans:
        a, b = tokens(r.old)
        rem_n.update(a)
        rem_l.update(b)
        a, b = tokens(new)
        add_n.update(a)
        add_l.update(b)
    exp_n = (sn - rem_n) + add_n
    exp_l = (sl - rem_l) + add_l
    lines.append(f"[{doc}] source numbers {sum(sn.values())}, copy numbers {sum(cn.values())}; source labels {sum(sl.values())}, copy labels {sum(cl.values())}")
    if exp_n != cn:
        ok = False
        lines.append(f"  NUMBER CHECK FAILED: missing {dict(exp_n - cn)} extra {dict(cn - exp_n)}")
    else:
        lines.append("  number check: PASS (every number of the source is in the copy with the same multiplicity, except the ones inside the removed fragments below)")
    if exp_l != cl:
        ok = False
        lines.append(f"  LABEL CHECK FAILED: missing {dict(exp_l - cl)} extra {dict(cl - exp_l)}")
    else:
        lines.append("  label check: PASS (every outcome label / capitalised code of the source is in the copy with the same multiplicity, except the ones inside the removed fragments below)")
    net_n = (rem_n - add_n)
    net_l = (rem_l - add_l)
    lines.append(f"  numbers that leave with removed fragments (net): {dict(sorted(net_n.items()))}")
    lines.append(f"  numbers added by glosses (net): {dict(sorted((add_n - rem_n).items()))}")
    lines.append(f"  label tokens that leave (net): {dict(sorted(net_l.items()))}")
    lines.append(f"  label tokens added by glosses (net): {dict(sorted((add_l - rem_l).items()))}")
    # line-level diff
    sl_lines, cl_lines = text.split("\n"), copy.split("\n")
    changed_src = set()
    for s, e, _, _ in spans:
        a = text.count("\n", 0, s) + 1
        b = text.count("\n", 0, e) + 1
        changed_src.update(range(a, b + 1))
    sm = difflib.SequenceMatcher(None, sl_lines, cl_lines, autojunk=False)
    diff_src = set()
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            diff_src.update(range(i1 + 1, i2 + 1))
    stray = diff_src - changed_src
    if stray or len(sl_lines) != len(cl_lines):
        ok = False
        lines.append(f"  LINE CHECK FAILED: lines differing without a listed occurrence {sorted(stray)}; line counts {len(sl_lines)} vs {len(cl_lines)}")
    else:
        lines.append(f"  line check: PASS ({len(diff_src)} changed lines of {len(sl_lines)}, each holds a listed occurrence; line count unchanged)")
    # residuals
    for name, rx in RESIDUAL.items():
        for m in rx.finditer(copy):
            ln = copy.count("\n", 0, m.start()) + 1
            ctx = copy[max(0, m.start() - 40): m.end() + 40].replace("\n", " ")
            lines.append(f"  RESIDUAL {name} at copy line {ln}: ...{ctx}...")
    lines.append(f"  RESULT {'PASS' if ok else 'FAIL'}")
    assert ok, "\n".join(lines)
    return "\n".join(lines) + "\n"


def main_write(path, report):
    with open(path, "w", encoding="utf8") as f:
        f.write(report)
    sys.stdout.write(report)
