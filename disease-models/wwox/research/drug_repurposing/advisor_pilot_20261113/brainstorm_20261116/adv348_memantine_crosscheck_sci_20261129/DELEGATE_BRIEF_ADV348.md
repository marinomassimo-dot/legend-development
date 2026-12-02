# Delegate brief ADV-348: four scientific points on memantine, checked against primary sources and against what LEGEND holds (hypothesis level; not medical advice)

Model: sonnet. Effort: high (stated here; the Agent tool has no effort parameter). One bounded task, no spend, no outside contact, read-only toward the repository.
Write ONE file: /home/desktop/.claude/jobs/b2f62ba4/tmp/adv348/TABLE_ADV348_DELEGATE.md . Reply with that path and at most 150 words.

Repository root for reading: /home/desktop/legend-development/.claude/worktrees/sci_bo_20261129 . Held full texts (read only): /home/desktop/legend-development/files/fulltext/ .

## Hard limits
- NEVER search or open files/adv174* or files/adv175* (sealed); never open files/coordination/ ; do not open PMID 42422765; never quote anything about a named individual.
- Copy NO dose, regimen, schedule, or plasma/brain/bath concentration number from any source (write "exposure number present, not copied"). Ages of animals, n, species, replicate unit, percentages of outcome and p values ARE wanted.
- A 403, captcha or challenge page is a result: record it and move to another source; never retry or work around it. Never send any e-mail address to a service.
- If a safety classifier or safeguard refuses something, record that it was refused and stop that line; do not rephrase or retry.
- A negative ("none found") carries date, exact query string and corpus.
- Before writing "not held", resolve PMID, DOI and PMC id and check: python3 framework/scripts/fulltext_receipts.py status --pmid <PMID>
- Beside every number: species and replicate unit (animals, slices, cells, wells, patients).
- For every source state read depth (abstract only / partial full text with sections / full text) and the route.

## The four points (my own wording; test each, and hunt actively for COUNTEREXAMPLES)

P-c. Burst INITIATION versus plateau. Claim: an NMDA open-channel blocker such as memantine may change whether a network burst STARTS (rate/probability of onset), not only how large or long its depolarised plateau is. Find direct measurements: memantine (or, labelled as a different agent, other open-channel blockers) on burst or ictal-like event frequency versus duration in slices, cultures or in vivo, in immature tissue preferably; NMDA-receptor role in initiation of epileptiform bursts. Say which of frequency, duration, amplitude moved. Then say what the two held analyses do and do not cover: disease-models/wwox/research/drug_repurposing/memantine_burst_kinetics_20261123/ and memantine_magnesium_20261123/ ; and what the held Wwox slice paper (PMID 34634460, d-APV result) shows about initiation versus duration (read the held copy).

P-d. Two DIFFERENT claims that must not be merged. d1: NMDA-receptor blockade protects oligodendrocytes or their progenitors from excitotoxic / hypoxic-ischaemic injury. d2: NMDA-receptor blockade restores or improves PRIMARY maturation/differentiation of oligodendrocyte progenitors when there is no excitotoxic injury (or in a genetic hypomyelination). For each: best primary evidence for memantine specifically, evidence in the OPPOSITE direction (e.g. NMDA signalling supporting differentiation or myelination, blockers delaying it, chronic developmental exposure), age and preparation. Include what LEGEND holds: memantine_oligodendroglial_fuel_20261123/ and anything else (grep the claim registry and drug_repurposing for memantine with oligodendro/OPC/myelin). Has either claim been tested in any Wwox-deficient system?

P-e. Safety of NMDA-receptor blockade during neurodevelopment. The classic finding is apoptotic neurodegeneration after NMDA blockade in the developing rat (PMID 9872743, LEGEND holds abstract only; read the full text only if openly available). Is there evidence for MEMANTINE specifically in neonatal/juvenile animals (apoptosis yes/no, behaviour, myelin), including any counterexample where memantine at neuroprotective exposure did not cause it (do not copy exposure numbers, but say whether the harmful exposure condition differed in size from the protective one) ? Juvenile toxicology in drug labels or regulatory reviews if openly readable (DailyMed label held under files/fulltext may be searched). What does LEGEND already record (grep drug_repurposing for Ikonomidou, neuroapoptosis, memantine harms; folders advisor_pilot_20261113/brainstorm_20261116/it_ketamine_lanes_20261117/p4_harms, harm_against_phenotype_adv079_*, neurotox_ledger_adv118_*)?

P-f. Is there ENDOGENOUS excitotoxicity in WWOX-deficient models, meaning measured glutamate excess, impaired glutamate clearance (EAAT/GLT-1), raised NMDA-receptor current or calcium load, or neuronal death shown to depend on glutamate receptors? Check the Wwox-null mouse, lde/lde rat, neuron-specific knockouts, human organoids / iPSC neurons, and patient data (MR spectroscopy glutamate). Distinguish: hyperexcitability or bursting; neuronal death; death shown excitotoxic. Search PubMed with dated queries and grep the claim registry (disease-models/wwox/registries/claim_registry_current.md ; do not read it whole) and drug_repurposing for glutamate, excitotox, EAAT, Slc1a2, apoptosis.

## Output form
One table (point | source with PMID/DOI/PMC id, read depth | what it measured, short quote | species, unit, n | supports / contradicts / narrows / absent / unverifiable | strength: direct Wwox, transfer, inference | already in LEGEND? path or "new").
Then for every contradicted or narrowed claim: two explanations, one predicted observable that separates them, one counterexample.
Then a dated search log (query, corpus, hits).
Recompute any ratio or proportion you print.
