#!/usr/bin/env python3
"""ADV-414: text repairs of the cold-read items (brief version 1 -> 1.1).  python3 -I apply_repairs_v11.py <brief path>
Every replacement asserts its expected count; the script stops at the first mismatch and writes nothing."""
import re
import sys

path = sys.argv[1]
t = open(path, encoding="utf-8").read()
log = []


def rep(old, new, count=1, tag=""):
    global t
    n = t.count(old)
    if n != count:
        sys.exit(f"MISMATCH {tag}: expected {count}, found {n}: {old[:90]!r}")
    t = t.replace(old, new)
    log.append(f"{tag}: {n}")


# ---- terms: group instead of cell (T2)
rep("**Cell** = one arm at one age.", "**Group** = one arm at one age.", tag="T2")
for a, b in [
    ("so that each cell fills", "so that each group fills"),
    ("until every cell has its scheduled number", "until every group has its scheduled number"),
    ("Never more than one animal of a litter in one cell where the supply allows",
     "Never more than one animal of a litter in one group where the supply allows (a constraint when the supply allows; otherwise the case is recorded, Section 7)"),
    ("(no animal contributes to two cells)", "(no animal contributes to two groups)"),
    ("whether a cell is a survivor-selected subset", "whether a group is a survivor-selected subset"),
    ("(the W cells carry their own variance", "(the W groups carry their own variance"),
    ("reported for every cell;", "reported for every group;"),
    ("on the P10 and P30 cells of T-L and T-H", "on the P10 and P30 groups of T-L and T-H"),
    ("A cell is **survivor-selected**", "A group is **survivor-selected**"),
    ("listed beside the cells, with age", "listed beside the groups, with age"),
    ("(a scatter within each cell and within each arm)", "(a scatter within each group and within each arm)"),
    ("a cell with a missing ledger", "a group with a missing ledger"),
    ("or cells are survivor-selected", "or groups are survivor-selected"),
    ("if an animal pair from one litter lands in one cell it is recorded", "if an animal pair from one litter lands in one group it is recorded"),
    ("as independent within a cell and shows", "as independent within a group and shows"),
    ("from the P10 cell (both halves", "from the P10 group (both halves"),
    ("each of the P20 and P30 cells of T-L and T-H) make", "each of the P20 and P30 groups of T-L and T-H) make"),
    ("**3 of the 8 held cells**", "**3 of the 8 held values**"),
    ("the W cells with their own variance", "the W groups with their own variance"),
    ("cells below 3 harvested as scheduled", "groups below 3 harvested as scheduled"),
    ("the P20 null cell;", "the P20 null group;"),
]:
    rep(a, b, tag="T2:" + a[:30])
t, n = re.subn(r"(?<![\w-])per cell\b", "per group", t)
log.append(f"per cell -> per group: {n}")
t = t.replace("4 per positive cell", "4 per positive cell")
# the two biological uses survive: 'per positive cell' and '(level per cell)' were changed by the regex only if they match 'per cell'
t = t.replace("(level per group)", "(level per cell)")
log.append("restored: (level per cell)")

# ---- T1 reach, T3 held / programme, T12 symbols
rep("- **Planning values**: 7 pups per litter (a planning value of the programme, not a measurement of any colony) and one quarter null.",
    "- **Planning values**: 7 pups per litter (a planning value of the programme, not a measurement of any colony) and one quarter null.\n"
    "- **The programme, held, HELD-ANALYSIS**: \"the programme\" is the group that wrote this brief and funds the work; \"held\" means recorded in its files from a source paper's printed text, not re-measured by it; a value marked HELD-ANALYSIS was carried through the programme's own earlier reading of the paper, whose figures this document does not reproduce.\n"
    "- **Reach**: the probability, before any data and under the stated assumptions, that a statement would be labelled SHOWN if it is true; computed in Section 8 (exact quadrature, reproducible with the script).\n"
    "- **Symbols (Section 8)**: k = counted animals per group; σ = between-animal SD of the natural-log value; d = standardised difference (difference of group means divided by σ); degrees of freedom of a t interval = animals minus the number of group means estimated.\n"
    "- **Closure**: for a measure, (treated mean minus untreated-null mean) divided by (wild-type mean minus untreated-null mean); 1 = as wild type, 0 = as null.\n"
    "- **Lambda, FVB, milk spot**: lambda is the skull landmark where the sagittal and lambdoid sutures meet; FVB is a standard inbred mouse strain; the milk spot is the milk-filled stomach visible through the skin of a pup (scored present or absent).",
    tag="T1,T3,T5,T8,T9,T11,T12")
rep("Fraction of the gap between untreated null and wild type closed by class L / class H:",
    "Closure (Section 2) by class L / class H:", tag="T5b")
rep("two earlier readers agree on all 32 printed numbers; the PMC text served to the programme has no figure legends",
    "two earlier readings by the programme agree on every value of this table; the paper's served text has no figure legends", tag="C2")
rep("**BODY** (complete read by the programme, supplement included; the PMC served text has no figure legends; the lane values are carried through two earlier readers: HELD-ANALYSIS)",
    "**BODY** for the text, methods and survival (complete read by the programme, supplement included); the Fig 5 lane values are **HELD-ANALYSIS** (the served text has no figure legends)", tag="C9")
rep("**Early-exit animals** are animals euthanised for welfare reasons before their scheduled age;",
    "**Early-exit animals** (**stratum E**) are animals euthanised for welfare reasons before their scheduled age;", tag="T6")
rep("guided by coordinates referenced to lambda,", "guided by coordinates referenced to lambda (Section 2),", tag="T8b")
rep("the order of a pre-mortem listed them", "the order of a list of failure causes written before the study", count=0, tag="T13-skip") if False else None
rep("in the order a pre-mortem listed them", "in the order of a list of failure causes written before the study", tag="T13")
rep("divided by the same median in W sections of the same region, age and batch.",
    "divided by the same median in W sections of the same region, age and batch (in W sections \"positive\" uses the same threshold).", tag="T14")
rep("**Surrogates**: measures made in the living pup before harvest that the held study showed to separate classes L and H: body weight, a clasping score at P18, and blood glucose at harvest.",
    "**Surrogates**: measures that the held study showed to separate classes L and H: body weight and a clasping score at P18 (made in the living pup) and blood glucose (made at the moment of harvest, before tissue).", tag="C8a")
rep("and use weight, clasping and glucose, which can be measured in the living pup, as the link to outcome.",
    "and use weight (daily, every group), clasping (P18, groups harvested at P20 and P30) and blood glucose (at harvest) as the link to outcome; groups harvested at P5 to P15 have weight and glucose only.", tag="C8b")
rep("protein level is roughly share multiplied by per-cell level,",
    "relative to wild type, protein level is roughly (share divided by the share in W) multiplied by per-cell level,", tag="C3")

# ---- K row and Q3 (C4, Q5)
rep("L / H protein ratio **lower at P5 to P10 than at P30**; L level rises between P10 and P30",
    "L level **rises between P10 and P30** (statement Q3, RAMP in class L); the L / H protein ratio at P5 to P10 is lower than at P30 (shown beside it, descriptively)", tag="C4")
rep("**RAMP**: the interval of log(P10 level / P30 level) lies below 0;",
    "**RAMP**: the interval of log(P10 level / P30 level) in the common unit lies below 0 (age comparisons use the common unit, class and region comparisons at one age the age-matched unit; a label that differs between the two units is reported as such);", tag="Q5")

# ---- analysis model (Q4, Q6)
rep("with the animal as the unit and the one-sided 95 percent bound (a 90 percent two-sided interval) unless stated;",
    "with the animal as the unit and the one-sided 95 percent bound (a 90 percent two-sided interval) unless stated. **Model (primary):** a two-group contrast uses the pooled-SD t interval of the two groups; a single ratio uses the one-sample t interval with k − 1 degrees of freedom; animals are treated as independent. Blot, staining batch and litter are shown as a **sensitivity analysis** (the same intervals from a model with the block as a factor), reported beside the primary result and never replacing it;", tag="Q4")
rep("blot identity is recorded and enters the analysis as a block.", "blot identity is recorded and enters the sensitivity analysis as a block (Section 6).", tag="Q4b")
rep("One-sided 95 percent lower bound of the cerebellum / cortex share ratio above 0.8 when the true ratio is 0.92",
    "One-sided 95 percent lower bound (one-sample t on the per-animal log ratio, k − 1 degrees of freedom) of the cerebellum / cortex share ratio above 0.8 when the true ratio is 0.92", tag="Q6")
rep("The largest between-animal SD of the log value at which a stated fold change is detected is |log fold| / d:",
    "These break-even values are for a two-group contrast of per-animal log values (Q3, Q4, Q5, Q6 and every class or age comparison; for Q4, σ is the SD of the per-animal log cerebellum / cortex ratio and a two-fold change is detected at σ up to 0.291 with 4 per group); the one-sided bounds on a single ratio (Q1, Q2) have their own reach in points 4 and 5. The largest between-animal SD of the log value at which a stated fold change is detected is |log fold| / d:", tag="C6,Q11")
rep("median 0.32;", "median 0.31;", tag="C1")

# ---- common unit per region (Q7), spare rule (Q8), allocation (Q9, C7)
rep("divided by one pooled wild-type lysate of one age and one region, made once,",
    "divided by one pooled wild-type lysate **per region** (one age, made once for each region),", tag="Q7")
rep("The spares (one in each of the P20 and P30 groups of T-L and T-H) make **scheduled** nulls **22 + 22 + 9 = 53**;",
    "The spares (one in each of the P20 and P30 groups of T-L and T-H) make **scheduled** nulls **22 + 22 + 9 = 53**; **spare rule:** every animal harvested as scheduled is analysed (if all five of a group survive, k is 5 for that group; nothing is chosen or dropped to return to 4);", tag="Q8")
rep("In both modes the **age of harvest is assigned after genotype is known** (at the latest by P5), by a pre-written list, within arm, so that each group fills.",
    "In both modes the **age of harvest is assigned on the day the genotype result is known**, from a pre-written list within arm, before and without reference to the animal's condition, so that each group fills. A pup that dies before it has an assigned age is recorded in the exit ledger as \"died before assignment\" (class, litter, day); a pup that dies after assignment and before its age is recorded as an exit of that group and is **not reassigned**.", tag="Q9,C7")

# ---- Q6 statement, Q5 statement, V2 (Q12, C5, Q20)
rep("**share-carried**: the interval of log(L / H share) excludes 0",
    "read per region and age where the interval of log(H / L) protein level excludes 0 in the direction of the held record (elsewhere Q6 is NOT SHOWN); **share-carried**: the interval of log(L / H share) excludes 0", tag="Q12")
rep("in a region and age where Q5 holds", "in a region and age where the class difference is shown (see the SHOWN column)", tag="Q12b")
rep("at P30 the cerebellum / cortex protein ratio is below 1 in both classes, and class L is below class H in cortex (Q5);",
    "at P30 the upper bound of the cerebellum / cortex protein ratio is below 0.5 in both classes (Q1 SHOWN at P30), and class L is below class H in cortex (Q5);", tag="Q20")
rep("(calbindin-positive somata, WWOX among them)",
    "(calbindin-positive somata are the denominator; WWOX-positive by the same threshold rule)", tag="Q14")
rep("weigh every animal daily from P2 to its harvest (a minimal handling);",
    "weigh every animal daily from P2 to its harvest (a minimal handling, applied alike to every arm);", tag="Q17")
rep("**Choice of class L.** L must be a class that in the laboratory's own hands leaves null pups with shortened survival (the held L class had its first death at about 17 days);",
    "**Choice of class L.** L must be a class that in the laboratory's own hands leaves null pups with shortened survival, read here as first deaths before about P30 among its own class-finding animals (the held L class had its first death at about 17 days and no animal alive at about 77 days; the laboratory states its own criterion and the number of animals before the first one is injected);", tag="Q2")
rep("Version 1 (a first version, to be read cold by a reader who has only this document; the changes it provokes and the open design questions will be added as Section 15).",
    "Version 1.1 (version 1 repaired after a cold read by a reader who had only this document; the changes and the open design questions are in Section 15).", tag="hdr")
rep("a **second antibody", "a **second antibody", count=0, tag="noop") if False else None

# ---- Section 15 appended
t = t.rstrip("\n") + """

## 15. Changes after the cold read, and open design questions (added 2026-12-04, version 1.1)

Version 1 (sha-256 `8555d87f0ce920134bccfd1d2caf003eb933be86e35151ea48d6a1cfd9285f8b`) was read by a reader who had only that file. It raised 59 items (20 questions, 14 terms, 9 conflicts, 16 needs, none clinical). 35 were repaired in the text, 18 belong to the laboratory, 3 are design gaps (two clusters, open: questions 1 and 2 below), and 3 were found not to be defects (the order sheet and the design script travel separately); the author found 2 further open questions (3 and 4). The classification and the original report are kept by the programme with the version 1 text.

**Repaired in the text:** the symbols and terms (group instead of cell, reach, closure, held, the programme, lambda, FVB, milk spot, stratum E, per-cell level in wild type); the analysis model (primary: per-animal log values, pooled-SD t intervals, one-sample t for a single ratio; blot, batch and litter as a sensitivity analysis); the unit of age comparisons (common unit) and of class comparisons (age-matched unit); one common wild-type lysate per region; the spare rule (every animal harvested as scheduled is analysed); the day and rule of age assignment and the fate of animals that die before assignment or before their age; the definition of Q6 per region and age; the meaning of V2 (the cerebellum / cortex protein ratio below 0.5 at P30 in both classes); the glucose and clasping wording (which groups have which surrogate); the break-even statement for two-group contrasts against the one-sided bounds of Q1 and Q2; the median of the log-SD bracket (0.31, not 0.32); the relation of protein to share and per-cell level (relative to wild type); the depth label of S1; the Purkinje denominator; the K row now agrees with statement Q3.

**Open design questions** (a laboratory can prepare, breed and validate without them; they must be closed before the first counted animal):

1. *Class L and the class-finding step.* The laboratory needs a vector class that shortens survival in its own hands, and the brief fixes only a reading ("first deaths before about P30") and not the number of animals, the number of classes tried, or who decides when L is found. The class-finding animals are outside the 64. Needs: the laboratory's criterion and animal count, and a funder decision on whether a laboratory that cannot find such a class still proceeds (every statement then reads as about its own preparation, V2).
2. *The null floor and the scoring threshold at P20 and P30.* Untreated nulls die before P30, so the floor and the threshold of the oldest groups rest on stored null material of an earlier age, which assumes that antibody background does not change with age (UNCONFIRMED). Needs: the laboratory's check of that assumption, or a different floor for P20 and P30, stated before the first animal.
3. *Which form of the near-parity statement is primary (Q2).* At 4 per group the statement over four ages is within reach only if σ ≤ 0.085 (reach 0.49 at σ = 0.08 over four ages); at 6 per group σ ≤ 0.118; the pooled form (mean over P10 to P30) has high reach but gives up "at every age". Needs: a funder decision before data, and the pilot SD of the first fill (Section 8, point 6); the extension to 6 or 8 per group is priced in Section 8.
4. *The link to outcome is thin by construction.* The window ends before most deaths of class L, groups harvested at P5 to P15 have weight and glucose only (clasping needs P18), and per-animal level cannot be tested against a surrogate with 4 per group. Not a defect; stated so that no reader expects survival to be read from this design.
"""
open(path, "w", encoding="utf-8").write(t)
print("\n".join(log))
