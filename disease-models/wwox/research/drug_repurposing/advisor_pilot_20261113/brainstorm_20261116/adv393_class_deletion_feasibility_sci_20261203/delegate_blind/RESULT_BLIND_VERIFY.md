# RESULT_BLIND_VERIFY (ADV-393, blind verifier)
Cost line: model sonnet (Sonnet 5.5, claude-sonnet-5-5), effort medium. Scripts: compute.py (Part A), partb.py (Part B), both run with python3 -I.

## Part A (m = 1.75; raw n per group, no DE: A1 47.57, A2 18.51)
| rho | DE | A1 slices/group | A1 animals | A2 slices/group | A2 animals |
|---|---|---|---|---|---|
| 0 | 1.000 | 48 | 28 | 19 | 11 |
| 0.3 | 1.225 | 59 | 34 | 23 | 14 |
| 0.6 | 1.450 | 69 | 40 | 27 | 16 |

A3 pups per arm (animals/fraction) and litters at 5/6/8 pups:
| rho | fraction | pups | litters 5 / 6 / 8 |
|---|---|---|---|
| 0 (28 animals) | 1/4 | 112 | 23 / 19 / 14 |
| 0 | 1/8 | 224 | 45 / 38 / 28 |
| 0 | 1/2 | 56 | 12 / 10 / 7 |
| 0.3 (34) | 1/4 | 136 | 28 / 23 / 17 |
| 0.3 | 1/8 | 272 | 55 / 46 / 34 |
| 0.3 | 1/2 | 68 | 14 / 12 / 9 |
| 0.6 (40) | 1/4 | 160 | 32 / 27 / 20 |
| 0.6 | 1/8 | 320 | 64 / 54 / 40 |
| 0.6 | 1/2 | 80 | 16 / 14 / 10 |

A4: 2x34 + 14 = 82 knockout animals; pups at 1/4 = 328; litters at 6 = 55 (54.67 rounded up).

A5 (weeks): arrival 12 -> G1 born 15, breeders 23, G2 born 26, first slice week 28 = 6.44 months. Arrival 16 -> G1 19, breeders 27, G2 30, first slice week 32 = 7.36 months.

Ambiguities:
- Animals rounded up once from slices/m after slices were rounded up (not from unrounded slices).
- A4 "A2 at rho 0.3" is read as the reference arm vs p_hi, 14 animals.
- A3 uses the animals from A1 only, as written, so A2 is not bred for in A3.
- Pups = animals/fraction rounded up; no losses, no sex restriction or breeder attrition assumed.
- A5 treats "breeders 8 weeks after birth" as breeding start and G2 birth 3 weeks later as gestation only (no mating-to-conception delay).
- Slices per animal m = 1.75 treated as constant; no allowance for cutting loss.

## Part B
| # | Verdict | Evidence |
|---|---|---|
| 1 | VERIFIED | MGI_5499851.html: "Mouse Strains: 0 strains available ... Cell Lines: 0 lines available" |
| 2 | VERIFIED | MGI_4415791.html: "1 strain available" (link, states archived/embryo/live/ovaries/sperm; also "Cell Lines: 0 lines available"). al_MGI_4415791.tsv: two rows (types mutant strain and congenic strain), both JAX:028057 / JAX / sperm |
| 3 | VERIFIED (all six) | s028057.html: "Cryorecovery"; "Typically mice are recovered in 12-16 weeks."; "cryoGenotype":"Heterozygous or Wildtype for Wwox<tm1Mald>"; "cryoDeliverable":"2 carriers minimum"; "Mice homozygous for the floxed allele are viable and fertile with no reported abnormalities."; "phenotype of these C57BL/6-congenic Wwox flox mice could vary from that originally described on a mixed C57BL/6;129SV genetic background" |
| 4 | VERIFIED both, they disagree in meaning | s005628.html: availability "Available for Registering Interest"; "Not available for ordering yet; register interest to be informed of changes in availability". cre_MGI_2684610.tsv: two rows JAX:005628, B6.129S2-Emx1<tm1(cre)Krj>/J, JAX, state live. Not reconciled |
| 5 | VERIFIED | s005359.html: "...CA1 pyramidal cell layer in the hippocampus during the third to fourth postnatal week." |
| 6 | VERIFIED both | s017320.html: "use of male PV-Cre mice may result in unwanted germline recombination and global recombination" (parvalbumin line). s003966.html: "transgene expression is active in the male germline (seminiferous tubules) and can result in germline recombination in progeny" |
| 7 | VERIFIED | phenoallele.rpt: MGI:5499851 Wwox<tm2Ria> "Conditional ready\|No functional change" PMID 23254685; MGI:4415791 Wwox<tm1Mald> "Conditional ready\|No functional change" PMID 19936220 |
| 8 | VERIFIED all | rosa.html "Chromosome 6, 52.73 cM"; c_MGI_2684610.html "Chr6, 37.21 cM"; MGI_4415791.html "Chr8, 60.99 cM, cytoband E1" |
| 9 | VERIFIED | wwox_gene.json: "null_allele_production_status":"Withdrawn" |
| 10 | VERIFIED (columns interleaved) | "contained the Rosa26-loxp-STOP-tdTomato reporter allele"; "in a C57BL6/J;129sv mixed genetic background"; "Olig2-Cre [Stock: 025567, B6.129-Olig2tm.11(cre)Wdr/J] and GFAP-Cre [B6.Cg-Tg(Gfap-cre)7..." (also "Synapsin I-Cre [Stock: 003966 ...]") |
| 11 | VERIFIED | "previously documented ( Abdeen et al., 2013 )"; "Synapsin I Cre (JAX stock #003966)"; "these mice die between 3 and 4 postnatal weeks" |
| 12 | 4 distinct (Strain ID, State) pairs, all state sperm: GPT:T026095, GPT:T035455, NM-KO-202150, NM-KO-231792. No row has a JAX: Strain ID (0 rows) | wwox_states.tsv, rows with Allele Symbol starting Wwox< |

Note on claim 2 versus 12: the allele-level file lists JAX:028057 (sperm) for Wwox<tm1Mald>, while the gene-level file wwox_states.tsv has no JAX: rows. Both reported as found, not reconciled.
