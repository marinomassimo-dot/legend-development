#!/usr/bin/env python3
"""ADV-452: build brief v1.2 from the frozen v1.1 by asserted replacements.
usage: build_v1_2.py <v1.1 path> <v1.2 output path>
Every replacement states how many times its old text must occur; a mismatch stops the build."""
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
orig = t
log = []

def rep(old, new, n=1, tag=""):
    global t
    c = t.count(old)
    assert c == n, f"[{tag}] expected {n} occurrence(s), found {c}: {old[:80]!r}"
    t = t.replace(old, new)
    log.append(tag)

def line_rep(prefix, new, tag=""):
    """replace the single line that starts with prefix by new (whole line)."""
    global t
    lines = t.split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(idx) == 1, f"[{tag}] prefix {prefix!r} matched {len(idx)} lines"
    lines[idx[0]] = new
    t = "\n".join(lines)
    log.append(tag)

def insert_after_line(prefix, newtext, tag=""):
    global t
    lines = t.split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(idx) == 1, f"[{tag}] prefix {prefix!r} matched {len(idx)} lines"
    lines.insert(idx[0] + 1, newtext)
    t = "\n".join(lines)
    log.append(tag)

# ---------------------------------------------------------------- title, header (D3, D10)
rep("lower the amount, solubility or function of an added wild-type WWOX copy",
    "lower the amount, the solubility or the partner engagement of an added wild-type WWOX copy", tag="D3 title")
rep("**Version 1.1** (version 1 repaired after a cold read by a reader who had only version 1; the changes are in Section 15). Two files travel with this brief: `design_table_adv431_standalone.py` and its output `design_table_adv431.txt` (every number of Section 8 is also stated in the text, so the brief can be read without them), and the one-page **order sheet** (Section 11).",
    "**Version 1.2** (version 1.1 repaired after a second cold read, ADV-449; the changes are in Section 15; version 1.1 is kept unedited beside it). Files that travel with this brief: `design_table_adv431_standalone.py` and its output `design_table_adv431.txt` (the version 1.1 receipt: its k grid skips 7 and its Table 2b counts 20 rows, so where it differs from Section 8 below, Section 8 governs), and `delta_counts_adv452.py` with its output (the version 1.2 counts: grid k = 3 to 8 including 7, 35 rows); every number of Section 8 is also stated in the text, so the brief can be read without them. The **order sheet** (Section 11) is the five-item list printed there, not a separate file.",
    tag="D10 header")

# ---------------------------------------------------------------- Section 1
rep("and does each wild-type molecule still do its job, compared with",
    "and does each wild-type molecule still engage its WW1 partner (partner engagement per total tag A), compared with",
    tag="D3 s1")

# ---------------------------------------------------------------- Section 2
rep("a well belongs to a nominal ratio when its measured ratio is within a factor of 1.5 of it (a convention, UNCONFIRMED); a well outside that is reported, re-run, and never placed in a bin.",
    "a well belongs to a nominal ratio when its measured ratio is within a factor of 1.4 of it (a convention, UNCONFIRMED; the four bins, 0.089 to 0.175, 0.357 to 0.700, 0.714 to 1.400 and 2.143 to 4.200, do not overlap, whereas a factor of 1.5 would make the 1:2 and 1:1 bins overlap); a well outside that is reported, re-run, and never placed in a bin.",
    tag="D4")
rep("- **Per-molecule function**: the signal of a wild-type-dependent functional readout (Section 5.2) divided by the amount of wild-type species in the same well. **Un-normalised function**: the same signal not divided.",
    "- **Per-molecule partner engagement** (Tier 2): the signal of a wild-type-dependent partner-engagement readout (Section 5.2) divided by the total amount of tag A (the added wild-type species, whole-well lysate) in the same well. **Un-normalised engagement**: the same signal not divided. This brief uses no wider word for what Tier 2 reads: it is not a measure of the SDR domain's enzyme-like activity or of any function in a cell.",
    tag="D3 term")
rep("from the geometric mean over runs of the within-run ratio of the variant arm to R and the one-sided 95 percent t bound with k − 1 degrees of freedom):",
    "from the geometric mean over runs of the within-run ratio of the variant arm to R and the one-sided 95 percent t bound with k − 1 degrees of freedom; for Q2, a difference of shares on the linear scale, from the arithmetic mean over runs of the within-run difference and its one-sided 95 percent t bound):",
    tag="D8 labels")
rep("- **Product states**:",
    "- **Reading warning (labels).** These are words of this brief only. **EQUIVALENT** is one-sided (non-inferiority): a wild-type signal above R is also EQUIVALENT. **ADVERSE** and **SIGNAL** are not safety terms (no adverse event, no safety signal): ADVERSE labels a shortfall beyond the margin (a rise, for Q2), SIGNAL a single unrepeated one.\n- **Product states**:",
    tag="D9 warning")
rep("the group that wrote this brief and funds the work;",
    "the group that wrote this brief (this document states no funding, contractual or timetable term);", tag="C28")
rep("[N] this brief's inference with no source", "[INF] this brief's inference with no source", tag="D9 tag")

# ---------------------------------------------------------------- Section 3 (explanation names, D9)
rep("| **I, interference, variant-specific** [N; precedented only in other proteins] |",
    "| **INTERFERENCE** (variant-specific) [INF; precedented only in other proteins] |", tag="D9 expl I")
rep("| **N, inert** [N] |", "| **INERT** [INF] |", tag="D9 expl N")
rep("| **C, non-specific competition or load** [N] |",
    "| **COMPETITION** (non-specific competition or load) [INF] |", tag="D9 expl C")
rep("(that is I)", "(that is INTERFERENCE)", tag="D9 expl")
rep("amount, solubility and per-molecule function equal to R within M",
    "amount, solubility and per-molecule partner engagement equal to R within M", tag="D3")
rep("function may fall without an amount change", "partner engagement may fall without an amount change", tag="D3")
rep("separate I from N;", "separate INTERFERENCE from INERT;", tag="D9")
rep("separate C from I;", "separate COMPETITION from INTERFERENCE;", tag="D9")
rep("per-molecule function (Tier 2) separates", "per-molecule partner engagement (Tier 2) separates", tag="D3")
rep("each molecule works less", "each molecule engages its partner less", tag="D3")

# ---------------------------------------------------------------- Section 4
rep("(explanation C)", "(explanation COMPETITION)", tag="D9")
rep("whether it depresses co-expressed wild type is unknown [N]", "whether it depresses co-expressed wild type is unknown [INF]", tag="D9 tag")
rep("P (WT + one candidate interference control;", "IC (WT + one candidate interference control;", tag="D9 P")
rep("D1, D2, P (every candidate, one after another), PC |",
    "D1, D2, IC (one per candidate, one after another: one to three), PC |", tag="D9 P")
rep("12 per run, 48 in all, plus once before it a titration",
    "12 per run with one candidate (13 or 14 with two or three), 48 in all with one candidate (52 or 56), plus once before it a titration", tag="D7")

# ---------------------------------------------------------------- Section 5.2 (D2, D3)
rep("### 5.2 Tier 2: per-molecule function of the wild-type species (the held weak point)",
    "### 5.2 Tier 2: partner engagement of the wild-type species, per total tag A (the held weak point)", tag="D3 5.2")
rep("This brief therefore does not name a readout; it states what any readout must satisfy, and the laboratory proposes one **per domain** before the first variant well:",
    "This brief therefore does not name a readout; it states what any readout must satisfy, and the laboratory proposes one **per domain** before the first variant well. **Held position:** the Tier 2 readable today is WW1 partner engagement of the tagged wild-type copy per total tag A; no SDR-dependent or kinase-type readout is qualifiable today, so the SDR item below is an invitation, not an expectation, and a configuration without it is legitimate (V1(b), Section 9):",
    tag="D2/D3 5.2")
rep("every statement and every GO carries the words \"tested for the WW1 readout only\"; no statement about SDR function is made.\n",
    "every statement and every GO carries the words \"tested for the WW1 readout only\"; no statement about SDR function is made, and the result is worded \"WW1 partner engagement per total tag A\", never \"function\".\n- **If no readout can be qualified for either domain**, the configuration is **Tier 1 only**: Q1a, Q1b, Q2 and Q4 on those statements are run, V3b is read on Tier 1, and the brief can return O2, O5, O6, O7 or O9, never a GO (Section 9).\n",
    tag="D2 tier1only")

# ---------------------------------------------------------------- Section 6 (D2, D3, D5, D6, D8, operator sentence)
rep("on the natural-log scale per run, the run being the unit,",
    "per run (the run being the unit), on the natural-log scale for Q1a, Q1b, Q3 and Q4 and on the linear scale for Q2 (a difference of shares),", tag="D8")
rep("| Q3 | **per-molecule function**, each readout domain, is not lower than in R |",
    "| Q3 | **per-molecule partner engagement** (WW1 today; an SDR-dependent readout only if qualified), each readout domain run, is not lower than in R |", tag="D3 Q3")
rep("| separates C from I |", "| separates COMPETITION from INTERFERENCE |", tag="D9")
rep("on the per-run log ratio with k − 1 degrees of freedom;",
    "on the per-run log ratio (Q2: the per-run difference of shares) with k − 1 degrees of freedom;", tag="D8")
rep("(4 ratios × Q1a, Q1b, Q2 and Q3 per domain)",
    "(4 ratios × Q1a, Q1b, Q2 and Q3 per domain run, plus Q4 on the same statements for D1, D2 and U: 35 rows with two Q3 domains, 28 with one, 21 with Tier 1 only)", tag="D6 rows")
rep("and the funder acknowledges it in writing;",
    "and the change is made only as a dated written line, made before that well, naming who proposed it and why;", tag="C122")
rep("whole-allele product (Table 2b) at the planning SD is at least 0.80**;",
    "whole-allele product (Table 3, over the rows the allele's configuration has) at the planning SD is at least 0.80** (for a stage with two alleles, the larger k of the two);", tag="D10/D6")
line_rep("- **V1 Qualification.**",
    "- **V1 Qualification.** (a) *Tier 1*: TC1 and TC2 are EQUIVALENT to R on Q1a and Q1b; N is below R by at least threefold on Tier 1; the H1 plateau rule holds; the planning SD and chosen k are written; the variant tag swap (V0 against V0-swap) shows no shortfall larger than M and no pellet-share difference above 0.10 for every allele it is run for, otherwise that allele's statements are UNRESOLVED. (b) *Tier 2, per readout domain*: TC1 and TC2 are EQUIVALENT to R on Q3 for that domain; the reduction series is monotone on the **un-normalised** signal of that domain in every qualification run; N is below R by at least threefold on it. A domain that fails (b) has **no qualified Tier-2 readout**: it contributes no Q3 row and no GO, and Tier 1 continues; when no domain passes, the configuration is **Tier 1 only** (Section 5.2).",
    tag="D2 V1")
rep("on Q2; **required for any GO**.",
    "on Q2; **required for any GO** (its failure blocks GO only, through the GO gate below; it does not stop the allele).", tag="D1/D2 V3a")
rep("(it can only end in O8)", "(it can only end in O7 or O8)", tag="D1 signal")
rep("- **V4 Variant alone.**",
    "- **GO gate (the one place that governs every GO, O1 and the qualified GO to CR of O4 and O8).** A GO is available for an allele and a readout domain only if **all** hold: (i) V1(b) passed for that domain; (ii) V3a passed; (iii) V3b passed for that domain; (iv) the allele is inside the GO scope of Section 9 (P47T or G372R; Q230P is Tier 1 only and never returns a GO). A failed GO-gate condition blocks GO **only**: it does not void a CONFIRMED ADVERSE finding, O5 or any other outcome (Section 9).\n- **V4 Variant alone.**",
    tag="D1 GO gate")
rep("(residual function)", "(residual signal)", tag="D3")

# ---------------------------------------------------------------- Section 7, 8 (D5, D6, D8)
rep("the function signal,", "the Tier-2 signal,", tag="D3")
rep("the estimate for a statement is the geometric mean over runs of the within-run ratio.",
    "the estimate for a statement is the geometric mean over runs of the within-run ratio (Q2: the arithmetic mean of the within-run differences).", tag="D8")
rep("(`design_table_adv431_standalone.py`; Student t and chi-square quantiles are standard table values, verified inside the script by exact quadrature):",
    "(`design_table_adv431_standalone.py` for Tables 1, 2 and 4, and `delta_counts_adv452.py` for Table 3 and the worked examples, grid k = 3 to 8 including 7; the t and chi-square quantiles are checked by exact quadrature inside the scripts):",
    tag="D5 files")
rep("k = 6: 0.271; k = 8: 0.333.", "k = 6: 0.271; k = 7: 0.304; k = 8: 0.333.", tag="D5 table1")
# Table 2b paragraph -> Table 3
a = t.index("**Table 2b. Whole-allele EQUIVALENT")
b = t.index("**Table 4.**")
table3 = (
    "**Table 3** (called Table 2b in version 1.1). **Whole-allele EQUIVALENT (the quantity a GO needs):** the product, at true ratio 1.00, of the one-row reach over **all the rows an allele has**: Q1a, Q1b, Q2 and Q3 at four ratios (Q3 per readout domain run) **plus Q4** (D1, D2 and U on the same statements). Row basis: **35 rows** with two Q3 domains (20 + 15), **28** with one Q3 domain (16 + 12), **21** with Tier 1 only (12 + 9); version 1.1 counted 20 rows and left the Q4 rows, which O1 needs, out. Independence is assumed (rows from the same wells are positively correlated, so the true reach is higher than the product; the pellet row is approximated). **Smallest k with a product of at least 0.80**, grid k = 3, 4, 5, 6, 7, 8 (the product at the next smaller k in brackets, 35 rows):\n\n"
    "| Planning SD | 35 rows | 28 rows | 21 rows |\n|---|---|---|---|\n"
    "| 0.06 | 4 (k = 3: 0.54) | 4 | 4 |\n"
    "| 0.08 | 5 (k = 4: 0.75) | 5 | 4 |\n"
    "| 0.10 | 6 (k = 5: 0.72) | 6 | 5 |\n"
    "| 0.12 | 7 (k = 6: 0.62; k = 7: 0.87) | 7 | 7 |\n"
    "| 0.15 | above 8 (k = 8: 0.55) | above 8 | above 8 |\n\n"
    "**Reading:** **three runs is the floor for a stage that can only find ADVERSE, not a size at which a GO is likely**; with a planning SD of 0.10, six runs per stage are needed for a whole-allele EQUIVALENT over 35 rows to be likely (five for Tier 1 only), which is why k is set from the qualification's measured spread and not fixed here. At 3 runs a likely outcome is O8, or O7 where the GO gate is not met.\n\n"
)
t = t[:a] + table3 + t[b:]
log.append("D5/D6 table3")
rep("Example: measured SD 0.07 from four runs → planning SD 0.12 → k = 8; measured 0.05 → planning 0.086 → k = 4 or 5.",
    "Example: measured SD 0.07 from four runs → planning SD 0.121 → k = 7 (35 rows: k = 6 gives 0.60, k = 7 gives 0.85); measured 0.05 → planning 0.086 → k = 5 (35 rows: k = 4 gives 0.55, k = 5 gives 0.95).",
    tag="D5 example")
rep("Conditions: qualification 12 per run × 4 = 48, plus a 5-condition titration at three harvest times; P47T stage 19 per run × k; second stage 27 per run × k; at k = 5: 95 + 135 = 230 conditions after qualification.",
    "Conditions: qualification 12 per run with one candidate control (13 or 14 with two or three) × 4 = 48 to 56, plus a 5-condition titration at three harvest times; P47T stage 19 per run × k; second stage 27 per run × k; at k = 5: 95 + 135 = 230 conditions after qualification (k = 7: 133 + 189 = 322).",
    tag="D7 counts")

# ---------------------------------------------------------------- Section 9 (D1, D2, D3, R* -> CR)
insert_after_line("Research decisions only (what the programme writes or drafts next)",
    "\n**Scope of a GO (ADV-436).** The only GO this design can return is a GO on **WW1 partner engagement of the added wild-type copy per total tag A**, together with Tier 1; it never says \"function intact\" and says nothing about SDR function or any kinase-type activity. **P47T:** the GO covers WW1 partner engagement and Tier 1. **G372R:** the GO covers only the WW1-access question (whether this SDR variant lowers the WW1 engagement of the added copy). **Q230P:** Tier 1 only; no GO under any outcome of this design. A **Tier-1-only configuration** (no qualified Tier-2 readout for any domain) is legitimate and can return O2, O5, O6, O7 or O9; never a GO. A failure of V3a or V3b, or of V1(b), blocks GO only.",
    tag="D2/D3 scope")
line_rep("1. **Validity.**",
    "1. **Validity.** V1(a), V5 or V6 failed → **O6**, stop. V2 failed (variant not detected by tag) → **O9**, stop. V1(b) failed for a domain → that domain has no Q3 row and no GO; the allele continues on Tier 1 and on any other domain. V3a or V3b failed → no GO (the GO gate); the allele continues. V4 failed → read Q3 also by the additive expectation and continue.",
    tag="D2 step1")
rep("→ **O4**; otherwise if Q1a, Q1b or Q2 is ADVERSE",
    "→ **O4** (**O7** if the GO gate is not met, the ADVERSE findings being reported); otherwise if Q1a, Q1b or Q2 is ADVERSE", tag="D1 step3")
line_rep("4. **No ADVERSE.**",
    "4. **No ADVERSE.** If the GO gate is not met for the allele and domain → **O7**, whatever the labels (estimates, intervals and CR are reported as description and carry no GO). If it is met: all statements EQUIVALENT at all four ratios and Q4 EQUIVALENT → **O1**; otherwise (at least one NOT SHOWN) → **O8**, reporting \"EQUIVALENT up to ratio CR\" (**CR, the ceiling ratio**: the highest ratio below the first non-EQUIVALENT one, per statement).",
    tag="D1 step4")
line_rep("| **O1** |",
    "| **O1** | INERT for this allele and domain | in this cell line, to a ratio of 3:1, for WW1 partner engagement per total tag A (with Tier 1) and with the GO gate met, an added wild-type copy is unaffected beside this variant's tagged product | that the same holds at native level, in a neuron, for another allele, for any SDR-dependent or kinase-type activity, or for the other domain if only one was read |",
    tag="D3 O1")
rep("| **O2** | I |", "| **O2** | INTERFERENCE |", tag="D9")
line_rep("| **O3** |",
    "| **O3** | INTERFERENCE or COMPETITION, read with Q4 and Q5 | per-molecule loss of partner engagement without loss of protein; the mechanism is named as \"interface or competition\" and the readout is carried as a **monitor** into later preparations of that class | which of association or competition |",
    tag="D3 O3")
line_rep("| **O4** |",
    "| **O4** | an effect of the assay's overexpression | no shortfall up to **CR** (the highest ratio below the first ADVERSE), with the GO gate met (otherwise the result is O7); the ratio at which the effect appears is reported and **not transferred** | any interference at a ratio of use |",
    tag="D1 O4")
rep("| **O5** | C or a load effect |", "| **O5** | COMPETITION or a load effect |", tag="D9")
line_rep("| **O7** |",
    "| **O7** | none | the GO gate is not met for this allele and domain: the assay's ability to see interference is **not demonstrated** (V3a or V3b), or no qualified Tier-2 readout exists (V1(b)), or the allele is outside the GO scope (Q230P); GO unavailable | that there is no interference |",
    tag="D1 O7")
line_rep("| **O8** |",
    "| **O8** | none | the GO gate was met but the margin was not met at the number of runs; estimates, intervals and CR reported | equivalence; the reason for the spread |",
    tag="D1 O8")
line_rep("- **O1:** GO.",
    "- **O1:** GO, for P47T or G372R and WW1 partner engagement per total tag A (G372R: the WW1-access question only). The programme re-codes the replacement line's reach for the **tested allele's class** (naming the allele, the readout and \"tested in vitro in one cell line to a ratio of 3:1, not in vivo\") and may lower the **priority** of a mutant-background arm in the replacement brief set; it does not remove it.",
    tag="D3 O1 decision")
line_rep("- **O4 or O8 with R",
    "- **O4 or O8 with CR reported, GO gate met:** a **qualified GO to CR**: the dated line names CR and the readout; whether CR covers the allele's band (for an abundant allele, a derived band to about 2.5:1) is the programme's judgement and is never automatic. **Without the GO gate the same result is O7**: wording only, no GO.",
    tag="D1 decision")
rep("- **O6, O7, O9:** wording only;", "- **O6, O7, O9:** wording only (O7 includes an O4 or O8 result whose GO gate is not met);", tag="D1 O7 decision")

# ---------------------------------------------------------------- Section 10, 11, 12 (D4, operator sentences, D10)
rep("the factor-1.5 bin rule", "the factor-1.4 bin rule", tag="D4 s10")
rep("the functional readouts of 5.2", "the Tier-2 readouts of 5.2", tag="D3")
line_rep("## 11. What the laboratory returns",
    "## 11. What the laboratory returns, and the order sheet", tag="C190")
line_rep("**Order sheet (one page; items only, no amount of anything).**",
    "**Order sheet (items only, no amount of anything; the five items below are the whole sheet).** (1) The coding sequences by species and identifier for wild type, the three variants and D, **with the reference transcript and protein accession and the isoform for wild type and each variant (none is named in this document)**, and the residue chosen for D; (2) the host named, with what is known and unknown about its supplier and edit; (3) the tag types and the end, if the programme has a preference (otherwise the laboratory's choice after the tag controls); (4) the order of the three alleles (P47T first); (5) a contact for questions. Items the programme leaves open are filled by the laboratory and listed among its departures; this document fixes no start condition and no timetable.",
    tag="C194/D10")

# ---------------------------------------------------------------- Section 15 (change record) and 16 (validation rule)
rep("## 15. Changes after the cold read (2026-12-04; version 1 to 1.1)\n\nA reader who had only version 1",
    "## 15. Changes after the cold reads (2026-12-04)\n\n**15a. Version 1 to 1.1.** A reader who had only version 1", tag="15a")
sec16 = t.index("## 16. Validation rule")
change_b = (
    "**15b. Version 1.1 to 1.2** (ADV-449 cold read of version 1.1, defects D1 to D10; version 1.1 is unedited). **D1** (blocking): a GO to CR through O4 or O8 no longer exists without V3a and V3b; one **GO gate** (Section 6) governs every GO, and Section 9 steps 3 and 4, the O1, O4, O7 and O8 rows, the decisions of Section 9 and the validation rule follow it; without the gate the result is O7. **D2:** V3a, V3b and V1(b) failures block GO only (step 1 no longer sends V3a to O6); a Tier-1-only configuration is described (Sections 5.2, 6, 9). **D3:** the words \"function\" and \"per-molecule function\" are replaced by \"partner engagement per total tag A\" in the title, Sections 1, 2, 5.2, 6, 9 and 16; an allele-scope paragraph in Section 9 (Q230P Tier 1 only; G372R WW1 access only). **D4:** bin factor 1.4. **D5:** k = 7 added to the grid (SD 0.12 now k = 7; the worked examples k = 7 and k = 5); Table 1 gains k = 7. **D6:** the table of whole-allele reach (now Table 3) counts 35, 28 and 21 rows. **D7:** the qualification count is 12 to 14 per run and 48 to 56 with one to three candidate controls. **D8:** Q2 is on the linear scale. **D9:** a warning sentence for EQUIVALENT, ADVERSE and SIGNAL; the explanations are named INTERFERENCE, INERT and COMPETITION; the origin tag [N] is [INF]; R* is CR; the condition P is IC. **D10:** tables renumbered 1, 2, 3, 4; the order sheet is the five-item list and names the reference sequences. **Operator-committing sentences** (\"funds the work\", \"the funder acknowledges it in writing\", \"Without it no work starts\") and every use of \"funder\" are rewritten in a form that fits both a request to run and an invitation to assess. **Not changed:** the headline question, the three alleles, the null host, the tag approach, the unconfirmed status of every function readout, the register of the remaining operative sentences (a separate list waits for the choice), and the in-frame exon-deleted products arm (a separate addendum to version 1.1, not merged here).\n\n"
)
t = t[:sec16] + change_b + t[sec16:]
log.append("15b")
line_rep("| **Minimum useful result** |",
    "| **Minimum useful result** | Null host; qualification passed (V1) with M, planning SD and k written before the first variant well; **at least one allele of each of the three product states**, named; four ratios including 1:8 and 3:1 read by the tags with the dual-tag calibrator; k fixed per stage by Section 6 (floor 3); wild-type amount (soluble and total), pellet share and, for any GO, per-molecule WW1 partner engagement per total tag A (an SDR-dependent readout is welcome, not expected; with none the configuration is Tier 1 only and cannot return a GO) against R of the same run and gel; the equivalence margin written before the run; for any GO the GO gate: V1(b), sensitivity (V3a) and an interference positive control (V3b) passed; controls D, U, V0, V0-swap, MIX, PC and H2 run; every culture's exit status recorded; the labels reported per allele, ratio, statement and domain with the number of rows tested. |",
    tag="D1/D3 min")
line_rep("| **GO action** |",
    "| **GO action** | **O1** for P47T or G372R and WW1 partner engagement per total tag A, GO gate met: the programme re-codes the replacement line's reach for that allele's class in a dated line naming the allele, the readout (for G372R the WW1-access question only) and \"tested in vitro in one cell line to a ratio of 3:1, not in vivo\", and may lower the priority of a mutant-background arm. **O4 or O8 with CR**, GO gate met: a qualified GO to CR, the programme judging whether CR covers the band. Q230P and any Tier-1-only configuration: no GO. |",
    tag="D1 GO action")
line_rep("| **Inconclusive use** |",
    "| **Inconclusive use** | O5, O6, O7 (including an O4 or O8 result whose GO gate is not met), O9, or O8 with no CR of use: wording only; no re-coding and no brief change; the list of what failed, the ratio at which an effect appears and the construct finding (O9) are recorded. |",
    tag="D1 inconclusive")

# ---------------------------------------------------------------- second round, after the diff-only read (C1, C2, C3, G1, G2, glosses)
rep("(iv) the allele is inside the GO scope of Section 9 (P47T or G372R; Q230P is Tier 1 only and never returns a GO).",
    "(iv) the allele and the readout are inside the GO scope of Section 9 (P47T or G372R, and the readout is WW1 partner engagement per total tag A; Q230P is Tier 1 only and never returns a GO; an SDR-dependent readout returns no GO unless the programme changes the scope in a dated line).", tag="C1 gate iv")
rep("- **Product states**:",
    "- **CR (ceiling ratio).** For an allele and a readout domain: the highest nominal ratio such that **every** statement that was run (Q1a, Q1b, Q2, Q3, and Q4 where it was run) is EQUIVALENT at that ratio and at every lower nominal ratio; one ratio per allele and domain. If 1:8 is not EQUIVALENT for some statement there is no CR and no GO. A ratio that is only NOT SHOWN never counts.\n- **Product states**:",
    tag="C2 CR defined")
rep("(**CR, the ceiling ratio**: the highest ratio below the first non-EQUIVALENT one, per statement).",
    "(CR as defined in Section 2: one ratio per allele and domain; with no CR the result is O8 without a GO).", tag="C2 step4")
rep("no shortfall up to **CR** (the highest ratio below the first ADVERSE), with the GO gate met (otherwise the result is O7);",
    "no shortfall up to **CR** (Section 2: every statement EQUIVALENT up to it; a ratio that is only NOT SHOWN does not count; with no CR there is no GO), with the GO gate met (otherwise the result is O7);", tag="C2 O4 row")
rep("- **O4 or O8 with CR reported, GO gate met:** a **qualified GO to CR**:",
    "- **O4 or O8 with a CR (Section 2) and the GO gate met:** a **qualified GO to CR** (for G372R the WW1-access question only):", tag="C2/G1 decision")
rep("**O4 or O8 with CR**, GO gate met: a qualified GO to CR, the programme judging",
    "**O4 or O8 with a CR**, GO gate met: a qualified GO to CR (for G372R the WW1-access question only), the programme judging", tag="G1 GO action")
line_rep("1. **Validity.**",
    "1. **Validity.** V1(a) failed for an allele (its statements are UNRESOLVED) → **O6** for that allele, stop; another allele is not affected. V5 or V6 failed → **O6**, stop, for every allele it governs. V2 failed (variant not detected by tag) → **O9**, stop. V1(b) failed for a domain → that domain has no Q3 row and no GO; the allele continues on Tier 1 and on any other domain. V3a or V3b failed → no GO (the GO gate); the allele continues. V4 failed → read Q3 also by the additive expectation and continue.",
    tag="C3 step1")
rep("V3b is read on Tier 1, and the brief can return",
    "V3a is read on PC (Q2) only, V3b is read on Tier 1, and the brief can return", tag="G2")
rep("**15a. Version 1 to 1.1.** A reader",
    "**15a. Version 1 to 1.1** (kept as written for version 1.1: its terms, such as R\\*, N and \"function\", are the old ones). A reader", tag="15a note")
rep("**Scope of a GO (ADV-436).**", "**Scope of a GO (programme ruling).**", tag="gloss")
rep("without the gate the result is O7. **D2:**",
    "without the gate the result is O7; a GO also needs the readout to be WW1 partner engagement and a CR at which every statement is EQUIVALENT (never a ratio that is only NOT SHOWN). **D2:**", tag="15b D1")

rep("(4) A second variant of the same class as each of the three alleles. None is requested.",
    "(4) A second variant of the same class as each of the three alleles. None is requested. **Pointer:** an addendum on in-frame exon-deleted products (exon 7; exons 6 to 8) is kept as a separate file beside version 1.1, `adv451_in_frame_exon_deleted_arm_sci_20261204/ADDENDUM_A1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md`; it is not part of this brief.", tag="ADV-451 pointer")

# ---------------------------------------------------------------- global residual replacements (asserted at the end)
n_rstar = 0
_out = []
for _l in t.split("\n"):
    if not (_l.startswith("**15a") or _l.startswith("**15b")):
        _l, _n = re.subn(r"R\\\*", "CR", _l)   # only the markdown-escaped form R\* , never the bold marker of **R**
        n_rstar += _n
    _out.append(_l)
t = "\n".join(_out)
assert not [l for l in t.split("\n") if re.search(r"R\\\*|ratio R\*", l) and not (l.startswith("**15a") or l.startswith("**15b"))], "residual R*"
log.append(f"R* -> CR ({n_rstar})")
n_n = 0
assert not [l for l in t.split("\n") if "[N]" in l and not (l.startswith("**15a") or l.startswith("**15b"))], "unreplaced [N] outside the change record"
log.append(f"[N] -> [INF] ({n_n})")

# ---------------------------------------------------------------- post-conditions
for bad in ("funder", "Table 2b", "factor of 1.5", "funds the work", "Without it no work starts"):
    left = [l for l in t.split("\n") if bad in l]
    # the change record (15a history, 15b) and the description of the v1.1 receipt quote the old words on purpose
    left = [l[:100] for l in left if not (l.startswith("**15b") or l.startswith("**15a") or "its Table 2b" in l or "called Table 2b" in l or "whereas a factor of 1.5" in l)]
    assert not left, f"residual {bad!r}: {left}"
open(dst, "w", encoding="utf-8").write(t)
print("replacements:", len(log))
for x in log:
    print(" ", x)
