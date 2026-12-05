# ADV-548 cold-read notes (written from the six rendered cards only; no dossier, register cell, delta or ADV result about these compounds was open)

Reader stance: a clinician-scientist outside the field, reading the card as the Pages build renders it (section sha256 6c4065d1dd86..., main 0163f0d21). The card shows a tag, a title, a strand, two facts ("What the analysis found", "What would move it forward"), a permalink and a closed "Evidence and scientific detail" block with a research question and three repository links. No card shows a PMID, a species, a figure panel or a Decision box (the Decision box is on deferred-decision cards; these six are "Targeted comparison").

Whole-card observations, all six:
- C1. Every card opens with the same sentence shape "Retain as a conditional ... probe/comparator; no pediatric WWOX trial priority is assigned now" (sapropterin, metformin, anakinra, RT001; sultiame and the sialic-acid card place it first or last). A reader learns the disposition, not the finding. The finding sentences that follow are fragments of an unstated analysis.
- C2. No sentence carries an identifier a reader can follow (PMID, DOI, dataset id). Every "published", "reference", "control", "signal" refers to something a reader can only reach through three GitHub dossier links in the closed block.
- C3. Undefined terms for a non-specialist: "planning scenario", "paired matrix recovery", "P17 input", "BH2 dilution", "assigned neuronal pools", "OPC assignments", "developmental reference", "FASN control", "D1 recovery", "intact PE species", "idealized nominal isotope correction", "nominal sodium-current bath", "adult transfer scenarios", "Golgi access".
- C4. No sentence names a species or a replicate unit except "mice" (anakinra) and "NANS-deficient siblings" (sialic-acid card); the comparator is named only in the anakinra card ("their own baseline").

Per card, sentence by sentence (S1 = disposition sentence, then the finding sentences):

SAPROPTERIN
- S2 "The low hippocampal planning scenario is below the published electrochemical BH4 quantification limit": which quantity is low (tissue BH4? a planned input)? "published" what? no species. "planning scenario" is not a measurement: it reads as a model assumption presented as a finding. SUSPECT: a calculated scenario compared with a published detection limit.
- S3 "the more sensitive LC-MS/MS comparison can become limited by BH2 dilution and handling oxidation": "can become limited" is conditional, not a result; BH2 undefined.
- Forward fact: "known P17 input" - P17 is a mouse/rat postnatal day; "input" of what is unsaid.

METFORMIN
- S2 "PSENEN RNA falls in the assigned neuronal pools and rises in OPC assignments": direction claim on one gene (the gamma-secretase subunit Pen-2) in a card whose strand is energy sensing and myelin. No dataset, species, comparator (WWOX-deficient vs control?) or n. SUSPECT: referent missing, and a gene outside the card's own strand; "assigned" suggests cell-type labels assigned computationally.
- S3 "The developmental reference detects ACC1 Ser79 and the FASN control distinguishes first ensheathment from existing sheath thickness": two ownerless clauses; "reference" and "control" are not defined; ACC1 Ser79 is the AMPK site on acetyl-CoA carboxylase 1. SUSPECT: describes an assay's capability, not a finding; no source named.

ANAKINRA
- S2 "The anti-NMDAR 60% EEG signal compares treated mice with their own baseline": 60% of what quantity, in which model (anti-NMDAR encephalitis model? passive transfer?), vs. what comparator at what time; and "treated" with what? The sentence is a comparator remark on a number the card does not give. SUSPECT: number without referent.
- S3 "Early anakinra after juvenile cortical injury did not detectably reduce late spontaneous EEG events": species not named (mice by implication), "juvenile cortical injury" model unnamed; "did not detectably reduce" = a null result, so an effect size or power statement is needed (no n). SUSPECT: a null stated without bodied text of the cited source.

RT001
- S2 "Wild-type age shifts differ by intact PE species": a lipidomics statement (phosphatidylethanolamine species) whose age span, tissue and species are not stated; "wild-type" with respect to which mouse line? SUSPECT: no referent.
- S3 "Low D1 recovery can overlap blank under the idealized nominal isotope correction": D1 = singly deuterated species, presumably; "idealized nominal" signals a calculation, not a measurement. SUSPECT: a calculation presented in the findings slot.

SULTIAME
- S1 here is the first clause; S2 "A low nominal sodium-current bath might be reachable under some adult transfer scenarios": a hypothetical about a drug concentration in a bath reaching an electrophysiology-relevant range via an adult-to-child transfer scenario; "might", "some", "nominal" make it unfalsifiable as written; the quantity is unnamed (any exposure figure belongs in the dossier, not repeated). SUSPECT: model scenario, not a finding.
- S3 "Free pediatric brain concentrations and an exposure-matched WWOX response are unknown": absence statement with no search string, corpus or date. Needs "not found after:" form (Three checks, clause 3).

SIALIC-ACID CARD (free N-acetylneuraminic acid)
- S2 "A comparison across donors shows why mature ganglioside and NCAM-associated chemistry must be measured separately from GM3 and the free parent": "donors" here are sialyl-donor sugars (CMP-sialic acid?) or cell donors? ambiguous to an outsider; "shows why" is argument, not a result. SUSPECT: no referent and a reasoning sentence in the findings slot.
- S3 "The two NANS-deficient siblings' sampled plasma maxima around [micromolar figure] leave oral CNS exposure and a WWOX-specific deficit unresolved": carries a plasma figure of the compound itself, which is an exposure figure on a public card (flag to ADV under the dose-line rule; not copied here); "two siblings" = n of two; whether the figure is a baseline level, a post-supplement maximum, or from which paper is unsaid; "sampled plasma maxima" suggests post-supplement. SUSPECT: exposure figure on the card; unit/species (human, two) given, comparator not.
- Forward fact is a question, not a condition ("Does the free parent restore ..."): the only card of six whose "What would move it forward" is phrased as a question rather than "Reopen for/if". The "Evidence and scientific detail" block has no Research question paragraph (the other five have one) - a structural difference worth checking in the generator.

Length (found paragraph, characters / words): sapropterin 306/43, metformin 317/44, anakinra 277/41, RT001 233/35, sultiame 276/40, sialic-acid 377/55. Median of the six: 291.5 characters (ADV-531 median 262.5); in words 42 (sorted 35, 40, 41, 43, 44, 55). Five of six are above the ADV-531 median and only RT001 below it; prediction (v), which expected at least four below, is refuted.
