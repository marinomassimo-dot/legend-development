#!/usr/bin/env python3
"""ADV-461 independent check of the A1 partner copy (python3 -I; reads files from disk, shares no replacement list with the build).

1. Counter(numbers and capitalised codes of the A1 v1.2 text) - fragments removed by MAPPING_A1_V1_2_adv461.tsv + fragments added by it
   + tokens of the appended annex == Counter(copy). (Same token definitions as the ADV-457 library, imported for the regexes only.)
2. The copy ends with the annex file, byte for byte; the copy minus the annex has the same number of lines as the source.
3. Annex numbers: each is found in the Table C row of its code (joint sheet v1.4), in the copy or in the key data.
4. Residual internal-id scan over the copy (ADV-n, RP-n, bare ADV, adv-n in a file name, ruling, ticket).
5. Sources unchanged: sha-256 of A1 v1.1 (ADV-458), of v1.2 (the build receipt), of the ADV-459 manifest as pinned in git (no modified tracked
   file under the brainstorm folder); the ADV-458 files unedited.
6. Label check on the v1.1 -> v1.2 step (informational, not a gate): the numbers and codes that v1.2 adds or removes against v1.1.
Exit 0 only if 1 to 5 pass."""
import collections
import csv
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
sys.path.insert(0, os.path.join(BRAIN, "adv457_partner_copy_hygiene_sci_20261204", "receipts"))
from partner_copy_lib_adv457 import LABEL_RE, NUM_RE, RESIDUAL  # noqa: E402

NAME = "ADDENDUM_A1_V1_2_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md"
V11 = os.path.join(BRAIN, "adv458_addendum_a1_v1_1_sci_20261204", NAME.replace("V1_2", "V1_1"))
V12 = os.path.join(FOLDER, NAME)
COPY = V12.replace(".md", "_PARTNER_COPY.md")
MAP = os.path.join(FOLDER, "MAPPING_A1_V1_2_adv461.tsv")
ANNEX = os.path.join(FOLDER, "ANNEX_A1_V1_2_adv461.txt")
NUM_STRICT = re.compile(r"(?<![A-Za-z])\d+(?:[.,]\d+)*")


def read(p):
    return open(p, encoding="utf8").read()


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def tok(t):
    return collections.Counter(NUM_RE.findall(t)), collections.Counter(LABEL_RE.findall(t))


out, ok = [], True
src, copy, annex = read(V12), read(COPY), read(ANNEX)
n, l = tok(src)
n, l = collections.Counter(n), collections.Counter(l)
rows = list(csv.DictReader(open(MAP, encoding="utf8"), delimiter="\t"))
for r in rows:
    a, b = tok(r["source_fragment"].replace("\\n", "\n"))
    n.subtract(a)
    l.subtract(b)
    a, b = tok(r["copy_fragment"].replace("\\n", "\n"))
    n.update(a)
    l.update(b)
neg = any(v < 0 for v in list(n.values()) + list(l.values()))
a, b = tok(annex)
n.update(a)
l.update(b)
cn, cl = tok(copy)
g_n, g_l = (+n == cn), (+l == cl)
out.append(f"1. mapping rows {len(rows)}; removed fragment missing from the running multiset: {neg}; number check {'PASS' if g_n else 'FAIL'}; label check {'PASS' if g_l else 'FAIL'}"
           f" (source numbers {sum(tok(src)[0].values())}, copy numbers {sum(cn.values())}; source labels {sum(tok(src)[1].values())}, copy labels {sum(cl.values())})")
ok &= g_n and g_l and not neg
out.append(f"2. copy ends with the annex file byte for byte: {copy.endswith(annex)}; lines before the annex {copy[:len(copy) - len(annex)].count(chr(10))} vs source {src.count(chr(10))}")
ok &= copy.endswith(annex) and copy[:len(copy) - len(annex)].count("\n") == src.count("\n")

tc = {r["id"]: " ".join(r.values()) for r in csv.DictReader(open(os.path.join(BRAIN, "adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204", "TABLE_C_DECISIONS_V1_4.tsv"), encoding="utf8"), delimiter="\t")}
bad = []
for line in annex.splitlines():
    m = re.match(r"\| (D23|D24|L13) \|", line)
    if m:
        allowed = set(NUM_STRICT.findall(tc[m.group(1)])) | set(NUM_STRICT.findall(copy.split("## Annex")[0]))
        g2 = re.sub(r"\((?:questions?) [^)]*\)", "", line)
        extra = [x for x in NUM_STRICT.findall(g2) if x not in allowed]
        if extra:
            bad.append((m.group(1), extra))
rest = [x for x in NUM_STRICT.findall(annex) if x not in set(NUM_STRICT.findall(copy.split("## Annex")[0])) | {"6", "8", "3", "20261204"} |  # 20261204 is the date in the file name of the index page the annex names; 6, 8, 3: question numbers and the count of eight questions
         set(NUM_STRICT.findall(" ".join(tc[k] for k in ("D23", "D24", "L13"))))]
out.append(f"3. annex numbers: per-code glosses found in their Table C row or the copy: {'PASS' if not bad else bad}; other annex numbers not in the copy body: {rest}")
ok &= not bad and not rest

res = 0
for nm, rx in RESIDUAL.items():
    for m in rx.finditer(copy):
        res += 1
        out.append(f"   RESIDUAL {nm} at line {copy.count(chr(10), 0, m.start()) + 1}: ...{copy[max(0, m.start() - 40):m.end() + 40]!r}")
out.append(f"4. residual internal ids in the copy: {res}")
ok &= res == 0

receipt = json.load(open(os.path.join(FOLDER, "BUILD_RECEIPT_A1_V1_2.json")))
out.append(f"5. v1.1 sha {sha(V11)[:12]} (expected a393c389bc31): {sha(V11).startswith('a393c389bc31')}; v1.2 sha matches the build receipt: {sha(V12) == receipt['output_sha256']}")
ok &= sha(V11).startswith("a393c389bc31") and sha(V12) == receipt["output_sha256"]
git = subprocess.run(["git", "status", "--porcelain", "--", BRAIN], capture_output=True, text=True, cwd=BRAIN).stdout
modified = [x for x in git.splitlines() if x[:2].strip() in ("M", "D", "R", "MM", "AM") and os.path.basename(FOLDER) not in x]  # own folder excluded: it is rebuilt by this window
out.append(f"   git: modified or deleted tracked files under the brainstorm folder: {len(modified)} {modified[:3]}")
ok &= not modified

s11 = read(V11)
n11, l11 = tok(s11)
n12, l12 = tok(src)
out.append("6. v1.1 -> v1.2 (informational): numbers added " + str(dict(sorted((n12 - n11).items()))) + "; numbers removed " + str(dict(sorted((n11 - n12).items()))))
out.append("   codes added " + str(dict(sorted((l12 - l11).items()))) + "; codes removed " + str(dict(sorted((l11 - l12).items()))))
out.append("RESULT " + ("PASS" if ok else "FAIL"))
txt = "\n".join(out) + "\n"
open(os.path.join(FOLDER, "LOG_check_adv461.txt"), "w", encoding="utf8").write(txt)
sys.stdout.write(txt)
sys.exit(0 if ok else 1)
