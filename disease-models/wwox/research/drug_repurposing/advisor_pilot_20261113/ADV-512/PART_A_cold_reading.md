# ADV-512 · Part A · cold reading of the three cards (written 2026-12-05 before any comparison)

**What I had seen before writing this part.** The assignment text ADV-512.md (it names the three
lead sentences, the lactate result, the narrowed 2026-10-26 negative, "higher nominal level",
"sponsor slide, unverified" and says two linked dossiers print drug-level unit tokens). The three
cards as rendered in the local Pages build (commit 8c8668468, section hash 22b15400ec10b411…,
242 cards): visible text plus the raw HTML of each `<article>` (no `title`, `data-` or hidden
text; the only attributes are the permalink class and its aria-label). The standing-method
bullets of the roadmap and the build/scan outputs (section_check, dose_scan). **Not opened before
this part:** ADV-505_result.md, ADV-509_result.md, any reviewed_delta (a mechanical `grep -o`
count of unit tokens was run on the two deltas of each card and on the other linked files; no
line of any linked file was read), any register row, any source. No drug-level figure of a
linked file is copied below: files and counts only.

The cards are shown to a visitor in two layers: a lead (the tag, the title, a one-line strand
for fingolimod and stiripentol only, "What the analysis found", "What would move it forward",
a permalink) and a collapsed "Evidence and scientific detail" that repeats the lead sentences
verbatim and then continues in one unbroken paragraph of about 3.4k characters (fingolimod,
stiripentol) or 2.9k (relutrigine), followed by a "Research question" line (fingolimod and
stiripentol only) and the file links.

## (a) What a visitor learns

- **Fingolimod.** Kept as a conditional comparator. The closest developmental study was in
  healthy newborn mice, not a WWOX preparation: a spinal-cord myelin-plus-axon marker share at
  postnatal day 14 was about 3 to 4 percentage points higher with fingolimod than with vehicle,
  the authors report no obvious increase, and it was larger with transplanted stem cells.
  WWOX activation and export are hypotheses. To reopen: replicated first-sheath and conduction
  correction at measured local levels of the active metabolite. Detail: five non-WWOX additions
  (Rett/CDKL5 culture morphology, TrkB signalling in cells, an Alzheimer-model LTP result, a
  six-patient Rett series with no change, a peptide result in post-status-epilepticus mice);
  "a trophic route is not established".
- **Stiripentol.** Parked. A monotherapy effect on the heat-seizure threshold in young Scn1a
  mutant mice is plausible, not established (n and reconstruction limits given); an independent
  laboratory saw protection only above the human reference range. In WWOX-knockout hippocampus a
  GABA-receptor-subunit transcript ratio goes up in bulk and down in two nuclear pools. Reopen
  needs a within-stage WWOX functional response at measured free exposure. Detail: one primary
  brain-lactate measurement exists (5 APP/PS1 mice, no vehicle arm, a fall of about 60%), the
  2026-10-26 negative is narrowed, lactate-lowering is not by itself a network benefit, the LDHA/LDHB
  transcript ratio is unstable.
- **Relutrigine.** Kept as a conditional persistent-current comparator, trial priority deferred.
  In human NaV1.6 in HEK-293 cells the preference for blocking persistent over peak current falls
  from about 60-fold at rest to about two-fold under repeated stimulation or in the inactivated
  state: a laboratory potency ratio, not a margin. Detail: sponsor slides not checked (HTTP 403,
  route stopped, rows not used); a peer-reviewed NaV1.2 variant table; two arithmetic
  illustrations; a phase 3 DEE trial that does not name WWOX.

## (b) Sentences that can be read as a claim stronger than the limit, or as efficacy / availability / recommendation / dosing

No dosing, regimen, concentration or exposure figure appears in any of the three cards (units seen: %, fold, mV, minutes, months, days of age; dose_scan: 0 unreviewed hits). Findings, each marked with a cold severity (HIGH = a plausible reading overstates; MED = needs a fix; LOW = polish):

| id | card | exact sentence or fragment | why it can over-read | cold fix proposed |
|---|---|---|---|---|
| A-1 | stiripentol, lead | "Parked for pediatric WWOX trial priority." | Two readings: set aside from trial priority, or kept in reserve for a pediatric WWOX trial. A family reader can take the second. (Relutrigine's "defer pediatric WWOX trial priority" is imperative and reads as advice to a trial body.) | "No pediatric WWOX trial priority is assigned to stiripentol now (parked)." / "No pediatric WWOX trial priority is assigned to relutrigine now." Check first whether this is a house vocabulary across the page (Part B). MED |
| A-2 | stiripentol, detail | "the lactate part of that note is superseded and the LDH-activity part stands" beside "two second-hand reports of brain LDH change remain unread at source" | The negative that "stands" is the one two unread reports may contradict; "stands" is stronger than "not excluded". | "the LDH-activity part is unchanged so far, and two second-hand reports of a brain LDH change have not yet been traced to a primary measurement." MED |
| A-3 | stiripentol, detail | "interstitial lactate fell by about 60% and Abeta40 by about 50% against each animal's own 24-hour baseline, with no concurrent vehicle arm" | Claim first, limit after; "fell" after the drug reads as an effect although the missing vehicle arm means a time or procedure effect is not excluded. The limits are present and complete. | Put the limit first: "with no vehicle arm, so a change over time cannot be separated from a drug effect, interstitial lactate was about 60% below each animal's own 24-hour baseline and Abeta40 about 50% below". LOW to MED |
| A-4 | stiripentol, lead | "A monotherapy effect on the heat-seizure threshold is plausible, not established" | Direction not stated (raise or lower); "plausible" is an evaluation. Limits are present. | name the direction of the reported change. LOW |
| A-5 | stiripentol, lead and detail | Gabra3/Gabra1 and LDHA/LDHB sentences | The card never says why these transcripts bear on stiripentol (no mechanism sentence); a visitor cannot tell what the observation is for. | one sentence stating the hypothesis each measurement tests. MED (whole-card readability) |
| A-6 | fingolimod, lead | "about 3 to 4 percentage points higher with fingolimod alone than with vehicle (…), and the authors report no obvious increase; the contrast was larger when transplanted neural stem cells were also given" | "higher" carries no statement of whether the difference is distinguishable from zero; "the contrast" is undefined (against which arm?). Both readings of the data are kept, which is right, but the visitor is not told which is the authors' and which ours. | "…about 3 to 4 percentage points higher on our reading of their figure and text; the authors describe no obvious increase and the card has no significance test; with stem cells added the difference from vehicle was larger." (check against source in Part B). MED |
| A-7 | fingolimod, detail | "In male APP/PS1 mice treated from 5 to 6 months, late long-term potentiation … 107.6% … 135.9% … gliosis and amyloid also fell" | Efficacy-shaped result in an Alzheimer model; limits are given (non-WWOX, slices from three animals, trophic route not established). Ambiguity: "treated from 5 to 6 months" (start age or duration?). "a preprint reports the same direction" does not say of which readout. | state start age and duration separately; name the readout the preprint agrees on. LOW |
| A-8 | fingolimod, detail | "so raising that coupling is a candidate concern in that post-injury state" | A safety inference built on a blocking peptide: blocking a pathway reducing epilepsy does not show that activating it increases epilepsy, and the activation result is from cells and cultured neurons. It is hedged ("candidate concern", "untested") but is the one safety-flavoured sentence on any of the cards. | "an uncoupling peptide inhibited later epilepsy … (abstract depth); this does not show that the drug's raising of the coupling in cells would promote epilepsy, and that has not been tested." LOW to MED |
| A-9 | fingolimod, research question and lead | "At verified active phosphate exposure", "WWOX activation and export remain hypotheses", "S1P", "first-sheath" | Undefined: "active phosphate" (the lead says "active phosphorylated metabolite"); "export" of what; S1P never expanded; "first-sheath" used in the strand before its definition in the reopen line. | align to "active phosphorylated metabolite"; expand S1P once; say what is exported. LOW |
| A-10 | relutrigine, detail | "the measured 5.63 mV resting-potential difference between neuron-specific Wwox-knockout and control …" | The sign is not given (which group is more depolarised) although the result depends on it; "resting potential" collides with "block at rest" (a channel state) in the lead. | give the sign and say "membrane resting potential" vs "channel resting state". MED |
| A-11 | relutrigine, detail | "late-to-peak ratio", "late current", "persistent current" | Three names for one quantity, undefined for a visitor. | one definition, one name. LOW |
| A-12 | relutrigine, detail | "An independent peer-reviewed table for the F1651C sodium-channel variant (human NaV1.2 …)" | The card does not say why a NaV1.2 variant table matters to relutrigine or WWOX; the visitor cannot tell what it supports; the sentence rests only on "not on a sponsor slide". | one sentence naming the claim that this table supports. MED |
| A-13 | relutrigine, detail | trial sentence (NCT07010471, "ages 2 to 65 years", "active, not recruiting", "does not contain WWOX") | It is silent on eligibility: a reader may infer that a person with WWOX-related DEE could or could not join. The status is dated and the WWOX negative is dated, which is right. | add "this card makes no statement about who can take part". MED |
| A-14 | all three | no card names a paper (no PMID, DOI, first author or year) | Every number is traceable only through the repository dossiers; a visitor cannot check any of them from the card. This is the stated design (cards summarise) but the cost is stated here. | not a card fix; a one-line note on the page that sources are in the linked files, if absent. LOW |

## (c) Every number on the cards and its apparent source (source as the visitor can infer it; none is cited on any card)

**Fingolimod.** about 3 to 4 percentage points, 2.8 (means read from a figure), about 4 (authors' text percentages), postnatal day 14, five litters per arm: one developmental study in healthy newborn mice (spinal cord; replicate unit litter). 76% and 45% of the vehicle deficit closed: Mecp2-null and Cdkl5-null cultured mouse cortical neurons, neurite intersections (a derived share, wild-type treatment change subtracted; replicate unit not given). 30 minutes, "highest of three tested levels": mouse N2A cells and rat embryonic cortical neurons (unit not given). 107.6%, 135.9%, 133.4%, 116.8% of baseline, 8 slices from three animals per group, treatment from 5 to 6 months: male APP/PS1 and wild-type mice, hippocampal slices (unit slice, pseudoreplicated, stated). 7 months / 9 months: a preprint. "six-girl": one open-label Rett series (human). 

**Stiripentol.** six mice per age group: Scn1a mutant mice, heat-seizure threshold, "reconstructed from rounded published numbers"; one pool per genotype: WWOX-knockout mouse hippocampus nuclear pools. 11 records, six tumour papers: PubMed search of 2026-12-05 (query described in words). 5 male 3-month-old mice, about 60%, about 50%, 24-hour baseline: APP/PS1 microdialysis paper (published online 2026-04-25). 2026-10-26: an internal search note. 13 slices from 5 animals and 11 slices from 2 animals: rat organotypic hippocampal slice cultures, MCT1/2 block. LDHA/LDHB log2 ratio, libraries 4 v 2 (human organoids), 3 v 2 (mouse hippocampus), 3 v 4 (mouse cortex): bulk RNA from WWOX-knockout versus control (public datasets, unnamed on the card).

**Relutrigine.** about 60-fold and about two-fold: human NaV1.6 in HEK-293, toxin-induced persistent current (a ratio of potencies; no concentration printed). 4.86% and 1.06% of peak, 12.8 mV shift: a peer-reviewed F1651C table, human NaV1.2 adult isoform in CHO cells. 20% lower peak and 1.25-fold: an illustrative arithmetic (1/0.8 = 1.25, checks). 5.63 mV: neuron-specific Wwox-knockout vs control cortical pyramidal neurons, P13 to 17, applied to published inactivation curves of wild-type hippocampal pyramidal neurons from Dravet-model littermates (P14 to 15 and 21 to 24, room temperature); results about 5% and 13% (relative), about 1% and 4% with a resting potential assumed 10 mV more negative (derived by the laboratory, not measured; the mapping of 5% and 13% to the two ages is by order only). NCT07010471: phase 3 placebo-controlled, ages 2 to 65 years, 16 weeks, last updated 2026-08-04, completion estimated 2026-12: ClinicalTrials.gov record, checked 2026-12-05. HTTP 403, 2026-12-05: SEC filing and sponsor site.

## (d) Does each card read as a whole

- **Order of limit and claim.** Good in the three leads: the preparation (healthy newborn mice; mouse; HEK-293 cells) and the limit ("not a safety or therapeutic margin"; "plausible, not established"; "not in a WWOX preparation") come before or in the same clause as the number. Weak spots: A-3 and A-6.
- **Length.** The lead layer is short (about 600 to 900 characters). The collapsed detail repeats the lead verbatim, then one unbroken paragraph of 2.9 to 3.4k characters with no sub-structure; five or six findings run together and the "so" connectors (A-2, "so a lactate fall is not by itself a network benefit") join findings from different species without saying so.
- **Undefined terms.** S1P, first-sheath (strand), active phosphate, export, Gabra3/Gabra1 and LDHA/LDHB relevance, MCT, persistent / late / peak current, "block at rest" vs resting potential, F1651C, "human reference range".
- **Structure differences.** The relutrigine card has no strand line and no Research question line; the other two do. The research-question lines are the only place the comedication (clobazam, norclobazam) is mentioned on the stiripentol card.
- **Clipped limits / raw enums.** None found: no ellipsis, no clipped sentence, no raw enum (the tags read "Targeted comparison", "Follow-up deferred"). The last sentence of the fingolimod and stiripentol detail, "The comparison and reopen condition are left for a later decision.", is the only sentence on those cards that tells the visitor nothing.
- **Link labels.** "Disposition and replay", "Dossier and replay", "Full dossier", "Model comparison and controls", "Reviewed additions of 2026-12-05": none says it opens a Markdown file in the repository, on the moving `main` branch, outside the package.

## (e) Links, what each opens, and the drug-level-token classification (classified, not judged)

All three cards carry the in-page permalink "Link to this analysis" (package page, `#analysis-<drug>`). The other links are GitHub blob URLs `https://github.com/marinomassimo-dot/legend-development/blob/main/disease-models/wwox/research/drug_repurposing/continuous_compounds/<drug>/<file>.md` (repository files on the moving `main`; none is an external third-party page). I did not test whether these URLs resolve for a visitor (no outside contact); the six target files exist in the tree. Unit-token counts below are a mechanical regex count of a number followed by mg, mg/kg, µM, nM, ng/mL, µg/mL, ng/g and similar; they say a token is printed, not that it is an exposure or a dose (a potency or assay value would also count; Part B classifies).

| card | link label | opens | unit tokens (count; unit types only) |
|---|---|---|---|
| fingolimod | Disposition and replay | repository file `fingolimod/development_and_disposition_20261127.md` | 7 (three nanomolar-class, three ng-per-mL-class, one ng-per-g-class) |
| fingolimod | Reviewed additions of 2026-12-05 | repository file `fingolimod/reviewed_delta_20261205.md` | 0 |
| stiripentol | Full dossier | repository file `stiripentol/README.md` | 4 (two nanomolar-class, two micromolar-class) |
| stiripentol | Model comparison and controls | repository file `stiripentol/model_comparison.md` | 5 (two ng-per-mL-class, three micromolar-class) |
| stiripentol | Reviewed additions of 2026-12-05 | repository file `stiripentol/reviewed_delta_20261205.md` | 0 |
| relutrigine | Dossier and replay | repository file `relutrigine/state_selectivity_and_disposition_20261127.md` | 15 (thirteen nanomolar-class, two ng-per-mL-class) |
| relutrigine | Reviewed additions of 2026-12-05 | repository file `relutrigine/reviewed_delta_20261205.md` | 0 |

Note for ADV: the assignment named two dossiers; the mechanical count finds four linked files with tokens (the two named plus both stiripentol files). The cards themselves print none.

## Cold predictions revisited (not yet compared with anything)

Cards with at least one cold REPAIR candidate of severity MED or higher: all three (fingolimod A-6, stiripentol A-1/A-2/A-5, relutrigine A-10/A-12/A-13). Prediction 1 (two of three) is therefore already too low on a cold reading; whether any of these survive the source comparison is Part B.
