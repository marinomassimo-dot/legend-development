# ADV-477 Part A — the three rendered cards read blind (ganaxolone, tideglusib, lithium)

Written 2026-12-04 BEFORE any register row, `reviewed_delta` note, ADV-466 table or primary record was opened.
This file is frozen as written: Part B (in `../ADV-477_result.md`) compares against it and may not edit it.

## What had been seen before this was written (stated exactly)

- The assignment text `ADV-477.md` in full (it says that ADV-474 found no wrong number and five missing-qualifier repairs on the
  perampanel card, and that the ADV-466 set carries "the densest numbers" on these three; that is my only prior).
- The roadmap Standing-method bullets (external contributions; three checks before writing not held).
- The page, built locally from landed main `73464405b` (`repurposing_view.py package --pages-out`, English only, 42 files; the
  Pages publication has `PUBLIC_LANGS = ("en",)`), and the three cards extracted by regex from `index.html`
  (`ca-card` articles, tags stripped, link targets kept as `[->target]`; extraction script kept outside the repo).
- The section preamble of the page ("Compound Analyses", ending "Research use only. Not medical advice.").
- The code of `ADV-464/section_check.py` (code only) and the file *names* in the `ADV-464` folder.
- NOT seen: `ADV-474_result.md`, any `ADV-466` file, any `reviewed_delta_20261204.md`, any register row, any primary paper,
  `ADV-475`/`ADV-476` assignments or results, the ADV-407 worktree.
- One slip to declare: the extraction printed the rendered text to my screen before I wrote the predictions below, so the
  predictions are *after sight of the cards but before any source*. They are therefore weaker evidence of calibration than a
  prediction written before the text.

## Predictions (fixed before Part B)

Two explanations for the density of numbers and caveats on these cards:

- **H-gap**: the cards repeat the perampanel pattern: numbers and comparisons are correct but sentences omit one of
  species / replicate unit / source / panel / denominator, so a visitor cannot tell what a number is.
  Predicted observable: at least one numeral or comparison per numeric card whose sentence lacks one of those labels.
- **H-clean**: producer-side checks (section hash, gate, card count) were enough; every number carries its labels.
  Predicted observable: each numeral's sentence names species, replicate unit and source.
  Counterexample that would kill H-gap for a card: that card's every number labelled in its own sentence.

Predictions:

1. Cards with at least one missing-qualifier REPAIR: **3 of 3** (confidence moderate; lithium is the one most likely to be clean
   because it carries no measured value).
2. Whether any number fails against its primary record: **at least one does, probability about one half**. Most likely
   candidates in order: the derived ratio set on the tideglusib card (denominator: the card says ratio to total GSK3B, while its
   collapsed text says the paper prints ratios to actin; ratio of a single lane), then the observed resting potential on the
   ganaxolone card (two decimals, no species, cell type or n).
3. A dosing figure next to a drug name: **none** (the regex over the rendered text found no mg, concentration or dose unit).

## Card 1 — Ganaxolone ("Targeted comparison", strand "Seizure circuits", role "Comparator for tonic inhibition")

(a) **What a visitor learns.** Ganaxolone is a comparator for increasing tonic (extrasynaptic) inhibitory current in the
seizure circuit of a WWOX-deficient system, and the open question is whether more tonic current helps given the native chloride
gradient. What is uncertain: circulating steroid levels do not show the direction of neural inhibition or who may respond; the
published recordings used a high-chloride pipette solution so they do not measure the native gradient; a model's leak reversal
differs from an observed knockout resting potential; a shunt control is "zero by construction". Next step: measure native GABA
reversal against spike threshold and tonic current in the same cells; in silico, test burst/interval/new event against a
continuous train "before ranking ganaxolone against a Kv3 probe". Collapsed text: retain it as a symptomatic antiseizure research
comparator; plasma and hippocampal changes can oppose each other; reopen if a measured WWOX neural mixture impairs inhibition and
physiological add-back corrects it.

(b) **Can any sentence be read as an efficacy, availability, recommendation or dosing claim?**
- *Efficacy:* "symptomatic antiseizure" (collapsed text) names the compound's class without saying that nothing shows seizure
  reduction in any WWOX system; a reader can take it as "ganaxolone is an antiseizure drug for this condition". The "Why it
  matters" sentence is a question ("can ask whether ... helps"), which is safe. No qualifier on the card states that no WWOX
  patient or animal efficacy is held.
- *Recommendation:* "Retain as ..." is internal decision language; to a visitor it reads as an instruction to keep something.
  "before ranking ganaxolone against a Kv3 probe" implies a ranking of candidates, which a visitor can read as a preference list.
- *Availability:* none. *Dosing:* none.

(c) **Every number, with the source it appears to rest on.**
| Number on the card | What a visitor is told | Appears to rest on | Labels missing in the sentence |
|---|---|---|---|
| −60 mV | "the model's leak reversal" | an in-repo model (not the paper) | which model, which cell type |
| −73.62 mV | "the observed knockout resting potential" | one published recording of a knockout, unnamed | species, cell type, n, mean or single cell, source, panel; two decimals suggest a table value |
| C19 | steroid carbon number in "C19 substrate-to-product substitution" | steroid chemistry, not a measurement | undefined jargon |
| Kv3 | a channel family named as a "probe" | not stated | undefined |
Words that are not numbers but behave like them and have no antecedent: "the model" (no model introduced), "the affected
circuit", "the affected population", "native chloride gradient".

## Card 2 — Tideglusib ("Targeted comparison", strand "Developmental signalling", role "Conditional tool for GSK3 activity")

(a) **What a visitor learns.** Tideglusib is a GSK3 inhibitor treated as a conditional tool, to be compared with other inhibitors
so that GSK3 engagement can be separated from a compound- or exposure-driven result. Uncertain: engagement depends on incubation;
the direction of basal GSK3 activity in the relevant WWOX system is unresolved. One published blot (Cheng 2020 Fig. 7c, mouse
brain, one lane per genotype and region) gives a derived pSer9-to-total-GSK3B ratio, knockout over wild type, of 0.44 cerebellum,
0.49 hippocampus, 0.54 cortex; derived rather than printed, no between-animal variability, no catalytic readout. The primary
tideglusib study also characterises NatA as a target. Next: establish direction of basal activity, then compare time-resolved
engagement and function at measured free exposure. Collapsed text (about 4,000 characters, one paragraph): retain as an
exposure-conditional nonselective research tool and defer paediatric trial priority; an adult mouse study found no acute EEG
improvement and more delayed injury after local exposure; a long chain of audit notes about lithium, Fig 7c, Fig 7d, Wang 2012,
a proposed same-animal phospho-substrate panel, a "research slot" above and below unnamed items, and "Clinical position unchanged".

(b) **Claims.**
- *Efficacy:* the collapsed "no acute EEG improvement and more delayed injury after local exposure" is a negative efficacy/safety
  statement about one adult mouse study, with no citation, species strain, route or "local" defined; it can be read as a finding
  about the drug in general.
- *Recommendation:* "defer pediatric WWOX trial priority" and "Clinical position unchanged" read as statements about a clinical
  programme that a visitor does not know exists; "Retain as ... research tool" as above. "Research slot above the GABA, energy and
  lipid follow-ups and below the two leaders" is internal ranking language with unnamed "leaders".
- *Availability:* none. *Dosing:* "at measured free exposure" and "exposure-conditional" are exposure statements without a figure;
  "group sizes and dosing" is a mention of dosing in another paper, no figure.

(c) **Every number, with the source it appears to rest on.**
| Number | What a visitor is told | Appears to rest on | Labels missing |
|---|---|---|---|
| 0.44 / 0.49 / 0.54 | knockout over wild type, derived pSer9 to *total GSK3B* ratio, cerebellum / hippocampus / cortex | Cheng 2020 Fig. 7c (mouse brain, one lane per genotype and region) | the collapsed text says the figure prints pSer9 to *actin* ratios, so the card's "to total GSK3B" and the figure's printed denominator differ; how a total-GSK3B ratio was derived is not said; the age (the collapsed text says P20 vs P14 are in conflict) is absent from the card; "knockout" of what allele; replicate unit named only as "one lane" |
| "four independent experiments" (collapsed) | the source of the blot | same figure | a visitor cannot square "one lane per genotype" with "four independent experiments" |
| 121 files in 37 studies (collapsed) | a held-table search of 2026-11-24 | an internal search | what corpus, and that the negative is date-bound (it is dated) |
| P14, P20 (collapsed) | postnatal days | Cheng 2020 | unexplained abbreviation |
| PMIDs 32000863 and 22193544 (collapsed) | Cheng 2020 and Wang 2012 | PubMed | none to check by eye |
| S396/S404, S33/S37, T514, S641, Ser9 | phosphosite residue numbers, not measurements | the cited papers | the Ser9 site and the "S33/S37, T514, S641" proposals are different proteins, undefined |
| Figure panels 7b, 7c, 7d | which panel carries which arm | Cheng 2020 | Fig 7c is used for the 0.44-0.54 ratios and is said to be the "one published blot" |
Internal identifiers a public visitor sees without a gloss: "ADV-322", "IT44 source check", "DisMech", "NatA", "PTZ".

## Card 3 — Lithium ("Targeted comparison", strand "Developmental signalling", role "Compound with an acute Wwox model comparison")

(a) **What a visitor learns.** Published seizure curves (Cheng 2020 Fig 7d) are a starting point for comparing acute effects of
lithium with ethosuximide and for seeing how much depends on the readout. Acute challenge results do not establish developmental
benefit or GSK3 as the causal target. Lithium also lowers the "stage" in +/+ and +/- mice in the same figure, so the effect is not
shown to be WWOX-specific; the conditional GSK3 comparison with tideglusib is "recorded in the tideglusib entry above". A
Tau-site overlap with WWOX is at least pSer396 in two experiments (Wang 2012 Fig. 1d in SH-SY5Y cells, Fig. 4b recombinant); a
causal link to GSK3B in the loss arm, a signal in WWOX-null cortical neurons, and correction by lithium are not shown; Thr231 is
not a universal negative control. Next: use the curve audit for an interpretable comparison with an independent measure of
engagement; "keep lithium a postmitotic probe" (test whether it improves the late response in already active connections).

(b) **Claims.**
- *Efficacy:* "Lithium also lowers the stage in +/+ and +/- mice" is a plain efficacy statement in mice with no challenge, age,
  n, route or "stage" scale; it is qualified by "not shown to be WWOX-specific" but nothing says that this is an animal result
  and that no human WWOX result is held. "Acute Wwox model comparison" in the role line is the only mouse cue on top.
- *Recommendation:* "Keep lithium a postmitotic probe" is an imperative that a visitor can read as an instruction;
  "Use the curve audit to choose ..." likewise (research planning language).
- *Availability:* none stated. *Dosing:* none.

(c) **Every number, with the source it appears to rest on.** None is a measured value. Numerals present: "+/+ and +/-"
(genotypes), "Fig 7d", "Fig. 1d", "Fig. 4b" (panels), "2026-12-04" in a link label, "pSer396", "Thr231" (residues). Rests on Cheng
2020 and Wang 2012 (author and year only; no PMID on this card). No dosing figure.

Rendering observations a visitor meets, independent of any source:
- "the tideglusib entry above": the page's DOM order puts lithium (card 76 of 241) *before* tideglusib (card 138 of 241), both in
  the "Targeted comparison" group, which the page says is alphabetical; the entry is below, not above (extracted from the built
  page, no source).
- "Ethosuximide" is capitalised in mid-sentence; "stage", "NatA", "PTZ", "Kv3", "DisMech", "ADV-322", "IT44" are unexplained.
- The lithium evidence panel is a bare list of two links (no text), while tideglusib's holds one paragraph of about 4,000
  characters; a visitor opening the collapsed detail finds very different depths.

## Part A summary table (for the later comparison)

| Card | Own label-gap candidates (blind) | Number to test first |
|---|---|---|
| Ganaxolone | −73.62 mV with no species, cell type, n or source; "the model" with no antecedent; "symptomatic antiseizure" unqualified | −73.62 mV; −60 mV |
| Tideglusib | denominator "total GSK3B" vs "actin"; "one lane" vs "four independent experiments"; "no acute EEG improvement ... after local exposure" uncited; "defer pediatric trial priority", "Clinical position unchanged"; internal codes | 0.44 / 0.49 / 0.54 |
| Lithium | "lowers the stage" with no scale, challenge, age or n; "above" is wrong; "Keep lithium a postmitotic probe"; empty evidence panel | the Fig 7d "lowers the stage" claim and its genotypes |
