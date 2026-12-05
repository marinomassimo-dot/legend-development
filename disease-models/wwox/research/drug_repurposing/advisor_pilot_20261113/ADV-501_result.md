# ADV-501 result — final blind reading of the perampanel card (campaign advisor_pilot_20261113)

Status: Part A written BEFORE any source, delta, register row, earlier ADV result or primary record was opened (written
after the card was rendered from the landed build, and after nothing else). Parts B onward are appended afterwards.
Recipient: ADV. Author: SCI window (no mandate bound, no delegate used, no outside contact, no spend).

## 0. Build (what was read)

- Landed main commit built: `f5e5916f3` (contains `59805bae0`, the build ADV-497 measured). Worktree branch `worktree-sci-adv501`
  (merge of f5e5916f3 only; no file of the repository was edited other than this record).
- Command: `framework/scripts/repurposing_view.py package --pages-out <empty dir>` → "Audited Pages publication with 42 files".
- Section `compound-analyses` (`ADV-464/section_check.py` extraction rule): sha256
  `7f081f7d8e531c066f1558dc8a011fb64272c30c007f290e5a21013a26f9f677`, 465,465 bytes, **242 cards**.
- `ADV-476/dose_scan.py <pages-out> --reviewed ADV-476/reviewed_nondosing.txt`: `index.html cards=242 unreviewed_hits=0`;
  TOTAL unreviewed dosing hits 0, reviewed non-dosing hits 5, files scanned 42.
- Perampanel card: 5,642 bytes of HTML, extracted verbatim from that section.

## 1. Predictions (fixed before Part A and before any source)

- P1. REPAIR items remaining: **5 to 8** (every changed card read so far carried findings; four repair rounds have been
  made by sentence and none by a whole-card reading).
- P2. At least one number carried on the card fails or is mislabelled against its primary record: **probability about 0.6**;
  most likely places: the Grik5/Grik1 ratio ranges (which rows and which tissue each end comes from), the "30 bursts, 5
  animals" attachment in the Bretón sentence, and the 17.0 against 55.1 − 38.0 = 17.1 rounding.
- P3. The research-order sentence and the 17.0-point contrast are kept inside their stated limit in the details, but the
  limit "descriptive, not a test" does not travel to the facts panel (the part a visitor reads without opening the details).
- Two explanations for "+17.0" while 55.1 − 38.0 = 17.1: (A) the contrast is computed on unrounded means (for example
  38.04 and 55.06); (B) it is a different estimator (mean of library differences, or a pooled count ratio). Predicted
  observable: with the per-library values A reproduces 17.0 to one decimal and B does not equal 55.1 − 38.0 on the printed
  values. Counterexample to A: unrounded means that cannot give 17.0 at one decimal.

## PART A — blind reading, as a visitor sees the card

Card order as rendered: tag "Targeted comparison"; title; strand "Seizure circuits"; role "Comparator for AMPA and kainate
effects"; three facts (Why it matters / What is still uncertain / What would move it forward); two links ("Link to this
analysis", "Related investigation"); then a collapsed "Evidence and scientific detail" with a paragraph, a "Research
question" and five links.

### A1. What a visitor learns

1. Perampanel is used as a research comparator in a question about whether postsynaptic suppression and presynaptic
   glutamate-release effects point the same way. No use is proposed.
2. A single juvenile mouse RNA signal (a 29-amino-acid insert of one kainate-receptor gene, Grik1, higher in neuronal-deletion
   hippocampus: 38.0% control, 55.1% knockout) exists, with small libraries and several robustness checks; it does not
   establish a drug effect.
3. A published mouse slice paper (Bretón 2021) gives reversal-type intercepts that are not membrane potentials.
4. Perampanel engagement at kainate receptors in Wwox cortex is not shown.
5. Grik5 mRNA exceeds Grik1 mRNA by a large factor in every tissue; that is a baseline, not a receptor hierarchy.
6. A WWOX–Neto link is a hypothesis only, with null searches dated.
7. More corrections exist in a linked document; none of the records tests Wwox loss or a perampanel effect in Wwox-deficient
   tissue; planned comparisons "keep their stated order".
8. Next step: compare presynaptic release and postsynaptic currents at comparable burst suppression, with an AMPA reference.
   (Details, once opened: a research-order sentence, a sensitivity range, a research question.)

A visitor does **not** learn: what perampanel is (what class of drug, what it is used for), what the Grik1 insert does,
what "burst suppression" or "early recruitment" mean in a slice, or where the "stated order" is stated.

### A2. Any sentence readable as efficacy, availability, recommendation, dosing, or stronger than its limit

- **Dosing:** none. No amount, regimen, concentration of a drug or exposure figure. (The mV values and percentages are
  measurements of tissue, not of a drug.)
- **Availability:** none stated. Perampanel is not described as obtainable, approved or used for anything.
- **Efficacy:** none stated; "a fall in net firing under perampanel would leave the presynaptic question open" is a
  conditional about a future experiment. But the details sentence "Prioritize a juvenile test of two potentially opposing
  hippocampal effects: suppression of postsynaptic kainate currents and a possible change in presynaptic glutamate release"
  states the first effect as a given mechanism of perampanel, while the facts panel says engagement at kainate receptors is
  not shown. Read together, the two are in tension for a reader who does not know that "suppression" is the hypothesis.
- **Recommendation:** the verb "**Prioritize**" is an imperative in the first sentence of the details. It is qualified three
  times ("as a research order only", "not a score", "no ranking ... is supported", "no use is proposed"), so it is bounded, but
  the word "prioritize", the word "ranking" and the heading style of the sentence sit close, and a visitor who reads only
  the first clause reads an instruction. The "Research question ... Hold burst suppression comparable." is also an
  imperative; it is a design instruction, not a clinical one.
- **Stronger than its stated limit:**
  1. "none of these records tests Wwox loss or shows a perampanel effect in Wwox-deficient tissue" contradicts the card's
     own first number: the Grik1 signal is measured in Wwox neuronal-deletion knockouts. What the records do not test is
     the effect of Wwox loss on kainate-receptor *function*, or a perampanel effect. As written, the sentence says the
     signal is not a test of Wwox loss, while the card calls the groups "knockouts".
  2. "one of ten relabelings gives an equal or larger difference" sits in the facts panel without "descriptive, not a test".
     With 2 versus 3 libraries there are exactly 10 labelings, so the observed one is the extreme and 1/10 is the floor, not
     a finding. A reader sees "one of ten" and may read a permutation result near significance. The details paragraph says
     "descriptive ... not a test"; the panel does not.
  3. "the planned comparisons keep their stated order": no order is stated on the card (the "What would move it forward" cell
     lists items, with no sequence). A reference to an order the visitor cannot see.
  4. "Grik5 mRNA ... so it is a baseline of these tissues": "so" draws a conclusion from a range that is wide (14 to 41)
     in the mutant arm; the claim is about tissue abundance, said in a hedged way, but the wide range is not explained.
  5. "The myelin-stage signature was shared with acquired injury." (details) has no referent: which signature, of which
     comparison; it reads as a limit on the Grik1 signal (the signal may be a developmental/myelination-stage feature) but
     does not say so.
  6. "Adult P47T junction counts had the same sign but missed the prespecified coverage threshold." The facts panel says only
     "three other P17 contrasts do not reproduce it"; the adult same-sign result is in the details only. A visitor of the
     panel gets the negatives but not the one supporting adult same-sign observation; the opposite omission is also possible
     (adult same sign but not tested). Order of limits and claims is therefore different in panel and details.

### A3. Every number and its apparent source

| Number on the card | Where | Apparent source |
|---|---|---|
| 38.0%, 55.1%, "+17.0 points" (55.1 − 38.0 = 17.1 on the printed values) | panel, details | a Grik1 29-aa insert share (splice junction analysis) of a P17 hippocampus RNA-seq set; the +17.0 is a rounding or estimator question |
| 2 control and 3 knockout libraries | panel, details | same RNA-seq set (replicate unit: library; species: mouse; P17, neuronal deletion) |
| +12.6 to +22.1 (leave one out) | panel, details | recomputation across the five libraries |
| −1.3 (leave one out plus least-favourable unclassified) | panel | same, with a bound on unclassified transcripts |
| +1.5 to +27.9 (reassigning unclassified) ; −1.3 to +32.6 (both together) | details | same recomputation |
| "one of ten relabelings" | panel | 2 versus 3 libraries: 10 labelings; observed one is among them |
| "three other P17 contrasts" | panel | other P17 comparisons of the same dataset (not named) |
| PMID 34634460; Fig. 3B | panel | Bretón 2021 (mouse neocortical slices, layer II/III pyramidal neurons) |
| +6 mV, −31 mV, −36 mV; "± about 10 to 12 mV (error type not named)"; "30 bursts, 5 animals" | panel | Fig. 3B of that paper; "30 bursts, 5 animals" is attached only to the −31 mV item |
| "Grik5 about 14 to 41 times Grik1 in the mutant arm", "about 17 to 40 (P17)", "24 to 27 (P47T)" ; "2 to 4 animals per arm"; "5 against 5" | panel | bulk RNA expression tables (P17 cortex and hippocampus; adult forebrain of the P47T line); replicate unit: animal; the unit of the ratio (counts, TPM) is not stated |
| "no PPxY motif in GRIK1 to GRIK5, one candidate PPHY in each of NETO1 and NETO2" | panel | sequence scan |
| "WWOX AND (NETO1 OR NETO2), 0 records, 2026-12-04"; "STRING and IntAct (2026-11-19)" | panel | PubMed query by date; interaction databases (no query written for STRING/IntAct) |
| "Eleven further source-checked items", "five readings not entered", "section 6" | panel | the linked "Reviewed corrections, 2026-12-04" |

### A4. Does it read as a whole

- Length: the "What is still uncertain" cell alone is about 3,300 characters in a single paragraph, six distinct subjects
  (signal, Bretón, engagement, mRNA ratios, Neto, corrections). It is a reference note, not a card line.
- The strongest limit (engagement not shown; no Wwox test) is in the middle and at the very end; the limit that makes the
  card safe ("research comparator only and no use is proposed") is at the start, which is right.
- Undefined for a visitor: P17 (postnatal day 17), P47T (a mutant line), Grik1/GluK1 and the insert ("29-amino-acid insert",
  and in the details "GluK1c-like" with no gloss), "isoform", "libraries", "junction counts", "burst suppression", "early
  recruitment", "inhibitory recruitment", "AMPA reference", "CA3 output", "GluK1 antagonism", "net firing". "Grik1" is used
  in the signal sentence before the "Grik1 to Grik5: genes for GluK1 to GluK5" gloss, which comes much later.
- No raw enum seen; "Wwox" and "WWOX" are both used (gene versus mouse gene naming is consistent with convention).
- Link labels: "Related investigation" (#INV-05) does not say what it is; "Perampanel correction" and "Reviewed corrections,
  2026-12-04" are two labels for different documents; the panel's "linked corrections, section 6" is not visibly linked from
  the panel (the link is only in the collapsed details). Four of the five links lead to GitHub `blob/main` pages and depend on
  those paths existing on main.
- The research order ("Prioritize ...") appears in the details, the same details that say "No ranking ... is supported": two
  different meanings of priority (a design order within one compound versus ranking across compounds) are not named as such.

### A5. Candidate REPAIR items from Part A (to be confirmed or dropped after Part B)

R-A1 contradiction "none of these records tests Wwox loss"; R-A2 "one of ten relabelings" without "descriptive, not a test" in
the panel (and say that 10 is the maximum for 2 v 3); R-A3 "keep their stated order" without a stated order; R-A4 "myelin-stage
signature" referent; R-A5 "Prioritize" imperative; R-A6 undefined terms (P17, P47T, GluK1c-like, burst suppression, early
recruitment); R-A7 kainate-current suppression stated as given in the details versus "engagement not shown"; R-A8 "30 bursts,
5 animals" attachment; R-A9 17.0 versus 17.1; R-A10 link labels and that the corrections link is not in the panel.

### A6. What I had seen before writing Part A

- The text of this assignment (ADV-501), which names, in quotation: "descriptive, not a test", "Prioritize a juvenile test ...,
  as a research order only", the 17.0-point contrast with n of 2 versus 3 libraries, the character counts 6,283, 3,548 and
  4,279, and the two ADV-492 open items (ILAE page 179, L2 four-asterisk mark). Nothing about the card's other content.
- The roadmap Standing method bullets "External contributions and the discovery loop" and "Three checks before writing not held".
- The state manifest (READY) and the project memory index lines (titles only).
- The build output (section hash, 242 cards, dose scan 0 unreviewed hits) and the rendered card HTML. No register row, cycle
  row, delta, primary record, earlier ADV result (ADV-475, 482, 492, 497) or the other perampanel folders was opened.

> Correction to Part A, found in Part B: the register cell "What is still uncertain" is 2,258 characters (I wrote "about 3,300" from the
> rendered look); the whole visible facts panel is about 2,650 characters. Part A is otherwise left as written.

## PART B — comparison with sources (opened only after Part A was saved)

Sources opened: register row (`continuous_compounds/README.md` line 741); cycle row (`cycle_20261123/README.md` perampanel row and the
dated ADV-497 correction); `continuous_compounds/perampanel/reviewed_delta_20261204.md` in full; `perampanel_kainate_20261123/README.md`,
`results/isoform_summary.tsv`, `results/isoforms.tsv`; `perampanel_20261122/README.md` (lines 1 to 3, 64 to 66);
ADV-467 `out/long_values.tsv` and `group_means_and_ratios.tsv`; Bretón 2021 held full text
(`files/fulltext/PMID34634460_PMC8609180_efetch_2026-12-01.xml`, Fig. 3 legend and Results); PubMed abstracts of PMID 35654603 and
PMID 22433907 (PubMed tool, 2026-12-05); Cheng 2020 held full text and held Fig. 7 PNG; the rendered `INV-05` block of the Pages build;
`repurposing_compound_analyses.py` lines 105 to 135; the ADV-497 result (lines naming the base and the generator rule). Not opened: the ADV-475/482/492 results.

### B1. Every number against its primary record

| Number on the card | Primary record, depth, replicate unit, species | Result |
|---|---|---|
| 38.0% → 55.1%, +17.0 points | `isoform_summary.tsv` row neuronal_hippocampus: 0.38041 → 0.55063, delta 0.17021. Per-library fractions (`isoforms.tsv`): controls S_Ctrl_1 0.3358, S_Ctrl_2 0.4250; knockouts S_KO_1 0.5922, S_KO_2 0.4492, S_KO_3 0.6105. Replicate = library (one animal each), mouse P17, Syn-Cre neuronal deletion, hippocampus; estimator = inclusion TPM over inclusion plus skipping TPM | **REPRODUCED.** Explanation (A) of Part A holds: +17.0 is computed on unrounded means (55.1 − 38.0 = 17.1 on the printed values). A visible one-decimal oddity only |
| 2 control, 3 knockout libraries | same table | REPRODUCED |
| leave-one-out +12.6 to +22.1 | summary row 0.12558 to 0.22093 | REPRODUCED |
| all unclassified assigned adversarially +1.5 to +27.9 (details) | 0.01534 to 0.27873 | REPRODUCED |
| both together −1.3 to +32.6 | −0.01308 to 0.32622 | REPRODUCED; the panel's "adding the least favourable assignment ... reaches −1.3" is the combined minimum and is worded compatibly |
| "one of ten relabelings gives an equal or larger difference" | kainate README: of the ten ways to assign two of five libraries to control, one gives an equal or larger positive difference, two an equal or larger absolute difference | REPRODUCED in value; **the observed labeling is itself that one**, so 1 in 10 is the floor for 2 versus 3 libraries (R2) |
| three other P17 contrasts do not reproduce it | summary rows: −5.4 (cortex, 4 v 3), −4.4 (neural-lineage hippocampus, 2 v 2), +3.0 (global hippocampus, 3 v 2) | REPRODUCED; one is the same sign but small |
| Adult P47T junction counts same sign, missed prespecified coverage | kainate README: +16.86 points primary; 38 and 74 informative fragments against a required 75 per genotype and 12 in every animal; four of five controls below 12 | REPRODUCED |
| Bretón: +6, −31, −36 mV; ± about 10 to 12; Fig. 3B; 30 bursts, 5 animals on −31 only | Fig. 3 legend and Results (held XML, 2026-12-01): −31 (± 9.5; n = 30 bursts, 5 animals), +6 (± 11.6), −36 (± 9.8); layer II/III pyramidal neurons, mouse neocortical slices, P13 to P17; all three panels are in Fig. 3B of the legend (the Results text calls the full burst Fig. 3A) | REPRODUCED; "30 bursts, 5 animals" is attached to −31 only, as the legend has it. **Omitted on the card: the slices are from Wwox neuron-specific knockout (S-KO) mice** (R1) |
| Grik5 about 14 to 41 times Grik1 in the mutant arm | Recomputed from ADV-467 `long_values.tsv` (ratio of group means): P17 mutant or deletion arms 40.6, 32.8, 39.9, 13.8 (the delta table prints 32.9 for the second); P47T forebrain mutant arms 20.4, 25.9, 32.5 (delta prints 32.6). Replicate unit animal; unit TPM (P17) and CPM (P47T) | REPRODUCED within 0.1. The range is a ratio of group means across four P17 models; per-animal ratios span 12.5 to 45.5, which the card does not claim. The card names neither "ratio of group means" nor the units (R12) |
| about 17 to 40 (P17) in controls | 16.9, 24.3, 25.5, 40.4 | REPRODUCED |
| about 24 to 27 (P47T) | 24.0, 26.8, 27.2 | REPRODUCED |
| 2 to 4 animals per arm (P17); 5 against 5 (P47T) | P17 mutant arms 3, 3, 2, 2 and control arms 4, 2, 2, 3 animals; P47T forebrain 5 and 5 (cerebellum 3 and 4 is not on the card; its ratio 3.6 is the exception the delta records) | REPRODUCED |
| no PPxY in GRIK1 to GRIK5; PPHY once in NETO1 and in NETO2 | delta 5c: UniProt entries, no PPxY or LPxY; PPHY at 390 and 395 | carried from the delta, not re-fetched; the card says "no PPxY" and omits "or LPxY" (not a loss) |
| PubMed `WWOX AND (NETO1 OR NETO2)`, 0 records, 2026-12-04; STRING and IntAct 2026-11-19 | delta 5c; no query string is given for STRING or IntAct | carried as written; the negative carries date and corpus for PubMed; the interaction-database query is recorded nowhere |
| Eleven further items; five readings not entered; section 6 | delta section 6: eleven claims in ten rows; "Open, not entered" has three bullets that hold five items | REPRODUCED |
| Dosing, concentration, exposure | `dose_scan.py`: 0 unreviewed hits on the 42 files; none on the card by my own reading | none |

No number on the card fails against its primary record. Prediction P2 (at least one number fails or is mislabelled, p about 0.6) is
met only in the weak sense: two numbers are unlabelled in a way that matters (R1: Bretón genotype; R12: ratio scope and unit); none is wrong.

### B2. Every limit sentence against its source

| Card sentence | Source | Verdict |
|---|---|---|
| "model-specific, its sign does not establish a functional drug effect; research comparator only, no use is proposed" | kainate README; delta "Not claimed" | holds |
| "Engagement of perampanel at kainate receptors in Wwox cortex is not shown" | delta section 3 | holds; the half sentence that travelled with it in the delta ("action depends on subunit and preparation"; GluK5 needed) did not (R5) |
| "an mRNA hierarchy is not a receptor hierarchy" | delta 5b | holds |
| "A WWOX–Neto link ... is a hypothesis only" | delta 5c | holds |
| "none of these records tests Wwox loss ..." | delta section 6 says it of the eleven section-6 records only | **does not hold as moved onto the card** (R1) |
| "the planned comparisons keep their stated order" | delta: "the order of the two comparisons" means perampanel versus radiprodil, set out in the delta; the perampanel card states no order | **dangling** (R3) |
| "The myelin-stage signature was shared with acquired injury" | `perampanel_20261122/README.md`: the myelin-minus-COP stage contrast has the same sign after kainate injury and in Wwox hippocampus; "not evidence of a Wwox-specific imbalance" | content held, **referent lost** (R4) |
| "Prioritize ... as a research order only" | kainate README "Decision. Prioritize the juvenile hippocampal release prediction for a circuit-specific test"; ADV-497 dated note (no file ranks perampanel against other compounds) | holds; see R5 for the verb and for the unqualified mechanism clause |

### B3. Repaired sentences against the repair they came from: was the epistemic content kept?

- ADV-497 (cycle row: n, three ranges, "descriptive, not a test", research-order wording): kept. The earlier "rose 17.0 points" without n or ranges is gone;
  all numbers reproduce. What the repair did not carry from the kainate README: the knockout mean (55.1%) equals the control means of the other two
  hippocampal comparisons (55.0% and 59.6%; "the separate control backgrounds are not interchangeable"). The strongest alternative reading of the
  +17.0 is a low control mean in this series (R6). It was never on the card and is the most informative limit the card still lacks.
- ADV-492 (card shortened 6,283 to 3,548): "Ceolin ... at the highest level tested" and "Lee 2026 ... low or weak" now live in delta section 6 rows 1 and 5 (PubMed abstract of
  PMID 22433907 confirms: no effect on the NMDA- or kainate-receptor field responses at the highest level tested). They are absent from the card by design, and the card's one remaining
  kainate-pharmacology statement (suppression of postsynaptic kainate currents, details paragraph) lost its qualifier in that move (R5).
- ADV-475/482: not re-read separately; their surviving sentences are the ones above.

### B4. The two items ADV-492 left unsettled

1. **ILAE 2026 congress abstract book, page 179 (perampanel timing, basolateral amygdala).** Not settled. One standard web search (2026-12-05; terms: ILAE 2026 congress abstract book perampanel spike latency
   basolateral amygdala optogenetic stimulation) returned no abstract book and no matching abstract; no direct route to the book was found. The statement is no longer on the perampanel card (it lives in delta
   section 6 row 5). Proposed wording for that row: "The triggering statement (latency prolonged, unchanged or shortened with strong, intermediate or weak stimulation) rests on a congress abstract that could not be
   re-opened on 2026-12-05 (abstract-book page 179, no search hit); the journal abstract speaks of early AMPA currents only."
2. **L2, the four-asterisk panel mark.** Settled by opening the held figure: Cheng 2020 Fig. 7d (held PNG `files/fulltext/PMID32000863_Cheng2020_assets/40478_2020_883_Fig7_HTML.png`) carries four asterisks for PTZ against PTZ + LiCl in all three genotype panels
   (+/+, +/−, −/−); Fig. 7b carries three asterisks and "n.s."; the held legend defines only "*** P < 0.001" and "n.s.". The mark is real and not defined by the legend. The item belongs to the lithium
   card, not to the perampanel card. Cleaner wording than ADV-488's: "the panel marks the difference with four asterisks; the legend defines only P < 0.001 (three)".

### B5. Other findings from the build

- Against the previous recorded hash base `c202fe812` (hash `6e533eed…1647`, 242 cards, 455,681 bytes): new hash `7f081f7d…f677`, 465,465 bytes, 242 cards, added none, removed none, **changed ten**:
  amlexanox, baricitinib, btx_a51, calcitriol, creatine, fenfluramine, ov329, perampanel, pridopidine, radiprodil. Nine of the ten are not this assignment's and were not read. ADV-497
  measured the same hash (`7f081f7d…`) on `59805bae0`, so those nine landed before ADV-497 and no card changed between `59805bae0` and `f5e5916f3`. **Expected live section hash after deploying `f5e5916f3` or later with no further card change: `7f081f7d8e531c066f1558dc8a011fb64272c30c007f290e5a21013a26f9f677`.**
- The tag `Targeted comparison` comes from the generator rule `result.startswith("Prioritize ")` (`repurposing_compound_analyses.py`); any repair of the details sentence must keep the first word and the space.
- Dose scan: `index.html cards=242 unreviewed_hits=0 reviewed_nondosing=3`; total 0 unreviewed, 5 reviewed non-dosing, 42 files.

## PART C — REPAIR items (exact sentence, exact fix; ADV decides; no card or file other than this record was edited)

Wording is proposed text only. Every clause cites a source named above. None carries a dose or amount of any drug.

| # | Weight | Where | Sentence now | Proposed fix | Source |
|---|---|---|---|---|---|
| R1 | before deploy | facts panel, last sentence; and the Bretón sentence | "What this does not change: none of these records tests Wwox loss or shows a perampanel effect in Wwox-deficient tissue", while the card's first number is measured in Wwox neuronal-deletion mice and the Bretón recordings are from Wwox S-KO slices, which the card never says | Bretón: "In Bretón 2021 (PMID 34634460, Fig. 3B; Wwox neuron-specific knockout mice, neocortical slices at P13 to P17, layer II/III pyramidal neurons) ...". Last sentence: "What this does not change: none of these records shows a perampanel effect, or a kainate-receptor current, in Wwox-deficient tissue" | Bretón Fig. 3 legend and Results ("in the Wwox S-KO mouse brains"); delta section 3b (Synapsin-Cre, P13 to P17) |
| R2 | before deploy | facts panel | "one of ten relabelings gives an equal or larger difference" | "the observed labeling is one of the ten possible splits of 2 versus 3 libraries, so this is a descriptive contrast, not a test, and no result below 1 in 10 is possible" | kainate README; `isoform_summary.tsv` |
| R3 | before deploy | facts panel, last words | "the planned comparisons keep their stated order" | "the order of the two planned comparisons (perampanel, then radiprodil) stays as set in the linked corrections", or delete the clause; the card itself states no order | delta, "What this does to the decision" |
| R4 | before deploy | details paragraph, last sentence | "The myelin-stage signature was shared with acquired injury." | "A myelin-stage marker contrast in Wwox hippocampus had the same sign as in an acquired kainate-injury model, so it does not show a Wwox-specific imbalance (linked note, in Italian; see R10)." | `perampanel_20261122/README.md` lines 64 to 66 |
| R5 | before deploy | details paragraph, first sentence; the Grik5 sentence | "Prioritize a juvenile test of two potentially opposing hippocampal effects, as a research order only: suppression of postsynaptic kainate currents and a possible change in presynaptic glutamate release." | Keep "Prioritize " as the first word. Replace the mechanism clause with: "possible suppression of postsynaptic kainate currents (reported for GluK5-containing receptors in one study; a field-potential study found no kainate effect at the highest level tested; neither in Wwox tissue)". Add to the Grik5 sentence: "(in that study perampanel's inhibition of kainate receptors needed GluK5 as a subunit, which is why this ratio is shown)". Keep the sentence "No ranking of perampanel against the other compounds ... is supported" adjacent: "prioritize" orders experiments within this strand and ranks no drug | PubMed abstracts PMID 35654603 and PMID 22433907 (2026-12-05); delta sections 3 and 6 row 1; ADV-497 dated note |
| R6 | next round | facts panel, after "three other P17 contrasts do not reproduce it" | the other contrasts are given only as "do not reproduce it" | "(−5.4, −4.4, +3.0 points; the knockout value of 55.1% equals the control means of two other hippocampal series, 55.0% and 59.6%, so a low control mean in this series is an alternative reading)" | kainate README; `isoform_summary.tsv` |
| R7 | next round | facts panel and details | undefined or out of order: Grik1 used before the gloss "Grik1 to Grik5: genes for GluK1 to GluK5"; P17; P47T; "GluK1c-like" (details); "libraries"; "burst suppression"; "early recruitment"; "inhibitory recruitment"; "CA3 output"; "net firing" | Move the gloss to the first use; "P17 (postnatal day 17)"; "P47T (a mutant mouse allele)"; "GluK1c-like (the developmentally expressed form that carries the insert)"; one plain clause each for "burst suppression" and "early recruitment", or plain terms; say once what perampanel is ("an AMPA-receptor antagonist already used as an antiseizure drug; no use is proposed") | kainate README; PMID 35654603 abstract |
| R8 | next round | links | "Related investigation" → `#INV-05`, which is "NMDAR antagonism (the carded tool compound and the clinically used class)", position 3 (tie), with a "Reason for the priority"; perampanel is in its compound list and its next test adds an AMPA/kainate arm | Relabel: "Related investigation: NMDA-receptor antagonism (its next test adds an AMPA/kainate arm)", or ADV confirms INV-05 is the intended target and re-maps | rendered INV-05 block of the Pages build |
| R9 | optional | Bretón sentence | the same Bretón section (heading: "Postsynaptic, but not presynaptic, glutamatergic changes occur in Wwox S-KO neocortical pyramidal neurons") bears on the card's own presynaptic-versus-postsynaptic question; the delta's limit is that "amplitude up, frequency unchanged" does not show a purely postsynaptic origin | one clause, only if the card is meant to carry the counter-signal: "the same paper reports neocortical changes it calls postsynaptic; its frequency test does not show a purely postsynaptic origin" | Bretón section title; delta section 1 mEPSC row |
| R10 | next round | links | "Perampanel correction" is a page in Italian (title "Perampanel nella perdita di funzione di WWOX") dated 2026-11-22 and is where the myelin sentence lives; the label tells the visitor neither | Relabel "Myelin-stage comparison (page in Italian)" or link an English page | `perampanel_20261122/README.md` line 1 |
| R11 | optional | facts panel | "+17.0 points" beside 55.1% and 38.0% (difference 17.1 on the printed values) | "(+17.0 points from the unrounded estimates)" | `isoform_summary.tsv` |
| R12 | optional | facts panel | "Grik5 mRNA is about 14 to 41 times Grik1 in the mutant arm ..." | add "ratio of group means; P17 in TPM, P47T in counts per million" | `group_means_and_ratios.tsv`; recompute above |

Count: **12 items: 5 before deploy (R1 to R5), 4 next round (R6 to R8, R10), 3 optional (R9, R11, R12).**
No item is a dosing, availability, efficacy or recommendation claim: the card contains none.

## Predictions against results

| Prediction | Result |
|---|---|
| P1: 5 to 8 REPAIR items remain | **12 listed, 5 before deploy.** Above the predicted range; the extra items are label, definition and scope items found by reading the page and the delta together |
| P2: at least one number fails or is mislabelled (p about 0.6) | No number fails. Two are mislabelled by omission (Bretón genotype; ratio scope and unit). The 17.0 versus 17.1 oddity is rounding (explanation A) |
| P3: the limit "descriptive, not a test" does not travel to the facts panel | Confirmed (R2) |

## Validation rule (for ADV)

- **Decision named:** whether the perampanel card goes to the deploy as it is or through a further repair round; the expected live section hash.
- **Minimum useful result:** verdict with exact sentences: **one more bounded repair round, R1 to R5, before deploy**. R1 (a negative sentence that the card's own first number contradicts), R3 and R4 (referents the visitor cannot find) are sentence-level errors, not style. The card holds no dosing, efficacy, availability or recommendation claim, so nothing here is a safety stop. Expected live hash if deployed as it is: `7f081f7d…f677`.
- **GO action:** apply R1 to R5 in the register cell and the cycle row (outside this record; keep "Prioritize " as the first word), rebuild with `package --pages-out`, run `section_check.py` against the `f5e5916f3` build (only perampanel should change) and `dose_scan.py`, then deploy and compare the live hash with the rebuilt one. R6 to R12 can ride the same round or the next.
- **NO-GO consequence:** deploying as it is publishes R1's sentence (no record tests Wwox loss, beside a first number measured in Wwox knockouts) and a "one of ten relabelings" without its floor; no dose and no recommendation is published.
- **Inconclusive use:** ILAE page 179 stays unsettled and is not on the card; the proposed delta wording above suffices; L2 is settled and belongs to the lithium card.

## State at the end

Before writing Part A I had seen exactly what section A6 lists: the assignment text, the roadmap bullets, the manifest and memory titles, the build outputs and the rendered card HTML; no register row, cycle row, delta, primary record or earlier ADV result. Everything in Parts B and C was written after opening the sources named at the top of Part B. No delegate used; no outside contact; PubMed tool reads and one standard web search (ILAE) only; no refusal or challenge page met; no Write refused.
