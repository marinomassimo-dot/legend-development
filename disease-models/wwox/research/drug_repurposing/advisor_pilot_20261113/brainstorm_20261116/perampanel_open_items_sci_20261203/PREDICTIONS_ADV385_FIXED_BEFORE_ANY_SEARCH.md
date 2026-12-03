# ADV-385 predictions, fixed before any retrieval (SCI, 2026-12-03)

Hypothesis level. Not medical advice. No dose, regimen, concentration or exposure figure of any drug in this folder. Written before opening any prescribing text, Europe PMC or PubMed for this assignment (the ADV-384 result was read; it is the only prior knowledge). Predictions are recalled-from-memory priors, not findings.

## Item 1. Clobazam and cannabidiol sentences, US prescribing information and EU summary of product characteristics

Two explanations for the clobazam wording that conflicted between two ADV-384 passes:
- E1a (extraction noise): the label says in one place that clobazam has no meaningful effect on perampanel clearance (population PK) and in another that perampanel has a small effect on clobazam; each pass reported one half. Predicted observable: both halves are present verbatim in the same document (US section 12.3 and/or 7; EU 4.5 and/or 5.2).
- E1b (documents differ): the US text and the EU text disagree in direction, or one is silent. Predicted observable: one document has a clobazam sentence the other lacks.
Prior: E1a 0.65, E1b 0.35.
Other predictions: cannabidiol is absent from the US interaction and clinical-pharmacology text (0.8) and from the EU 4.5 (0.7); a version date within 2023 to 2026 is printable for each; the independent reader confirms the direction on both documents (0.8) and any disagreement sits in the strength word (small, minor, not clinically relevant), not in the sign.
Counterexample that would break E1a: a sentence stating that clobazam changes perampanel exposure (either direction).

## Item 2. Non-US regulatory text and Europe PMC
- The EU text has no boxed warning but carries a psychiatric and behavioural warning in 4.4 naming aggression, hostility, anger (0.85).
- Paediatric age limits: EU partial-onset adjunctive from 4 years (0.7); primary generalised tonic-clonic adjunctive from 7 years in the EU against 12 years in the US (0.5, unsure of the EU figure); no age below 4 years authorised anywhere read (0.8).
- Europe PMC adds at most a few records absent from PubMed for the psychiatric question, mostly preprints or theses; none changes a conclusion (0.8). Counterexample: a paediatric analysis stratified by intellectual disability with a significant behavioural-event association.

## Item 3. Q5: juvenile slice or in vivo evidence that AMPAR (or NMDAR) block reduces regenerative-burst incidence
- E3a (AMPAR block abolishes or strongly reduces bursts in juvenile cortical or hippocampal preparations, because AMPAR drive supplies the depolarisation that unblocks NMDAR): 0.65.
- E3b (bursts persist under verified AMPAR block and are abolished by an NMDAR antagonist afterwards): 0.25 (the held Digby 2017 case, evoked Up states, is the known instance).
- E3c (mixed by age or area): 0.10.
Predicted observable: the nearest papers are neonatal (P0 to P10) hippocampal giant depolarising potentials and cortical spindle-burst or early network oscillations; in P7 to P21 neocortical slice, spontaneous NMDAR-dependent bursting with an AMPAR-antagonist arm is rare. Probability that a paper exists matching all of {rodent P7 to P21, neocortex, spontaneous or evoked regenerative burst, AMPAR antagonist arm with block verified, burst incidence reported}: 0.15.
Bearing: if E3a holds, the ADV-382 persistence-under-verified-block reading stays the decisive one (abolition does not discriminate AMPAR-as-source from AMPAR-as-unblocker). For the ADV-377 corrected readout (extracellular delayed amplitude at about 97 ms, layer II/III, P13 to P17), published juvenile field late components are expected to fall under AMPAR block too, so a fall in that amplitude under an AMPAR antagonist does not by itself show the late component is AMPAR-carried.
Counterexample to E3a: a juvenile neocortical preparation where AMPAR block leaves NMDAR-regenerative events intact (E3b) or raises their incidence.

## Marking rule
Each result row is marked held (already in a held file, found by PMID, DOI or author-year strings), new, or corrects (changes a held or ADV-384 statement).
