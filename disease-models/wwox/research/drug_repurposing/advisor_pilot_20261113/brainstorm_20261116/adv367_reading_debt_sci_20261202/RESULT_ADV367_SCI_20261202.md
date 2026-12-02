# RESULT ADV-367, reading debt closed where it bears on open rows (SCI, 2026-12-02)

Window: one fresh SCI window, no mandate bound, delegates one at a time (legend-delegate, sonnet): D1 CP325 and CP348 (effort medium),
D2 P221 and P252 (medium), D3 P495, P497, P465 (medium), blind reader on P495 (effort high). Predictions fixed before any read:
`PREDICTIONS_ADV367.md`. Notes: `delegates/`. Receipts: `receipts/`. Proposals: `PROPOSALS_ADV367.md`.
Measured cost: see the last section.

## 1. What the debt is, measured (existing tools, 2026-12-02, base commit 53f2becfe)

`coverage_report.py --json` reproduces the assignment: 309 catalogued-only records, 127 of them carry a receipt owned by another
entry (88 complete, 39 partial), **182 have no receipt of their own**; 304 partial full texts. `unread_gold.py . --all` lists
149 of 151 CORPUS placeholders as unread (a few of those rows are stale: a receipt exists and the tool says so); the default run finds no Tier A / HIGH-relevance placeholder.
The 182 were re-derived by importing the coverage_report functions (same rule, count 182 reproduced; the registry
carries no Relevance field on them, so rows were classified by title, which is a screening label and not a read).

| Of the 182 with no receipt of their own | n | Source and date |
|---|---:|---|
| PMID present / no identifier at all (CP191, CP204, CP207, CP214, CP216, CP218) | 176 / 6 | registry identifier field |
| Europe PMC lite query (SRC:MED, 2026-12-02): open-access licence | 33 | `isOpenAccess=Y` |
| free full text in PMC without OA licence | 26 | `isOpenAccess=N, inEPMC=Y` |
| no free full text | 117 | `inEPMC=N` |
| of the 59 with a PMC id: full XML obtained by `pmc_bucket_fetch.py` | 32 (31 OA + 1 non-OA) | xml_state `full` |
| of the 59: publisher stub (XML forbidden; a result, not retried) | 27 (2 OA-flagged + 25) | xml_state `restricted_stub` |
| Bearing DIRECTLY on RP-015 / the RNA outcome (human WWOX variant, deletion, transcript papers): CP267 31056747, CP301 27121845, CP309 31669195, CP327 32037574, CP332 11896615, CP349 22071891, CP362 25403906, STUB-114 25411445, STUB-166 34034642 | 9 | title-level screen |
| of those 9: free full text reachable | **0** | CP349 is a stub; the other 8 have no free text |
| Bearing on mechanism (WW-domain/pY33 biochemistry, Wnt/beta-catenin, interaction partners, neurodegeneration, developmental expression): CP248, CP257, CP280, CP325, CP328, CP393, STUB-054, STUB-062, STUB-089, STUB-099, STUB-153, STUB-172 | 12 | title-level screen |
| of those 12: full XML reachable | 2 (CP325, CP393) | CP393 (WBP2 review) not selected: marginal |
| Remaining: tumour expression, methylation, polymorphism, microRNA, viral, off-topic (STUB-198 to 203 include a pig meat-yield and a microscopy paper) | 161 | title-level screen |
| Bearing on RP-054 OPC/GSK-3, RP-024 NMDAR/GluN2, PV or myelin questions | 0 | none of the 182 |

Reading of the table: the part of the debt that bears on the open questions is small (9 direct + 12 mechanism of 182) and its most
important members are **not reachable as free text**; the open-access, readable part of the 182 is almost all oncology.
So the open-row bearing reads of this increment had to be taken from the 304 partial full texts as well as from the 182
(selection rule below). The 9 direct records are a manual-PDF list, in `PROPOSALS_ADV367.md`.

## 2. Selection rule (stated before reading)

A record qualifies when (a) it bears on an open row or premise named in the assignment and (b) its full text can be reached. Order:
never-read before partially read; open access before not; records not claimed by ADV-285, ADV-291, ADV-292 (checked 2026-12-02 by PMID in those
assignments and in the adv285, adv288, adv291, adv292 and adv295 result folders: none of the seven appears; P465 40827489 is named
only in ADV-295 block 2 as one-consumer debt parked by ADV, not read). Seven records read: one from the 182 (CP325), six from the partial set that had one to three
earlier partial receipts and a question outside their earlier coverage (CP348, P221, P252, P495, P497, P465).
Receipt depth for all seven is `partial_fulltext_read`: no deepdive manifest schema v2 was built (that is a separate bounded job per
paper) and for P495 all eleven figures are unreachable, so none of the seven is promoted to complete and **no record leaves the
debt by this increment**; CP325 moves from catalogued-only to partial.

## 3. What each record changes (first-hand numbers; labels figure/panel/row, species, replicate unit)

| Record | What was read | Held claim, premise or trigger it touches | Result |
|---|---|---|---|
| CP325 PMID 22615609 (Jamshidiha 2010, DARU; the local file was mis-tagged "Hsu2012", Hsu is a cited reference) | full text, 4 figures seen, supplement = journal PDF of the same article | pY33 as a regulated WW-domain/scaffold switch | **Nothing.** HEK293 (embryonic kidney) cell line, commercial phospho-WWOX antibody band rises about 4-fold within 30 min of etoposide, n=3 experiments, read from graph; residue Y33 is not named in the paper's own text; no total-WWOX blot, no mutant, no binding, no neuronal system. Text says viability fell "by 50%" and cites Fig 3; the graph (Fig 4) shows about 0.63 of control. |
| CP348 PMID 41124647 (Adv Sci 2025) | full text, 7 figures, 11 supplementary figures, Tables, xlsx | the RNA outcome of c.410G>A (G137E); P252A/P282A as intermediate-function missense | **RNA outcome: no datum.** Two missense variants studied (P252A c.754C>G exon 7; P282A c.844C>G exon 8, a common SNP, gnomAD frequency 0.0733 in the paper's own Supp Table 4); Q230P and G137E appear once, in the Introduction, as literature. The only RNA readout is Fig 4A qRT-PCR of total mRNA from an overexpressed Flag-cDNA, which cannot read splicing. Not found after: strings `splic`, `minigene`, `RNA-seq`, `intron`, `c.410`, `null` in the XML, the docx text and the PDF text, 2026-12-02. Held premise (G137E RNA outcome designed, never run) **stands**. Mechanistic: P252A protein unstable and degraded in the lysosome (chloroquine and NH4Cl rescue, proteasome inhibitor none), HSC70 co-IPs with P252A only, three independent experiments in human thyroid cancer lines. Guard: the text says the thyroid-hormone-signalling KEGG pathway was "significantly enriched"; the paper's own `s002.xlsx` KEGG sheet (hsa04919) gives p.adjust 0.62. No held record carries that claim; a future thyroid-signalling entry must not cite it. |
| P221 PMID 41477840 (Sci Adv 2026) | full text, 6 figures + 7 supplementary figure pages, tables S1 to S8; Movie S1 not viewed | PV vulnerability, WWOX timing in human interneuron lineage | **Nothing on PV vulnerability.** One hESC line (RC17) derived glial progenitors reprogrammed in 3D spheroids, snRNA-seq one sample per time point; WWOX observed, never perturbed, no protein. Fig 6H: average WWOX in PV-trajectory cells peaks at day 13, about 2.5 (read from graph); by cluster, WWOX is a top DEG of cluster 16 (day-3, progenitor-like), Table S5 logFC 1.84 adjusted P 5.71E-48, not of PV cluster 15; 54 of 3,159 nuclei (1.71%) are PVALB-positive at day 13. The paper calls WWOX "gradually up-regulated" and "transient"; these do not describe one curve. Neuronal medium contains a GSK-3 inhibitor in all arms including controls (dose omitted); the paper never mentions GSK-3. |
| P252 PMID 41715204 (J Transl Med 2026) | full text, 7 + 6 figures, supplementary PDFs and four xlsx; Supplementary Video 1 not viewed; MOESM3, 5, 7 absent | RP-054 stage ratio and GSK-3 sign | **No in vivo OPC stage ratio exists in the paper, at any age.** CerS2 conditional knockout mice (Nestin-Cre, and an "Olig-cre" line), whole-brain proteomics 3 months, 4 versus 4 mice (animal = unit). Stage-like readouts: a suppressed GO term and an MBP-positive fraction in NPC-derived cultures about 3% versus 2%, n=5, unit not stated. Myelin phenotype (EM, fewer sheaths, higher g-ratio) at P20 and 3 months precedes convulsions (from about 4 months); P20 is Nestin-Cre (all neural lineages), no EEG, P20 n inconsistent between legend and dots. **SCI recomputed from the deposited workbook (`MOESM8`, LFQ columns, 4 vs 4, ratio of means CKO/WT): Gsk3b 1.37, Ctnnb1 0.89, Bcas1 0.63, Pvalb 0.59, Grin2b 0.95, Apc 1.01, Sox10 1.01**; these are total-protein rows never discussed in the paper, whole brain, not activity, no phosphorylation: they are not a GSK-3 sign. Wwox, Pdgfra, Olig1/2 and Cspg4 were not detected. |
| P495 PMID 29940337 (Dohare 2018) | full text, Tables 1 and 2, legends; **all 11 figures not reachable** (author manuscript, no images in the bucket) | RP-054 GSK-3 sign by stage; the earlier passage-level reading `GSK3_OPC_DIFFERENTIATION_DIRECTION_READING_SCI_20261120.md` | **Confirms the held reading; sharpens it.** Preterm rabbit with glycerol-induced intraventricular haemorrhage, one small-molecule GSK-3 inhibitor against vehicle, days 1 to 7, pup the unit, n=5 (counts, Westerns), 8 (MBP stereology, legend), 3 to 4 (EM), 9 to 10 (behaviour). Under inhibition no stage marker goes down: p-GSK-3beta Ser9 up and Tyr216 down (D3, whole-slice homogenate, P=0.036 and P=0.03); activated beta-catenin, TCF4, Axin2 up; PDGFRalpha+ cells up (D3); cycling PDGFRalpha+Ki67+ not significant; Olig2+Nkx2.2+ up (D7, age from the legend only); MBP and MAG up (D14); EM myelinated axons about 150% of vehicle, not significant; g-ratio unchanged. Stage markers sit in **different cohorts and ages (D3, D7, D14)**, so the paper has no one-animal stage resolution. The benefit is **not shown to run through beta-catenin**: recombinant Wnt3A raised active beta-catenin and Axin2 without raising MBP or MAG. GSK-3beta protein could not be measured (no usable antibody). Uninjured-pup MBP is "data not shown", which is the nearest in vivo datum for an uninjured knockout and remains unshown. Human tissue (preterm autopsy) is used only for beta-catenin and TCF4. Text/legend conflicts: the age of the active beta-catenin rise (D7 text, D3 legend), the Discussion's "enhanced proliferation" against no change in proliferating cells, Wnt3A TNF-alpha called elevated at P=0.45. |
| P497 PMID 35501379 (Knowles 2022 Nat Neurosci) | full text, 15 figures, supplementary note, 15 source-data workbooks (only MOESM3 recomputed: Ki67 means 6,647 and 11,259) | RP-054 primary versus epilepsy-associated block | **Supports "consequence".** Wag/Rij rats against Wistar parent strain (not littermates) and Scn8a mice against wild-type littermates, animal the unit, n=3 to 9. Every myelin and lineage measure equals control at the pre-onset age (1.5 months rat, P21 mouse; one pre-onset age per model; Wag/Rij pre-onset status from the published natural history, no EEG at 1.5 months) and is **increased** after onset: an oligodendrogenesis and myelin increase, not a block. TrkB deletion in OPCs lowers seizures per hour at 4 and 6 months, not at 3 months. No WWOX, GSK-3, Wnt, beta-catenin, GluN or PV readout. It does not test an early block of OPC maturation as in the Wwox-null brain; it is a comparator for the direction of change after onset. |
| P465 PMID 40827489 (Hristova 2025, Epilepsia) | full text, Figs 1 to 7 and S2 to S4 seen; S1, S5 to S12 and Video S1 not opened | RP-024 GluN2 composition at P13 to P17 | **No P13 to P17 datum.** Long-Evans heterozygous Grin2b knockout rat; the only subunit measurement is an adult Western at 19 weeks, n=8 per genotype, GluN2B about 0.55 to 0.66 of wild type (read from graph; "about 50%" in the text), GluN2A, GluR1 and PSD95 unchanged; no GluN1, no NMDAR current, no pup-age subunit data; pup measures are body weight and reflexes; no PV, myelin or GSK-3 readout. Premise "GluN2 composition at P13 to P17 in Wwox-null tissue is unmeasured" **stands**. |

## 4. Blind re-read (decision-bearing record: P495, the GSK-3 sign)

A verifier (sonnet, effort high) was given only the question and the saved XML, no first-reader table and no predictions, and
built its own 33-row table (17 Wnt/GSK-3 rows, 11 stage rows, 5 adjacent). Agreement with the producer on every point that
turns the decision: no stage marker down under inhibition; stage readouts in separate cohorts and ages; benefit not shown through
beta-catenin (the authors' Discussion says Wnt downregulation "might not be the principal cause"); GSK-3 activity in rabbit only,
myelin in rabbit only, human tissue only beta-catenin and TCF4. The blind reader found more text/legend conflicts (12) than
the producer (5), among them the abstract's Axin2 claim "in preterm newborns" (Axin2 measured only in rabbit) and the human
sample (Methods 23 to 27 weeks and 6 per group; Results 23 to 30 weeks; Table 1 6+6 at 23 to 26 weeks; legends n=5). 80 of 80
blind quotes and 44 of 44 producer quotes matched the XML by script. Where the two differ the blind reader's list is the longer; the
decision does not depend on any of the differences. SCI also re-checked by script the P252 total-protein ratios from the raw
workbook and a sample of locators of CP325, CP348 and P221 in the XML.

## 5. Findings that move something

1. **Nothing in these seven overturns a held claim, premise or dismissal trigger.** Premises that stand, now with a read behind them:
   the RNA outcome of c.410G>A is unmeasured in every paper read here (CP348 is the paper most likely to have it and does not;
   absence strings above); GluN2 composition at P13 to P17 is unmeasured (P465); the GSK-3 sign by stage has no uninjured-tissue,
   one-animal stage datum (P495) and the benefit is not shown through beta-catenin.
2. **The reading debt that matters is a paywall, not a backlog**: the nine records that bear directly on RP-015 and the RNA outcome
   have no free full text; 27 of 59 PMC-listed records are publisher stubs. The next reading batch for the open rows needs manual PDFs.
3. **P252's deposited proteomics holds total-protein GSK3B, CTNNB1, BCAS1, PVALB, GRIN2B rows** (4 versus 4, whole brain, 3 months,
   a CerS2 myelin-defect mouse), a first-hand no-significant-change datum on total GSK3B in a hypomyelinating brain; it is a comparator
   for RP-054's Ser9 caveat only (total, not activity), not a sign.
4. **Source hygiene**: the CP325 local XML was mis-tagged by this window's own guessed author tag (file name only, bytes are the
   DARU 2010 article); the PMC id in the registry (PMC3304374) is correct. The ledger records the study by PMID.

## 6. Limits

No drug dose appears in this folder. No individual-level detail. Figures of P495 not seen; videos of P221 and P252 not viewed;
P465 supplementary figures S1, S5 to S12 not opened; P252 MOESM3, 5, 7 absent from the saved folder. The title-level screen of the 182 is a
screening label, not a read. Europe PMC flags are those of 2026-12-02. Nothing here is medical advice.

## 7. Cost (session_model_census.py, own project folder)

`session_model_census.py --json --dir` on this window's project folder (worktree transcript only; the few turns before the worktree was entered are in the root project folder and are not counted) and on its `subagents` folder, 2026-12-02, one-response-once rule:

| Part | Model and effort read back | Turns | Output tokens | Cache read | Peak context |
|---|---|---:|---:|---:|---:|
| SCI main window | sonnet-5-5, effort high | 95 | 66,734 | 12,286,966 | 210,096 |
| D1 (CP325, CP348) | sonnet-5-5, medium (as dispatched) | 26 | 36,536 | 2,131,256 | 143,628 |
| D2 (P221, P252) | sonnet-5-5, medium (as dispatched) | 56 | 50,730 | 6,175,263 | 186,285 |
| D3 (P495, P497, P465) | sonnet-5-5, medium (as dispatched) | 37 | 69,298 | 4,951,371 | 241,150 |
| Blind reader (P495) | sonnet-5-5, high (as dispatched) | 12 | 28,474 | 569,082 | 85,099 |
| Delegates total | | 131 | 185,038 | 13,826,972 | |

Receipts recorded: 7 (`FTR-20261202-<pmid>-91`, all `partial_fulltext_read`); coverage_report: catalogued-only 309 to 308, partial 304 to 305.
