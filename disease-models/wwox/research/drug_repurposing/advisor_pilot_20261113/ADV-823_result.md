# ADV-823 result — is CL:671 one line or a class? (claim registry sweep) and the flox allele identity

Seat: science, 2026-12-22. Read only: nothing edited, no retrieval, no receipt. Hand-over rows go to `it_succ_60_20261222`.
File swept: `disease-models/wwox/registries/claim_registry_current.md` at `main` 3a1a30e6 (47 claims, 1052 lines).

## Answer in one line

**A class in shape, three defects in kind.** Of the 47 claims, **27 carry later correction/trigger markers**; I compared head (Title, Status, Summary,
Clinical meaning) against the later paragraphs of **12 claims in detail**. Result: **5 real instances in 4 claims, of three different kinds**, and 6 claims
whose head/body divergence is a **declared design** ("Title, Status and Summary unchanged"), not a defect.

## The three kinds

| Kind | What it is | Instances |
|---|---|---|
| **A — head not updated after a later trigger fired** | the head still carries the state the later paragraph has closed | **CLAIM 032 (CL:671)**: Summary "cognition … `NOBODY_LOOKED`" vs L680 (PMID 36498839). **CLAIM 033 (CL:697)**: Clinical meaning "Four reservations, all mandatory, without which this claim asserts more than the data support" vs reservations **(5) and (6)** at CL:703–704; (6) says the association **does not replicate** (PMID 40875931 Table 2, zero deaths among the null/null). The count is stale and the sentence under-warns. |
| **B — head asserts at a strength the body then relabels** | the Title/Status claims an independence or a mechanism the body calls inference | **CLAIM 003 (CL:74/75)**: Title "non-cell-autonomous hypomyelination", Status `consolidated baseline`; CL:84 says the step to "non-cell-autonomous" **"is this repository's inference, not an assertion of the source"** and that the term "describes one component, not the whole phenomenon". **CLAIM 014 (CL:316/323, Status `consolidated baseline`)**: Summary "Across fetal human tissue, rat lde/lde and human neural progenitor models …"; CL:327 (2026-11-28) says it is **the convergence of one collaboration, not three independent groups**. |
| **C — two facts in one claim about the same object disagree** | no head is stale; two body paragraphs conflict | **CLAIM 036**: CL:761/762 treat the flox allele as the one of PAPER 057 (Ludes-Meyers 2009, **Aldaz lab**) and "shared" with Hussain 2019 (BK5-Cre); CL:773 calls PMID 23254685 (Abdeen 2013) "the lab that **built the allele**" — that is the **Aqeilan lab's** allele. Two alleles, one name (see the second item). |

**Not defects, so not counted:** 6 claims state the divergence themselves (002, 004, 005, 011, 021, 040: "research-layer reading, Title, Status and Summary
unchanged"); CLAIM 011 reconciles its own title in the text ("the Title's «untested for body weight» stands", CL:260); CLAIM 016 and 035 declare
their mutual exclusion on the Ser9 axis (CL:362, CL:747); CLAIM 045's "no endpoint beyond that" is already corrected at CL:997 ("asserted and not
measured"); CLAIM 043 already cites PAPER 138 in its Source. **The registry's convention (Title/Status/Summary move only by BATCH_COMMIT) makes kind A
a standing risk rather than a one-off**: any trigger that fires in a later paragraph leaves the head stale until a batch rewrites it.

## Coverage and cap (stated, not hidden)

All 47 claims parsed for head fields, later-paragraph markers and later-only PAPER citations. **Compared line by line:** 002 (wave note), 003, 011, 014, 016/035,
021 (wave note), 029 (counter-directional note), 032, 033, 036, 042 (scope note), 043, 045. **Not compared beyond structure:** 001, 004–010, 012, 013, 015, 017–020, 022–028, 030, 031,
034, 037–041, 044, 046, 047. A rate from 13 read claims would be a guess; I give none. The grouping above is mine, from those 13.

## For the Orchestrator's BATCH_COMMIT (candidate rows; each is a head rewrite, so your call)

1. **CL:671** (already in ADV-821) — kind A.
2. **CL:697** — replace "Four reservations" with the actual count (six) and add that (6) records non-replication.
3. **CL:74/75** — Title/Status: say that "non-cell-autonomous" is this repository's inference (CL:84 already says so) or lower Status from `consolidated baseline`.
4. **CL:316–323** — Summary: add "one collaboration, not independent groups" (CL:327's own correction).
5. **CL:761 / CL:773** — see below: **my ADV-821 row for these must change.**

## Second item — the Abdeen and Ludes-Meyers flox alleles: settled, **two different alleles**

Held material settles it (`files/fulltext/PMID19936220_LudesMeyers2009_PMC2777388_epmc.xml`, `PMID23254685_Abdeen2013_PMC3943428_nihms445139.xml`,
`PMID30290271_Hussain2019_PMC_r2.xml`, `PMID33914858_Repudi2021_Brain_operator_supplied.txt`):
- **Ludes-Meyers 2009 (PLoS ONE, Aldaz lab, MD Anderson):** exon 1 floxed; pK-11 vector, **retained ~2 kb pgk-neo in the 5′ region** (its own text tests that this does not impair growth); BAC 9N99; BglII site introduced in intron 1.
- **Abdeen 2013 (J Cell Physiol, Aqeilan lab):** exon 1 floxed; **different construct** (1.16 kb exon-1 fragment into Loxp-Frt-PGK-Neo-pA-Frt, 129SvJ BAC, R1 ES cells). Each paper cites the other; neither claims the other's allele.
- **Who used which:** Hussain 2019 (BK5-Cre, 2-week KO) = **Aldaz allele** ("previously described … Ludes-Meyers et al., 2009"), so CL:762's "shared floxed allele" between EIIA-Cre (CLAIM 036's paper) and BK5-Cre is **correct**. Repudi 2021 *Brain* (Nes-Cre, Syn1-Cre, Olig2-Cre, GFAP-Cre) = **Aqeilan allele** (its ref 22 = Abdeen 2013).
- **Consequence for my ADV-821 row on CL:761/773 — a correction to my own table:** I wrote that "nobody has used the allele in this direction" is false because Repudi used a flox allele with neuron-restricted Cre. **Repudi used the other allele.** For *the Aldaz allele* the sentence **holds** in the held corpus (its only recorded uses are whole-body: EIIA-Cre 2009, BK5-Cre 2019). What is false is the gap's wording: the question it names (cell-autonomous neuronal loss vs systemic metabolic damage) **has been asked with the Aqeilan allele**, and the surviving narrow gap (no blood glucose in those conditional mice) is unchanged. **Replacement for CL:761 and CL:773: name the allele (Aldaz, PAPER 057), and say the neuron-restricted deletions of PMID 33914858 used a different, Aqeilan-built allele.** CL:773's "the lab that built the allele" is the Aqeilan lab and does not refer to the allele of CLAIM 036.
- Not checked: whether any later paper crossed the Aldaz allele to a neuron-restricted Cre (the held registries show none).

## Paste line for RP-015

`ADV-823 (2026-12-22): CL:671 is a class in shape, three defects in kind — A head not updated after a trigger fired (CLAIM 032, 033), B head stronger than body (003, 014), C two paragraphs disagree (036, two different flox alleles: Aldaz 2009 vs Aqeilan 2013). 13 of 47 claims read in detail, 5 instances, no rate claimed; 6 claims state their head/body divergence by design. ADV-821's CL:761/773 row corrected: Repudi used the Aqeilan allele, so the Aldaz-allele sentence holds and the allele must be named.`
