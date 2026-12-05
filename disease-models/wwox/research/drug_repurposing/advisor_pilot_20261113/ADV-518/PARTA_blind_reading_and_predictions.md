# ADV-518 · Part A — blind reading of the perampanel card (written before any source was opened)

Written 2026-12-05 (UTC 02:2x), in the SCI window of ADV-518, before opening ADV-514_result.md, ADV-508_result.md, any delta, register row, cycle row or primary record. The card text read is `card_perampanel_as_rendered.txt` in this folder, extracted from the Pages package built from main 60fb9a286 (see the result file for the build).

## What I had seen before writing this part (exact)

- The ADV-518 assignment text. It already tells me: ADV-514 applied 12 of 13 ADV-508 items (R1-R5, R6a, R7-R12); R13 and R6b-e were not applied; R2 and R11 differ from ADV-508's wording ("consistent with a postsynaptic mechanistic change"; "five mutant animals, not ten"); the R5 CA3-to-CA1 clause rests on an abstract and the README; the generated "Related investigation" label is unchanged; and the list of sentences to watch.
- The roadmap Standing-method bullets (external contributions; three checks).
- The git subject lines of the three most recent perampanel-card commits (ADV-514: "R1-R5, R6a, R7-R12; R13 and R6b-e not applied"; ADV-503: "R1-R7, R9-R12; R8 reported"; ADV-492: "perampanel card 6283 to 3548 characters").
- The usage/head of `ADV-464/section_check.py` and `ADV-476/dose_scan.py`, and `ADV-464/PARTB_DEPLOY_NOTE.md` (a deploy note about other cards; no perampanel content).
- The outputs of the two builds' section check and dose scan (hashes, card counts, changed card ids, 0 unreviewed dosing hits), and the byte sizes of the card in the two builds (not a diff).
- I had NOT seen: ADV-514_result.md, ADV-508_result.md, ADV-503/501 results, any delta, the register row, the cycle row, any primary record or README linked from the card.

## Predictions (fixed before comparison)

- REPAIR items remaining after the comparison: **5** (plausible range 3 to 8). Most likely sources: the long single-paragraph "still uncertain" block (readability), source-of-approval wording, unnamed series/derivation behind some limit numbers, label/link issues, residual R13/R6b-e items.
- Numbers: **probability 0.4 that at least one number fails** an exact recomputation from primary rows (most likely by rounding or a range endpoint, not by a wrong direction). Probability 0.15 that the headline 38.0 / 55.1 / +17.0 fails.
- The perampanel card is the only change against the previous build: **no** (I expect the 242-card section to differ in other cards too, because other landed work sits between the builds; to be tested).

## (a) What a visitor learns

1. Perampanel is presented as a research comparator for AMPA- and kainate-receptor effects, not as a treatment; it is described as an approved antiseizure drug and a non-competitive AMPA-receptor antagonist.
2. The question: do postsynaptic suppression and presynaptic effects on glutamate release point the same way, in juvenile Wwox-deficient tissue.
3. One RNA-level signal in a juvenile mouse hippocampus data set (the share of Grik1 transcripts with a 29-amino-acid insert: 38.0% controls, 55.1% knockouts, +17.0 points; 2 versus 3 libraries), repeatedly labelled descriptive, not a test, and surrounded by reasons it may be fragile (leave-one-out, unclassified transcripts, three other contrasts that do not reproduce it, controls elsewhere at 55.0% and 59.6%, cell-mix bound 9.4 points).
4. A set of voltage-clamp intercepts from one published paper that are not membrane potentials and do not separate AMPA, kainate, NMDA.
5. Grik5 mRNA is a multiple of Grik1 mRNA in these tissues and that is not a receptor hierarchy.
6. A WWOX–NETO link is a hypothesis only; dated PubMed negative.
7. No perampanel effect, and no separated kainate-receptor current, has been shown in Wwox-deficient tissue. The proposed next step is an experiment (release and postsynaptic currents at comparable bursting), ordered "within this strand".

## (b) Sentences that can be read as a claim, or as stronger than the stated limit

1. **"Prioritize a juvenile test of two potentially opposing hippocampal effects, as a research order only within this perampanel strand …"** (Evidence block). The sentence opens with an imperative and the word "Prioritize" about a named drug. The disclaimer ("ranks no drug", "no use is proposed") is in the same paragraph but comes after two long parentheses and a clause about "the decision of the linked kainate analysis, not a score", which a visitor cannot parse. A hurried reader can read "Prioritize … perampanel" as a recommendation. Not a dosing claim.
2. **"an approved antiseizure drug (PMID 35654603)"** (twice). A regulatory/availability statement with no jurisdiction; the PMID beside it reads as the source of the approval, but a paper on recombinant and mouse receptors is not an approval source. It is also unclear whether the same PMID is the source of "non-competitive AMPA-receptor antagonist".
3. **"possible suppression of postsynaptic kainate currents (reported for GluK5-containing receptors at mossy-fibre to CA3 synapses in one study; …)"** and later **"perampanel's inhibition of kainate receptors needed GluK5 as a subunit"** — "needed" is stronger than "was reported with". The first study is not named at that point and may or may not be the same PMID as the second; the visitor cannot tell.
4. **"The basis is the decision of the linked kainate analysis, not a score: a fall in net firing … would leave the presynaptic question open."** Logic unclear to a visitor: what the decision was, and why a fall in firing leaves the question open.
5. **Contrast +17.0 with its n:** the n (2 versus 3 libraries, one animal each) and "descriptive, not a test" are present twice. Wording of the three-fold limit is adequate. But "the smallest possible relabeling p-value is 0.1 one-sided" is stated beside a contrast the card calls descriptive; a visitor may read 0.1 as an observed p-value. It is the floor of a permutation test, which the sentence says, but the word "floor" or "cannot be below" is not used.
6. **"a change in the mix of cell classes alone could account for up to 9.4 of the 17.0 points, a bound from one pooled nuclear sample per arm"** — which data set the bound comes from is not named; "up to" reads as a measured result. Limits are stated but the source is invisible.
7. **"the 55.1% knockout value is close to the control means of the two other hippocampal series, 55.0% and 59.6%"** — which series, which n, which species/age are not given; "close" is a judgement without a stated tolerance.
8. **Voltage-clamp intercepts +6, −31, −36 mV, "each printed ± is about 10 to 12 mV (error type not named)":** the sentence says clearly they are not membrane potentials and are not separated by receptor type. Only one n is given (30 bursts, 5 animals for the middle value); the legend gives none for the other two — stated. Fig. 3B named. The reading "estimated reversal values of the clamped signal" is the card's own gloss; no source for the gloss visible.
9. **Amplitude/frequency sentence:** "a larger amplitude with no change in frequency against heterozygotes (against wild type the frequency does differ in the same test, on pooled events, per the linked corrections) does not show a purely postsynaptic origin." The comparator (heterozygotes) is named, but "the same test" is undefined, and this sentence contradicts the paper's own reading in an unexpected direction without saying why (an unchanged frequency is usually read as postsynaptic). "Pooled events" signals a unit problem but the visitor is not told what it means. A reader may take it as the card's finding rather than the card's caution.
10. **"Grik5 mRNA is about 14 to 41 times Grik1 …"** — correct comparison language ("ratio of group means", "an mRNA hierarchy is not a receptor hierarchy"). The ranges are wide; the statement is bounded. No claim problem.
11. **"Adult P47T … junction counts had the same sign but missed the prespecified coverage threshold"** — no threshold, no number, no sign value; "had the same sign" could be read as a weak confirmation. "prespecified" is undefined for a visitor.
12. **Opposing effects at different synapses:** the sentence names mossy-fibre to CA3 (postsynaptic kainate suppression) and CA3 to CA1 (presynaptic release) as different synapses, "neither in Wwox tissue". Adequate. "a different synapse" is stated.
13. **Dated negative (NETO):** carries query, date and corpus for PubMed (and a repeat); the STRING/IntAct negative says its queries are not recorded. Honest, but it is a negative that a visitor could read as "no link exists".
14. **"Research question At juvenile CA3 output … measure …"**: the label says "question" but the text is a protocol instruction (measure …). No dose; fine.
15. **"What would move it forward: Compare presynaptic release … at a comparable reduction of spontaneous bursting"** — no amount or schedule; "comparable reduction" is the only design statement; no dosing claim.
16. No efficacy claim was found in the sense "perampanel will help"; the closest is the "Seizure circuits" tag together with "approved antiseizure drug". The closing sentence "none of these records shows a perampanel effect … in Wwox-deficient tissue" is the right limit and sits at the end of a very long paragraph.

## (c) Every number and its apparent source (as a visitor would guess)

| Number | Apparent source (as stated on the card) |
|---|---|
| PMID 35654603 | a study of recombinant and mouse receptors (perampanel and kainate receptors; GluK5) — cited for "approved antiseizure drug" and "non-competitive AMPA antagonist" too |
| 4 of 11 Grik1 transcripts classified; 7 unclassified | transcript annotation in the mouse set behind GSE158681 |
| 38.0% → 55.1%; +17.0 points | GSE158681, P17 neuronal-deletion hippocampus, TPM-based estimate; 2 vs 3 libraries |
| +12.6 to +22.1 (leave-one-out); −1.3; +1.5 to +27.9; −1.3 to +32.6 | the card's own recomputation on the same libraries |
| 10 possible splits; 0.1 / 0.2 | arithmetic (C(5,2)) |
| −5.4 (cortex, 4 v 3), −4.4 (neural-lineage hippocampus, 2 v 2), +3.0 (global hippocampus, 3 v 2) | three other P17 series of the same type |
| 55.0%, 59.6% | control means of two other hippocampal series |
| 9.4 of 17.0 points | a pooled nuclear sample per arm (source not named on the card) |
| PMID 34634460, Fig. 3B; +6, −31, −36 mV; ± about 10 to 12 mV; 30 bursts, 5 animals | Bretón 2021 |
| P13 to P17 | the same paper's age window |
| 14 to 41 (four P17 comparisons), 20 to 33 (three P47T regions), 17 to 40 and 24 to 27 (controls); 2 to 4 animals per arm; 5 v 5 (P47T) | group-mean ratios from the RNA series (TPM for P17, CPM for P47T) |
| 0 records, 2026-12-04 and 2026-12-05 | PubMed query `WWOX AND (NETO1 OR NETO2)` |
| "Eleven further items", "five readings not entered", "one congress abstract", "section 6" | the linked corrections page |
| 29-amino-acid insert | the card's description of the GluK1c-like form (source not named) |
| 3 knockout v 2 control (myelin); 6 v 6 (kainate model) | the myelin page (linked, in Italian) |
| "no PPxY in GRIK1 to GRIK5; one PPHY in NETO1 and NETO2" | UniProt sequences |

## (d) Does it read as a whole

- **Length and structure.** The "What is still uncertain" block is one paragraph of about 5,000 characters with parentheses nested three to four deep. Every limit is present and none is clipped, but a visitor cannot find them: the central limits (descriptive, not a test; no perampanel effect shown) are buried, the last one at the very end. The same Grik1 numbers then appear again, with a different set of range statements, in the "Evidence and scientific detail" block. The card has grown by accretion; it is accurate-looking but not scannable. I would recommend splitting into short labelled items (signal / limits / other recordings / mRNA ratio / NETO hypothesis / what these records are), without changing a word of substance.
- **Terms at first use.** Defined at first use: Grik1–Grik5, P17, P47T, library, TPM (in the Evidence block, "transcript-abundance values, TPM"), S-KO, Neto, net firing, early recruitment, inhibitory recruitment, AMPA reference, GluK1c-like insert. Not defined: CA3, CA1, mossy-fibre, "neural-lineage" and "global" hippocampus, "prespecified coverage threshold", "junction counts" in the first block (defined in the second), "relabeling p-value", "pooled events", "error type", "control backgrounds".
- **Consistency between the two blocks.** The two Grik1 passages agree on 38.0, 55.1, +17.0, 4 of 11, leave-one-out +12.6 to +22.1 and −1.3. The first block says "knockout/knockouts", the second "neuronal deletion … knockouts"; harmless.
- **Link labels (as a visitor sees them):** "Kainate circuit analysis"; "Myelin-stage comparison (page in Italian)" — tells the language; "AMPA-receptor (GRIA2) flip/flop splicing: mouse result, human coverage failed" — tells the result and the failure; "Stage-resolved comparison" — does not say what is compared (stage of what, against what); "Reviewed corrections, 2026-12-04" — dated, but does not say what it corrects. "Link to this analysis" is a self-link. **"Related investigation"** is generic and lands (by its href) on `#INV-05`; I report it, I do not judge it (the target investigation is, per the assignment, the NMDA-receptor one; I have not opened it).
- **Link targets.** Five links go to files under `github.com/marinomassimo-dot/legend-development/blob/main/…` (README.md files and one markdown correction page): the visitor opens repository markdown, not a rendered "page", and whether that repository is visible to the public is not something the card says. To be checked against how every other card does it before it is called a defect.
- **Verdict on readability:** readable in sentences, not readable as a card. The substance is correctly bounded; the form hides the bounds.
