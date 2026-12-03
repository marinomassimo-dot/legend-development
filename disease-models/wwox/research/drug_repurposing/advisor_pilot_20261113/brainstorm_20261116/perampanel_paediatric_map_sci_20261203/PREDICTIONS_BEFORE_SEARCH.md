# ADV-384 predictions, fixed before any search (SCI window, 2026-12-03)

Hypothesis level. No dose, titration, schedule, concentration, exposure figure or recommendation in this file or any file of this folder. Not medical advice. Reference genotype class only; no individual-level fact.

Method label per statement: depth read = ABSTRACT / FULLTEXT_PARTIAL / FULLTEXT_COMPLETE / HELD_DOSSIER (read only) / NOT_READ.

## Question 1. Paediatric DEE literature, by syndrome and aetiology

Two explanations for what the open literature will look like.
- E1a: perampanel evidence in paediatric DEE is dominated by retrospective, open-label, adjunctive cohorts of mixed aetiology; syndrome strata (spasms, Lennox-Gastaut-type, other) exist; genetic strata are small, case-level, and aetiology-specific results are mostly absent.
- E1b: dedicated genetic-aetiology cohorts exist for a few genes (for example channel or synaptic genes) and carry aetiology-level response signals.

Predicted observable: PubMed returns few titles combining perampanel with a named gene other than as a list item; WWOX appears only as case-level reports (held: one adult case; one paediatric series listing perampanel for two children). A glutamate-receptor-gene (GRIN, GRIA, GRIK) cohort that reports perampanel as its own stratum would be a counterexample to E1a and favour E1b. Expectation: none large; at most case reports.

## Question 2. Adverse-effect signal by age

- E2a: irritability, aggression and other behavioural events are the leading class and are more frequent where developmental delay is present, because background neuropsychiatric load in DEE adds to a drug effect.
- E2b: the behavioural signal is mostly a drug effect independent of baseline development.

Predicted observable: cohorts stratified by intellectual disability or developmental delay report higher behavioural events in the delayed stratum; younger children report somnolence and irritability more than falls or dizziness, which are expected to be commoner in adolescents and adults. Counterexample to E2a: a stratified cohort with no difference by developmental status.

## Question 3. Pharmacokinetic and interaction facts (qualitative)

- Strong enzyme-inducing co-medication (carbamazepine, oxcarbazepine, phenytoin) lowers perampanel exposure materially; expected to be reproduced in paediatric pharmacokinetic data.
- Clobazam: no clinically important effect on perampanel exposure expected; the label-level statement is expected to be null or small; perampanel is not expected to change clobazam metabolism much.
- Cannabidiol: an inhibitor of the CYP3A4/CYP2C19 pathways with a weak expected effect on perampanel exposure; direction, if any, a modest rise; evidence expected thin or absent for perampanel specifically.
- Valproate, levetiracetam: no clinically important change.
Counterexample: a paediatric study showing a clear clobazam-driven or cannabidiol-driven shift in perampanel exposure.

## Question 4. Target engagement in juvenile brain

- E4a: no AMPAR occupancy measure exists in children or juvenile animals for perampanel; only efficacy readouts in immature rodents.
- E4b: a human PET tracer for AMPARs has been used with perampanel (adult).
Predicted observable: adult human or adult rodent occupancy may exist (E4b), none in juveniles; juvenile-rodent efficacy exists in a few seizure models. A juvenile occupancy paper would be a counterexample to E4a.

## Question 5. Comparison with the held AMPA comparison (ampa_comparison_it41_20261109) and the update of 2026-11-26

Expected: the held comparison's pocket-sharing, kainate behaviour and surmountability statements stand; items new since 2026-11-09 are mostly clinical or structural, not preparation-level block measurements; no paper measures the fast-EPSC block fraction of perampanel in a Wwox-class slice.
Counterexample: a paper reporting perampanel block of an NMDAR-regenerative burst in juvenile cortex with verified AMPA block.

## Held facts carried (read only, labelled)
HELD_DOSSIER: perampanel_20261122/clinical_mechanistic_update_20261126.md (Zeng, Matsuura, Nissenkorn, Miao, Kim, Fogarasi, Meador rows, at the depth stated there); ampa_comparison_it41_20261109 README; continuous_compounds/clobazam and cannabidiol dossiers (read only).
