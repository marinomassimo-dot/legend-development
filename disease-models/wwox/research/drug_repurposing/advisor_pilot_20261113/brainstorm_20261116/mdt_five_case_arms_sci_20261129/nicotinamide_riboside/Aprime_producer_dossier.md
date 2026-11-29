# Decision dossier: nicotinamide riboside (NR) in WWOX developmental and epileptic encephalopathy

Hypothesis level. Reference genotype class only (WWOX developmental and epileptic encephalopathy, DEE: early-onset epilepsy with developmental delay, caused by loss of the WWOX gene). No dose, schedule or recommendation for any agent in any person. Not medical advice. Date 2026-11-29. Snapshot read: frozen repository commit of 2026-11-29 11:06 UTC. Dose and regimen sentences in sources were skipped ("skipped: dose/regimen text").

Terms at first use. NR: a vitamin B3 form that cells turn into NMN (nicotinamide mononucleotide) and then NAD (nicotinamide adenine dinucleotide, the cell's redox and energy cofactor). NMNAT2: the enzyme that makes NAD from NMN, and the main one in axons. SARM1: an enzyme that destroys NAD and drives axon breakdown when NMN rises relative to NAD. NAM: nicotinamide, the other B3 form, which a different enzyme (NAMPT) recycles. cADPR: a product of SARM1 activity. Axon: the neuron's long output fibre.

## 0. Header
- candidate_id: NR chloride, row 30 of the continuous-compounds register ("axonal NAD salvage"); held evidence directory `disease-models/wwox/research/drug_repurposing/continuous_compounds/nicotinamide_riboside/`.
- portfolio: no assignment. Not found after: `grep -i "riboside|NMNAT|SARM1"` in `research_portfolio.tsv` (frozen snapshot, 2026-11-29) returned no row; rows RP-003 and RP-048 matched only a bare "NR" pattern and were not read for NR content.
- cluster: axonal NAD salvage; closest comparator in the same strand is nicotinamide (`continuous_compounds/nicotinamide/`).
- dossier_date 2026-11-29; author: delegate, arm A-prime; check_reader: the operator.
- cost_ranges_item: not supplied (no cost file found in `research/drug_repurposing/`, `ls | grep cost`, 2026-11-29).
- package_sources: the NR directory (README.md, endogenous.md, oral_exposure.md, human_response.md, axon_markers.tsv, plasma_comparison.tsv, protein_support.tsv, receipts/), `nicotinamide/README.md`, `nicotinamide/turnover_and_disposition_20261127.md`, `clemastine/axonal_denominator.md`, plus the sources in "Sources newly opened".

## 1. The question as a chain
Question: would NR, given to a WWOX-DEE neuron, restore axonal NAD and function in a way that bears on seizures or development?

| Link | Statement | Evidence class | Source and locator | Weakest? |
|---|---|---|---|---|
| L1 Target engaged | Intact NR reaching brain axons after oral use is doubtful in mouse; WWOX axonal NMNAT2 protein and NAD are unmeasured. | held-original text (mouse, one study) plus unknown for WWOX | Liu et al., PMID 29685734, Results: "In the brain, we detected only M+1 NAD, indicating a reliance on circulating NAM and suggesting that intact NR and NMN may not cross the blood-brain barrier (Figure 7e)." Authors' hedge: "may not". The passage does not name the species; mouse is stated by the repository README. WWOX: README "Untreated WWOX signal": "NMNAT2 expression falls in mouse cortex (46.5 to 39.4 TPM), hippocampus (35.4 to 29.6 TPM) and human organoids (53.0 to 31.9 CPM)." Limit, same paragraph: "Reduced NMNAT2 RNA does not establish lower axonal protein or SARM1 activity." Protein: endogenous.md "NMNAT2 was unrepresented" (endothelial whole-cell table). | yes |
| L2 Direction | Where NMNAT2 is scarce, NR can lower neurite NAD through SARM1; timing also reverses the sign. | held-original text (mouse neurons in culture) | Antoniou et al., PMID 39352636 (PMC11790816), Results: "NR administration caused NAD to decline significantly in neurites with sub-heterozygous NMNAT2 expression (Fig. 5e)." and "In Nmnat2gtBay/gtE neurites lacking SARM1, NAD levels were increased following NR administration (Fig. 5f)." Limit: "It will be important to measure NMN levels in the future to confirm an increase but this was not possible for this study due to insufficient material available in this experimental system." Figley et al., PMID 33657413 (PMC8174188), Results: "When axons are injured after 1 or 2 h of pre-treatment with NR, a time when NMN levels are high and SARM1 is activated, axons show accelerated degeneration, even though NAD+ levels are still essentially unchanged". | no (opposed, not unknown) |
| L3 Phenotype relevance | Whether axonal NAD handling bears on WWOX seizures or development is not shown anywhere I found. | unknown (INFERENCE only) | The one held WWOX tract result counts myelinated callosal profiles (clemastine/axonal_denominator.md: "about 180 and 55 myelinated profiles per callosal field in neuronal controls and knockouts at P17"; fields nested in three animals per genotype); all-axon density is not stated, so axon loss is not established. Antoniou, Results: "increased levels of NAD after NR supplementation had no effect on neurite outgrowth in Nmnat2+/+ and Nmnat2+/gtE cultures on a Sarm1+/+ background" (neurite outgrowth, mouse ganglion cultures, not seizures). | yes |
| L4 Transfer | NR has been given to children in open-label and randomised studies of other diseases; nothing in a DEE or in WWOX. | held-original text (other diseases) | Ataxia-telangiectasia (A-T) study, PMID 34515380, Results: "17 were children (age < 18 years)"; Discussion: "SARA and ICARS can be used in young children but have not been validated below the age of 12 years." Open label, uncontrolled. Friedreich ataxia randomised trial, PMID 42009009, abstract: "Differences between active treatment and the control group were 0·10 (95% CI -0·05 to 0·26; p_adjusted=0·188) for nicotinamide riboside and no exercise" (peak oxygen uptake; 17 participants per arm; ages 10 to 40). | tie (low) |

Tie rule: the weakest link is the lowest class; L3 is `unknown` and is marked; L1 is marked because its WWOX half is `unknown`.

## 2. What we know
1. NMNAT2 RNA is lower in three untreated WWOX bulk profiles, and lower than four neuronal marker RNAs in hippocampal nuclei: README, "Matched marker result": "All four measurable references gave ratios below one in both classes (excitatory 0.585-0.808, inhibitory 0.547-0.938)". Limit, same paragraph: "They provide no independent biological replication" (one pooled library per genotype, mouse).
2. In a mouse NMNAT2-hypomorph neuron culture, direct NR lowered neurite NAD and SARM1 removal reversed it (Antoniou, L2 above). Limit (endogenous.md): "The supplemented nicotinamide comparator was a wild-type whole explant"; NMN was not measured.
3. In adults, oral NR raised blood NAD more consistently than brain signal: human_response.md, "Eight days": "all six healthy adults increased whole-blood total NAD on NR (mean within-person change +161.2%). In the same individuals the mean change in the occipital total NAD/ATP-alpha signal was +5.0% (four of six positive; individual range -39.9% to +48.9%)". Limit: the paper's cerebral model gives "p = 0.90 for cerebral change in this phase"; a blood rise was "a poor indicator" of the early brain response.

Four separate lines (not merged):
- Scientific interest: moderate. A concrete, testable sign question exists (does NR raise or lower axonal NAD when NMNAT2 is limiting).
- Evidence maturity: low for WWOX. Only RNA-level data; protein and metabolite unmeasured; no WWOX or DEE treatment data.
- Safety: see 2b; open for infants and for seizure outcomes.
- Clinical actionability: none. The register disposition is "Park NR chloride for an unselected trial" (README, "Disposition").

## 2a. Preferred intervention against its strongest rival
No preference is justified between NR and its strongest rival, nicotinamide (NAM), and neither is preferred over the null "axonal NAD is not the WWOX lesion". Reasons:
- NAM tests a different first enzyme (NAMPT) and is the circulating form after oral NR in mouse (Liu, L1). The only NAM arm against NR was a wild-type whole-explant control (endogenous.md), so the two cannot be ranked on a common unit: species and preparation (mouse wild-type explant versus mouse hypomorph neurite), matrix (culture bath, not tissue) and readout (whole-explant NAD) differ. Per-agent values stop there.
- Executed analyses (all in the repository, pointers in section 4): bulk RNA for 11 NAD-pathway genes in three WWOX profiles; nuclei marker ratios; WWOX protein lookup; compartment comparison from Antoniou; tracer route from Liu; adult blood-versus-brain reanalysis; plasma NAM scale check.
- Before/after: nothing in the earlier ranking changes; this dossier adds only the items in "What changes" below.
- What could reverse the park: a native WWOX axon showing a reversible NMNAT2-limited NAD deficit with matching functional loss (favours precursor testing); or a sign-opposed result (favours dropping NR and keeping SARM1-directed questions).

Competing explanations and expected observations (written before any new analysis; no new analysis was run):

| Explanation | Expected in WWOX versus corrected neurons, compartment-resolved |
|---|---|
| H1 Precursor-limited axon: more precursor restores axonal NAD | Labeled NAD rises locally, NMN stays modest, conduction or axon survival improves; gain lost when NAMPT is blocked (for NAM) |
| H2 NMNAT2-limited bottleneck: precursor piles up as NMN | NMN/NAD ratio up, neurite NAD down, SARM1-dependent (lost in SARM1-null), no functional gain (the Antoniou pattern) |
| H3 RNA change reflects composition or maturation, not an axonal enzyme deficit | No protein or NAD-flux difference between genotypes; NR changes nothing specific; marker ratios near one in a replicated dataset (the pooled data show below one, unreplicated) |
| H4 Oral NR acts only as NAM | Intact-NR and NAM arms give the same labeled NAD; intact NR adds nothing |
| H5 WWOX seizure phenotype is independent of NAD handling | All readouts unchanged with the control passed; network hyperexcitability unchanged |

Transferable perturbations from other disorders: the human NMNAT2 compound-heterozygote neuropathy mouse (Dingwall et al., PMID 36287209: "NMNAT2V98M had 14.6% of the NAD+ synthesis activity of NMNAT2WT at 37°C, whereas NMNAT2R232Q was 4.4% as active"; purified enzymes; NR untested); A-T and Friedreich ataxia studies (L4). Credible disconfirming results found: Wu et al. and the Friedreich trial (below).

What changes, and why:
- New counter-direction for L3. Wu et al., PMID 33248200 (abstract only, adult mouse temporal-lobe epilepsy model): "overexpression of Nmnat2 in CA1 area enhanced seizure susceptibility and caused neuronal loss in vivo." The abstract has no limit sentence; the full text was not read. It is gene overexpression, not supplementation, in adults, so it does not transfer to NR in WWOX. It does remove the assumption that more neuronal NAD synthesis is anticonvulsant. Consequence: the registered discriminating test (axonal NAD and conduction) should add a seizure-relevant readout (network hyperexcitability) in the same preparation. Previous text recorded only axonal endpoints.
- The one new randomised, placebo-controlled study including children (Friedreich, 33 aged 10 to 17) shows no separation of NR alone from control on its primary endpoint (L4). It does not touch WWOX. It lowers expectation of generic benefit and does not change the disposition (already parked).
- Priority: unchanged. Disposition: unchanged. Next experiment: unchanged in kind, one readout added.

## 2b. Safety cell (one line per agent and age; not merged into the chain)
| Agent and age | Label limit | Harm signal in held or newly opened sources | Source class |
|---|---|---|---|
| NR chloride, infants and young children (the reference class) | unknown. The EFSA (European Food Safety Authority) opinion page returned HTTP 403 on 2026-11-29 and was not retried; the A-T supplement "cites a regulatory assessment" (README) that I did not read | One infant, combination with another drug, abstract only: "Therapy was well tolerated" (Van Hove et al., PMID 38797357; dose text skipped). No NR safety data from any DEE found | case report, abstract |
| NR, children 10 to 17 | unknown | Friedreich trial: "Adverse events were all mild or moderate"; 33 of 66 were aged 10 to 17 (PMID 42009009; single centre, 12 weeks) | randomised trial, abstract |
| NR, mixed ages including children, 4 months | unknown | A-T, PMID 34515380: "no indications were found for adverse effects of NR"; open label, 24 participants; neither scale validated below age 12 | open-label full text |
| NR, any age, in a neuron with low NMNAT2 | not applicable | Antoniou, Discussion: "our findings suggest that NR and possibly other NAD precursors could be problematic in a subset." Figley: accelerated injured-axon degeneration after 1 or 2 h pre-treatment (mouse neurons, culture). Neither shows injury from oral NR | primary, preclinical |
| NR, seizure outcomes, any age | unknown | Not found after: PubMed `"nicotinamide riboside"[Title/Abstract] AND (seizure[Title/Abstract] OR epilepsy[Title/Abstract])`, 5 records, 2026-11-29, none a controlled seizure-outcome study of NR alone (one rat diet combined NR with citrate and omega-3, 38876196) | screening of 5 abstracts |
| NR with antiseizure medicines | unknown | not found after the same query | none |

## 3. The decisive uncertainty, and the decision it changes
Uncertainty: in a WWOX-null neuron at a stage matching the disease, is axonal NAD handling NMNAT2-limited (H2), precursor-limited (H1) or unaffected (H3, H5), and does the answer track a function that matters (conduction, network excitability)?

| Result | What we conclude (link moved) | Named decision | Next step | Cost range |
|---|---|---|---|---|
| Positive: neurite NAD and labeled flux rise, function improves, lost under the SARM1-dependent or NAMPT-blocked control | H1 supported; L1 (in this preparation) and L2 up; L3 still needs seizure link | Move NR/NAM from "parked" to a ranked preclinical arm | Exposure bracket against measured human CSF and plasma species; add network readout | not supplied |
| Negative, control passed: no genotype difference in NMN, NAD, flux or function, and the positive control shifted | H3 or H5; L3 lowered | Close the NR/NAM question for WWOX; release the slot to another candidate | none for NR | not supplied |
| Opposite sign: NMN/NAD up, neurite NAD down, SARM1-dependent | H2; L2 negative in WWOX | Withdraw NR as an unselected candidate; keep SARM1 as the question | Test whether NAM behaves the same (H4) | not supplied |
| Ambiguous or null with the control failed | L1 unresolved | No change; do not count as negative | Repeat once the control passes | not supplied |

Interpretable-null control. The null counts as negative only if (a) a compartment-resolved NAD or NMN measurement detects a change in a known comparator (the Antoniou hypomorph or a SARM1-null background, or a tracer incorporation check) in the same preparation, and (b) the tracer is shown to reach the axonal compartment. Without (a) and (b) the null is `UNRESOLVED` by construction. NMN needs enough material: in Antoniou it "was not possible" to measure it.

"Would we do anything different" check: yes. Rows 1 to 3 change the disposition (ranked, closed or withdrawn). The question is retained.

## 4. Analyses capable of changing the comparison (with the perimeter of "tried")
Executed and held (repository, by file): bulk RNA for Nmnat1-3, Nmrk1-2, Nampt, Sarm1, Cd38, Parp1, Slc25a51, Slc29a1 in three WWOX profiles (`bulk.tsv`, `salvage.py`); nuclei composition and marker ratios (`cell_types.tsv`, `axon_markers.tsv`); protein lookup in one endothelial WWOX-silencing table, "NMNAT2 was unrepresented" (`protein_support.tsv`); blood versus brain reanalysis in adults (`human_response.tsv`); plasma NAM scale (`plasma_comparison.tsv`); eleven reading receipts, every one `partial_fulltext_read` (receipts/), so no source here has a full-read receipt.
Perimeter of the new search (2026-11-29, PubMed, abstracts only):
- `WWOX[Title/Abstract] AND (NMNAT2 OR SARM1 OR NAMPT OR "NAD+")` returned 3 records: two earlier-held (21476439 on WWOX as an NAD(P)-dependent enzyme; 25595186 review) and one unrelated gene list (32922661). No WWOX neuron NAD or NMNAT2 measurement was found after that query.
- `"nicotinamide riboside"[Title/Abstract]` with `children|pediatric|infant`: 8 records, screened by title and abstract; the A-T, Friedreich and infant case are used.
- `(NMNAT2 OR SARM1 OR "NAD+ precursor") AND (seizure OR epilepsy OR "epileptic encephalopathy")`: 4 records; two used (33248200, 41160700).
Not searched: clinical-trial registries for NR in epilepsy; patent or preprint servers; non-English sources.
Remaining analyses that could change the comparison: (i) a WWOX neuronal proteome with NMNAT2 coverage (the held table is endothelial); (ii) a stage-matched compartment-resolved measurement. Further literature review of injury systems is unlikely to change the choice (the nicotinamide record reaches the same conclusion).

## 5. What a study of this class can and cannot resolve
Class: compartmentalised mouse or human neuron culture, or organoid, WWOX-null versus corrected, with NR, NAM and a SARM1-null or SARM1-inhibited arm. It can resolve the sign of the NAD/NMN response in axons, SARM1 dependence, intact-versus-recycled precursor use, and whether a functional readout moves. It cannot resolve oral exposure at a WWOX axon, absorption, age-specific safety, effect on seizures in a living animal, or clinical efficacy. After the best outcome, L1 (exposure) and L4 (transfer to infants) stay open, and L3 stays open unless a network or seizure-relevant endpoint is included. Price is not the limit; the human exposure data are adult (plasma NAM from 0.70 to 1.2 µM over the first day in one adult, Trammell supplement Table S2, per oral_exposure.md; CSF intact NR not reported).

## 6. Shared assay
INFERENCE: the compartment-resolved NAD/NMN plus conduction readout in WWOX versus corrected neurons also serves nicotinamide (arm H4, same preparation), the nicotinic acid comparison, and the myelin candidates (clemastine, citicoline, L-serine) if "all eligible axons per area" is counted alongside (clemastine/axonal_denominator.md). Sharing adds an extra arm (NAM), a SARM1-null control and an all-axon denominator; it does not change the design otherwise.

## 7. Blind-check status
not checked. Anchors for Liu, Figley, Antoniou, Dingwall and the A-T study were matched by me against full text fetched from PubMed Central on 2026-11-29. Numbers quoted from repository files (RNA, ratios, adult MRS, plasma) are carried from those files and were not re-derived. Abstract-only sources are marked as such. No repairs after a check.

## Sources newly opened
| Id | Depth | Used for |
|---|---|---|
| PMID 33248200 (Wu 2021) | abstract | counter-direction for L3 (Nmnat2 overexpression and seizure susceptibility, adult mouse) |
| PMID 41160700 (Elliott 2025) | abstract | SARM1 pathway implicated in focal cortical dysplasia cells ("SARM1 inhibition restores cilia in cells with FCD-associated alterations"); cilia endpoint, not axons; INFERENCE only, not used for a link |
| PMID 42009009 (Lin 2026) | abstract | L4 and safety, randomised trial with children |
| PMID 42387837 (Panvino 2026 systematic review) | abstract | secondary: "Current evidence remains insufficient to guide clinical practice."; counts with the A-T study, not as a second source |
| PMID 38797357 (Van Hove 2024) | abstract | one infant, safety line |
| PMID 38876196 (Meeusen 2024) | abstract | NR inside a combined diet; no NR-alone inference |
| PMID 38385069 (Hong 2024) | abstract | NR rescue in one Alpers patient's brain organoids, different lesion (mitochondrial DNA); shows context specificity only |
| PMID 41557249 (Kruth 2026; preprint twin 41282053 counts as one) | abstract | "depletion of nicotinamide riboside and nicotinic acid adenine dinucleotide" in a seizure fly mutant; correlation, no WWOX meaning |
| EFSA opinion (DOI 10.2903/j.efsa.2019.5775) | not read: HTTP 403, not retried | label limit stays `unknown` |
| Re-opened for anchors only (already receipted): PMIDs 29685734, 33657413, 39352636, 36287209, 34515380 | full text via PubMed Central | verbatim anchors |

Screening note: the tool displayed further abstracts during triage (40776556, 42843881, 33087514, 35922766, 32922661); not used. Counting every displayed abstract, the 12-source limit was exceeded; counting sources used, it was not.

## Not done
Full text of the new sources (all abstract level); Dingwall, Brakedal (NADPARK) and Trammell not re-read, so their numbers come from repository text; A-T supplement and regulatory assessment not read; trial registries; NR-versus-NAM direct comparison in neurites (not found in held sources); cost file; no new analysis executed.
