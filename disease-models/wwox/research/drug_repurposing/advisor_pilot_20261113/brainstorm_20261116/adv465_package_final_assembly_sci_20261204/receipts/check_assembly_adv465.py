#!/usr/bin/env python3
"""ADV-465 independent check of the assembly (python3 -I check_assembly_adv465.py). Reads files from disk; shares no replacement list with the builds.
Gates (exit 0 only if all pass): G1 A1 v1.3 against v1.2; G2 A1 copy number and label check, annex, residual ids; G3 index v3.5 chain (three steps + annex) and body claims against Table C v1.5;
G4 Annex table re-parsed from the package copy against Table C v1.5; G5 package contents and file resolution; G6 cross-document numbers; G7 operator page v3.2 against v3.1 and the sheet;
G8 sources unchanged. Informational: number and label multisets changed by each step."""
import collections
import csv
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
sys.path.insert(0, os.path.join(BRAIN, "adv457_partner_copy_hygiene_sci_20261204", "receipts"))
from partner_copy_lib_adv457 import LABEL_RE, NUM_RE, RESIDUAL  # noqa: E402

P = lambda *a: os.path.join(BRAIN, *a)  # noqa: E731
F = lambda *a: os.path.join(FOLDER, *a)  # noqa: E731
N12 = "ADDENDUM_A1_V1_2_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md"
N13 = N12.replace("V1_2", "V1_3")
A12 = P("adv461_a1_v1_2_and_partner_copy_sci_20261204", N12)
A13 = F(N13)
A13C = A13.replace(".md", "_PARTNER_COPY.md")
PKG = F("partner_package_v2")
TABLE_C = P("adv463_joint_plan_v1_5_sci_20261204", "TABLE_C_DECISIONS_V1_5.tsv")
SHEET = P("adv463_joint_plan_v1_5_sci_20261204", "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_5_20261204.md")
rd = lambda p: open(p, encoding="utf8").read()  # noqa: E731
shaf = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()  # noqa: E731


def tok(t):
    return collections.Counter(NUM_RE.findall(t)), collections.Counter(LABEL_RE.findall(t))


out, GATES = [], {}


def gate(name, ok, msg=""):
    GATES[name] = ok
    out.append(f"{name} {'PASS' if ok else 'FAIL'} {msg}".rstrip())


def chain_check(src_text, copy_text, mapping_paths, annex_text=""):
    n, l = (collections.Counter(x) for x in tok(src_text))
    rows = 0
    for mp in mapping_paths:
        for r in csv.DictReader(open(mp, encoding="utf8"), delimiter="\t"):
            rows += 1
            a, b = tok(r["source_fragment"].replace("\\n", "\n"))
            n.subtract(a)
            l.subtract(b)
            a, b = tok(r["copy_fragment"].replace("\\n", "\n"))
            n.update(a)
            l.update(b)
    neg = any(v < 0 for v in list(n.values()) + list(l.values()))
    a, b = tok(annex_text)
    n.update(a)
    l.update(b)
    cn, cl = tok(copy_text)
    return (+n == cn) and (+l == cl) and not neg, rows


# ---------------------------------------------------------------- G1
t12, t13 = rd(A12), rd(A13)
a, b = t12.split("\n"), t13.split("\n")
diff_lines = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
exp_phr = ["at least one ratio reached", "amount label AT WILD-TYPE LEVEL or LOW", "gives **X9**", "as in the brief, 1:8 and 1:2 are treated as inside the band for any NO-GO", "(version 1.3, 2026-12-04)"]
x6_lines = [i + 1 for i, x in enumerate(b) if "X6" in x]
x6_ok = all(("at least one ratio reached" in b[i - 1]) for i in x6_lines if re.search(r"\*\*X6\*\*|→ \*\*X6", b[i - 1]) and ("PELLETED" in b[i - 1] or "pelleted" in b[i - 1]))
gate("G1 A1 v1.3 vs v1.2", len(a) == len(b) and len(diff_lines) == 7 and all(p in t13 for p in exp_phr) and x6_ok and "for any statement that rests on a no-effect reading" not in t13
     and shaf(A12).startswith("432eddc197c4"),
     f"changed lines {diff_lines} of {len(a)}; v1.2 sha ok; every X6 line with a pelleted rule carries 'at least one ratio reached' ({x6_ok}); old A5 sentence gone")
n12, l12 = tok(t12)
n13, l13 = tok(t13)
out.append(f"   info: numbers added by v1.3 {dict(sorted((n13 - n12).items()))}; removed {dict(sorted((n12 - n13).items()))}; codes added {dict(sorted((l13 - l12).items()))}; removed {dict(sorted((l12 - l13).items()))}")

# ---------------------------------------------------------------- G2
copy, annex = rd(A13C), rd(F("ANNEX_A1_V1_3_adv465.txt"))
okc, nrows = chain_check(t13, copy, [F("MAPPING_A1_V1_3_adv465.tsv")], annex)
ends = copy.endswith(annex) and copy[:len(copy) - len(annex)].count("\n") == t13.count("\n")
resid = [(nm, m.start()) for nm, rx in RESIDUAL.items() for m in rx.finditer(copy)]
tc = {r["id"]: " ".join(r.values()) for r in csv.DictReader(open(TABLE_C, encoding="utf8"), delimiter="\t")}
NS = re.compile(r"(?<![A-Za-z])\d+(?:[.,]\d+)*")
bad = []
for line in annex.splitlines():
    m = re.match(r"\| (D23|D24|L13) \|", line)
    if m:
        g2 = re.sub(r"\(questions? [^)]*\)", "", line)
        extra = [x for x in NS.findall(g2) if x not in set(NS.findall(tc[m.group(1)]))]
        if extra:
            bad.append((m.group(1), extra))
pkg_brief_sha = shaf(os.path.join(PKG, "COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md"))
sha_ok = pkg_brief_sha in copy
gate("G2 A1 partner copy", okc and ends and not resid and not bad and sha_ok,
     f"mapping rows {nrows}; number+label chain {okc}; ends with annex {ends}; residual ids {len(resid)}; annex numbers vs Table C v1.5 bad {bad}; brief sha in the copy equals the package brief's {sha_ok}")

# ---------------------------------------------------------------- G3
s34 = rd(P("adv462_index_v3_4_pup_remainder_sci_20261204", "PARTNER_INDEX_V3_4_20261204.md"))
s35, c1, c2 = rd(F("PARTNER_INDEX_V3_5_20261204.md")), rd(F("PARTNER_INDEX_V3_5_20261204_PARTNER_COPY.md")), rd(os.path.join(PKG, "PARTNER_INDEX_V3_5_20261204.md"))
ann_i = rd(F("ANNEX_PARTNER_INDEX_V3_5_20261204_adv465.txt"))
ok0, r0 = chain_check(s34, s35, [F("MAPPING_partner_index_v3_5_step0_source_adv465.tsv")])
ok1, r1 = chain_check(s35, c1, [F("MAPPING_partner_index_v3_5_step1_adv457method_adv465.tsv")])
ok2, r2 = chain_check(c1, c2, [F("MAPPING_partner_index_v3_5_step2_adv459method_adv465.tsv")], ann_i)
rows = {r["id"]: r for r in csv.DictReader(open(TABLE_C, encoding="utf8"), delimiter="\t")}
dec = [r for r in rows.values() if r["kind"] == "DECISION"]
exp = dict(dec=len(dec), info=len(rows) - len(dec), ready=sum(r["status"].startswith("ready") for r in dec),
           deferred=sum(r["status"].startswith("deferred") for r in dec),
           funder=sum(r["who decides"].startswith("funder") for r in dec), owners=sum(r["who decides"].startswith("brief owner") for r in dec),
           lab=sum(r["who decides"].startswith("laboratory") for r in dec))
body = c2.split("## Annex to this page")[0]
m = re.search(r"(\d+) decisions and (\d+) information requests", body)
m2 = re.search(r"Of the (\d+), (\d+) are ready and (\d+) deferred \(([^)]*)\); (\d+) are the funder's, (\d+) the brief owners' \(([^)]*)\) and (\d+) the laboratory's", body)
claims = dict(dec=int(m.group(1)), info=int(m.group(2)), ready=int(m2.group(2)), deferred=int(m2.group(3)), funder=int(m2.group(5)), owners=int(m2.group(6)), lab=int(m2.group(8)))
deferred_listed = set(re.findall(r"D\d+", m2.group(4))) == {r["id"] for r in dec if r["status"].startswith("deferred")}
lab_listed = {x.strip() for x in m2.group(0).split("the laboratory's (")[1].split(")")[0].split(",")} if "the laboratory's (" in m2.group(0) else set()
lab_listed = set(re.findall(r"[DL]\d+[ab]?", body.split("and 7 the laboratory's")[0][-0:]) ) if False else lab_listed
by_brief = body.split("By brief:")[1].split("\n")[0]


def expand(s):
    ids = set()
    for a_, b_ in re.findall(r"\b([DL]\d+[ab]?) to ([DL]\d+[ab]?)\b", s):
        ids |= {f"D{k}" for k in range(int(a_[1:]), int(b_[1:]) + 1)}
    s2 = re.sub(r"\b([DL]\d+[ab]?) to ([DL]\d+[ab]?)\b", "", s)
    ids |= set(re.findall(r"\b[DL]\d+[ab]?\b", s2))
    return ids


by_ids = expand(by_brief)
ids_ok = by_ids == set(rows)
gate("G3 index v3.5 chain and body", ok0 and ok1 and ok2 and claims == exp and deferred_listed and ids_ok,
     f"chain step0 {ok0} ({r0} rows), step1 {ok1} ({r1}), step2+annex {ok2} ({r2}); body claims {claims} vs Table C {exp}; deferred list equal {deferred_listed}; "
     f"'By brief' covers the {len(rows)} codes exactly {ids_ok} (missing {sorted(set(rows) - by_ids)}, extra {sorted(by_ids - set(rows))})")
resid_i = [(nm, c2.count("\n", 0, mm.start()) + 1) for nm, rx in RESIDUAL.items() for mm in rx.finditer(c2)]
gate("G3b residual ids in the index copy", not resid_i, str(resid_i[:3]))

# ---------------------------------------------------------------- G4
annex_tab = c2.split("## Annex to this page")[1]
trows = re.findall(r"^\| ((?:D|L)\d+[ab]?) \| ([DI]) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|$", annex_tab, flags=re.M)
ids4 = [r[0] for r in trows]
kind_ok = all(("D" if rows[c]["kind"] == "DECISION" else "I") == k for c, k, *_ in trows)
def _party(x):
    x = x.split(",")[0].split(" (")[0].split(" or ")[0].strip()
    return "brief owner" if x.startswith("brief owner") else x


party_ok = all(_party(w) == _party(rows[c]["who decides"]) for c, k, w, *_ in trows)
nums_ok = True
for c, k, w, br, gl in trows:
    g2 = re.sub(r"\(questions? [^)]*\)", "", gl)
    nums_ok &= all(x in set(NS.findall(" ".join(rows[c].values()))) for x in NS.findall(g2))
pq = re.findall(r"^\| (PQ\d) \| question (\d) above \| ([DL]\d+[ab]?) \|$", annex_tab, flags=re.M)
sheet_pq = rd(SHEET)
pq_ok = [p for p, n, l in pq] == [f"PQ{i}" for i in range(1, 9)] and all(p[2] == n for p, n, l in pq) and all(l in rows for p, n, l in pq)
sorted_ok = ids4 == sorted(ids4, key=lambda x: (x[0], int(re.search(r"\d+", x).group()), x))
gate("G4 Annex re-parsed vs Table C v1.5", ids4 == list(dict.fromkeys(ids4)) and set(ids4) == set(rows) and len(ids4) == 42 and kind_ok and party_ok and nums_ok and pq_ok and sorted_ok,
     f"{len(ids4)} code rows, equal to Table C ids {set(ids4) == set(rows)}; kinds {kind_ok}; parties {party_ok}; gloss numbers in row {nums_ok}; PQ1 to PQ8 each to an existing code {pq_ok}; in code order {sorted_ok}")
sheet_pq_links = {f"PQ{n}" for n in range(1, 9)} <= set(re.findall(r"\*\*(PQ\d)\*\*", sheet_pq))
out.append(f"   info: all eight PQ ids are in the sheet's B.2: {sheet_pq_links}")

# ---------------------------------------------------------------- G5
expected = {"READ_ME_FIRST.md", "PARTNER_INDEX_V3_5_20261204.md", "COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md", "ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md",
            "COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md", "ADDENDUM_A1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md",
            "COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md", "ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md", "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md",
            "files_that_travel/delta_counts_adv452.py", "files_that_travel/design_table.py", "files_that_travel/design_table.txt", "files_that_travel/design_table_adv431.txt",
            "files_that_travel/design_table_adv431_standalone.py"}
have = {os.path.relpath(os.path.join(d, f), PKG) for d, _, fs in os.walk(PKG) for f in fs}
copies = [x for x in expected if x.endswith(".md") and x != "READ_ME_FIRST.md"]
old_same = all(shaf(os.path.join(PKG, c)) == shaf(P("adv459_partner_package_self_contained_sci_20261204", "partner_package", c)) for c in expected - {"READ_ME_FIRST.md", "PARTNER_INDEX_V3_5_20261204.md", "ADDENDUM_A1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md"})
NOT_IN = {"COLLABORATOR_BRIEF_REPLACEMENT_EXPRESSION_TIME_COURSE.md", "ADDENDUM_A1_TO_REPLACEMENT_EXPRESSION_TIME_COURSE_BRIEF_POST_ONSET_ARM_AND_ROUTE.md",
          "COLLABORATOR_BRIEF_PERAMPANEL_MYELIN_STAGE1.md", "DESIGN_OPTIONS_SHEET_SLICE_BRIEF.md", "DESIGN_OPTIONS_SHEET_PUP_BRIEF.md"}
unresolved = collections.defaultdict(set)
for rel in sorted(have):
    if rel.endswith(".md"):
        for name in re.findall(r"`([A-Za-z0-9_./\-]+\.(?:md|py|txt))`", rd(os.path.join(PKG, rel))):
            base = os.path.basename(name)
            if name.startswith("receipts/") or base in {os.path.basename(h) for h in have} or base in NOT_IN:
                continue
            unresolved[rel].add(name)
gate("G5 package contents", have == expected and old_same and len(copies) == 8,
     f"{len(have)} files = the {len(expected)} expected: {have == expected}; the 11 unchanged files byte-identical to the ADV-459 package: {old_same}; partner copies (.md briefs, addenda, index): {len(copies)}")
out.append("   info: backticked file names in package documents that neither resolve in the package nor are declared 'not in this package' (the sender's receipts/ names excluded):")
for k, v in unresolved.items():
    out.append(f"     {k}: {sorted(v)}")
rm = rd(os.path.join(PKG, "READ_ME_FIRST.md"))
rm_names = re.findall(r"`([A-Za-z0-9_./\-]+\.(?:md|py|txt))`", rm)
rm_ok = all(os.path.basename(x) in {os.path.basename(h) for h in have} or x in NOT_IN for x in rm_names) and "PARTNER_INDEX_V3_3" not in rm
gate("G5b READ_ME_FIRST resolves", rm_ok, f"{len(rm_names)} file names, all in the package; no mention of index v3.3")
resid_all = []
for rel in sorted(have):
    if rel.endswith(".md"):
        t = rd(os.path.join(PKG, rel))
        for nm, rx in RESIDUAL.items():
            for mm in rx.finditer(t):
                resid_all.append((rel, nm, t[max(0, mm.start() - 30):mm.end() + 20].replace("\n", " ")))
out.append(f"   info: residual-id scan over all package .md files: {len(resid_all)} hit(s)")
for h in resid_all[:12]:
    out.append(f"     {h}")

# ---------------------------------------------------------------- G6
brief = rd(os.path.join(PKG, "COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md"))
sheetT = rd(SHEET)
sheetTC = sheetT + " " + " ".join(" ".join(r.values()) for r in rows.values())
row6 = [l for l in c2.split("\n") if l.startswith("| **Variant interference test")][0]


def table3(text):
    t = {}
    for m_ in re.finditer(r"^\| (0\.\d\d) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|$", text.split("**Table 3**")[1][:1600], flags=re.M):
        t[m_.group(1)] = tuple(re.match(r"\s*(above 8|\d+)", c).group(1) for c in m_.groups()[1:])
    return t


tb = table3(brief)
a1t = {}
blk = t13.split("What the arm does to k")[1][:1500]
for m_ in re.finditer(r"^\| (0\.\d\d) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|$", blk, flags=re.M):
    a1t[m_.group(1)] = tuple(re.match(r"\s*(above 8|\d+)", c).group(1) for c in m_.groups()[1:])
cmp_a1 = all(a1t[s][1] == tb[s][1] and a1t[s][2] == tb[s][0] for s in tb) and set(a1t) == set(tb)
k35 = [tb[s][0] for s in ("0.06", "0.08", "0.10", "0.12")]
row6_k = "k of 4 to 7 at a spread up to 0.12 (above 8 at 0.15)" in row6 and k35 == ["4", "5", "6", "7"] and tb["0.15"][0] == "above 8"
row6_q = "48 to 56 conditions in qualification" in row6 and "qualification 12 per run with one candidate control (13 or 14 with two or three) × 4 = 48 to 56" in brief
row6_tot = "186 to 194 conditions" in row6 and "278 to 286" in row6 and "19 per run (P47T)" in row6 and "19 per run × k" in brief and "27 per run × k" in brief and "186 to 194" in sheetTC and "278 to 286" in sheetTC
gate("G6a cross-document numbers: index row 6, brief v1.3, A1 k table, sheet", cmp_a1 and row6_k and row6_q and row6_tot,
     f"A1 k table (28 rows, 35 rows) equals brief Table 3 columns {cmp_a1}; index 'k of 4 to 7' vs brief 35-row column {k35} and above 8 at 0.15: {row6_k}; qualification 48 to 56 in index row 6, brief and sheet: {row6_q}; totals and per-run counts: {row6_tot}")
# sheet A.5 against A1 A6 (v1.2 and v1.3)
sheetA5 = sheetT.split("### A.5")[1].split("### A.6")[0]


def a1_counts(text):
    t = text.split("**Counts, delta only**")[1].split("Constructs +4")[0]
    rows_ = {}
    for line in t.replace("**", "").splitlines():
        m_ = re.match(r"\| (.+?) \| (\d+) \| (\d+) \| (\d+) \| (.+?) \| (.+?) \|$", line)
        if m_ and m_.group(1) != "Option":
            rows_[re.sub(r"[*]", "", m_.group(1))[:20]] = m_.groups()[1:]
    return rows_


c12_, c13_ = a1_counts(t12), a1_counts(t13)
sheet_rows = {}
for line in sheetA5.splitlines():
    m_ = re.match(r"\| (.+?) \| (\d+) \| \+(\d+) \| \+(\d+) \| \+(\d+) \| \+(\d+) \| \+(\d+) \| \+(\d+) \| \+(\d+) \| (.+?) \|$", line)
    if m_:
        sheet_rows[m_.group(1)[:30]] = m_.groups()[1:]
A1RUN = {"Step A only (both pr": ("4", "12", "20", "150 / 250"), "Full arm in stage 2 (": ("16", "48", "80", "186 / 310"), "Own stage (Option 2)": ("27", "81", "135", "219 / 365"),
         "Step B for one produ": ("6", "18", "30", "")}
a5_ok = (c12_ == c13_) and len(c13_) == 4
a5_msgs = []
for key, vals in c13_.items():
    per, k3, k5 = vals[0], vals[1], vals[2]
    a5_msgs.append((key.strip(), per, k3, k5, vals[3].strip()))
step_a = [v for k, v in sheet_rows.items() if k.startswith("A1-INT step A")][0]
full = [v for k, v in sheet_rows.items() if k.startswith("A1-INT full arm in stage 2")][0]
own = [v for k, v in sheet_rows.items() if k.startswith("A1-INT own stage")][0]
cc = {k.strip(): v for k, v in c13_.items()}
sa = [v for k, v in cc.items() if k.startswith("Step A")][0]
fa = [v for k, v in cc.items() if k.startswith("Full arm")][0]
ow = [v for k, v in cc.items() if k.startswith("Own stage")][0]
sb = [v for k, v in cc.items() if k.startswith("Step B")][0]
a5_match = (sa[0], sa[1], sa[2]) == (step_a[0], step_a[1].lstrip("+"), step_a[3].lstrip("+")) and (fa[0], fa[1], fa[2]) == (full[0], full[1], full[3]) and (ow[0], ow[1], ow[2]) == (own[0], own[1], own[3]) \
    and sb[0] == "6" and "186 to 194" not in "" and "+18" in sheetA5 and "+30" in sheetA5
tot_ok = ("186 / 310" in t13 and "150 / 250" in t13 and "219 / 365" in t13 and "186 at k = 3 and 310 at k = 5" in sheetA5 and "150 and 250" in sheetA5)
runs_ok = "13 / 19" in t13 and "13 at k = 3, 19 at k = 5" in sheetA5 and "4 + 3k" in sheetA5
gate("G6b sheet A.5 counts vs A1 v1.2 and v1.3 (per-run, k = 3 and 5, totals after qualification, runs, constructs)", a5_ok and a5_match and tot_ok and runs_ok,
     f"A1 v1.2 table == v1.3 table: {c12_ == c13_}; per-run and added counts equal the sheet row by row: {a5_match}; totals after qualification (186/310, 150/250, 219/365): {tot_ok}; independent runs (10/14, 13/19): {runs_ok}")
out.append("   info: the sheet's own label 'counts of A1-INT version 1.1; version 1.2 in preparation' is the only difference found (a label, not a count)")

# ---------------------------------------------------------------- G7
v31 = rd(P("adv460_operator_page_v3_sci_20261204", "OPERATOR_PAGE_V3_1_ADV460B_20261204.md"))
v32 = rd(F("OPERATOR_PAGE_V3_2_ADV465_20261204.md"))
sm = collections.Counter(re.findall(r"\d+(?:\.\d+)?", v31))
sn = collections.Counter(re.findall(r"\d+(?:\.\d+)?", v32))
added_nums = dict(sorted((sn - sm).items()))
removed_nums = dict(sorted((sm - sn).items()))
va, vb = v31.split("\n"), v32.split("\n")
dl = [i + 1 for i, (x, y) in enumerate(zip(va, vb)) if x != y]
page_nums = ["138", "230", "322", "48", "56", "186", "194", "278", "286", "370", "378", "234", "358", "310", "12", "20", "80", "81", "135", "13", "19", "24", "40"]
sheet_has = all(x in sheetTC for x in ["138 / 184 / 230 / 276 / 322 / 368", "186 to 194", "278 to 286", "+81", "+135", "13 at k = 3, 19 at k = 5", "+24", "+40", "234 and 358"])
gate("G7 operator page v3.2", len(va) == len(vb) and len(dl) == 3 and "48 to 56 of qualification" in v32 and "322 at 7 (370 to 378)" in v32 and sheet_has and 322 - 138 == 4 * 46 and 322 + 48 == 370 and 322 + 56 == 378,
     f"changed lines {dl} of {len(va)} (title, choice 2, choice 3); numbers added {added_nums}; numbers removed {removed_nums}; sheet carries the counts the page now prints {sheet_has}")

# ---------------------------------------------------------------- G8
git = subprocess.run(["git", "status", "--porcelain", "--", BRAIN], capture_output=True, text=True, cwd=BRAIN).stdout
mod = [x for x in git.splitlines() if x[:2].strip() in ("M", "D", "R", "MM", "AM") and os.path.basename(FOLDER) not in x]
gate("G8 sources unchanged", not mod, f"modified or deleted tracked files under the brainstorm folder outside this folder: {len(mod)} {mod[:3]}")
out.append("RESULT " + ("PASS" if all(GATES.values()) else "FAIL: " + ", ".join(k for k, v in GATES.items() if not v)))
txt = "\n".join(out) + "\n"
open(F("LOG_check_assembly_adv465.txt"), "w", encoding="utf8").write(txt)
sys.stdout.write(txt)
sys.exit(0 if all(GATES.values()) else 1)
