# Blind reader report: strategy-by-allele-class matrix (ADV-423)

Scope: I opened only the brief, INPUT_MATRIX_AS_READ.md and INPUT_CITED_LINES.md. No web, no PubMed tool, no other file. Hypothesis level; nothing here is medical advice.

Short names for the cited lines: ADV372 = TABLE_CELLS_ADV372_GENERATED.md (line numbers L1-L114 as printed); ADV412 = gene replacement map; ADV416 = nonsense class precedents result; ADV364, ADV358, ADV405 (section 13), ADV408, ADV394, ADV415 as in the extract headers. "L" numbers are the printed line numbers of the extract.

What I could not check:
- Matrix sections 0, 4 and 5 are not in my input (section 0 "partial prior art" is cited by an absence sentence; I could not see it).
- Not in the extract at all: ADV-410, ADV-417, ADV-418, ADV-369, ADV-120, ADV-140, ADV-339, ADV-363, the 2026-09-21 census, inv10_seizures/README.md, cycle_20261123/README.md, analysis/splice_allele_rna_evidence_20260922.md, RP-055 row, and every PMID that is not printed in the extract. These are reported NOT FOUND (= not checkable here), not false.
- Part 1 ordering caveat: the file was delivered whole, so the section-2 grid was visible before I wrote my own codes. I re-derived each code from the Codes paragraph, the class definitions and the cards, but strict blindness was not preserved.

---

## Part 1. Own coding from rule and cards (L02-L12), then differences from the grid

Coding principle I applied: A when the card gives no unmeasured property of the class; C when the card names an unmeasured property of the class (NMD status, residual product, stability, premise measured only elsewhere); X when the card says the mechanism is excluded; U when the card names no reason.

| Line | DEL | NSN | NSE | FS | SPL | MWW | MSD | OTH |
|---|---|---|---|---|---|---|---|---|
| L02 gene replacement | A | C | C | C | C | C | C | C |
| L03 AMPAR seizure | A | C | C | C | C | C | C | U |
| L04 AMPAR myelination | C | C | C | C | C | C | C | U |
| L05 NMDAR block | A | C | C | C | C | C | C | U |
| L06 lithium, ethosuximide | A | A | A | A | A | A | A | A |
| L07 GSK-3beta | C | C | C | C | C | C | C | U |
| L08 sterol add-back | C | C | C | C | C | C | C | U |
| L09 stop-codon levers | X | C | C | X | U | X | X | U |
| L10 splice-switching | X | C | X | C | C | X | C | U |
| L11 chaperone | X | C | C | C | C | C | C | U |
| L12 Src-family | X | C | C | C | C | C | C | U |

Cells where I differ from the grid (6 cells):
1. L02 NSN: I code C, grid A. The card gives "target is the same as in the models", but NSN is by definition a position-rule prediction with NMD never assayed (matrix class-column definition; ADV372 L21, L44 "NMD never assayed"); ADV412 L100 says nonsense/frameshift replacement is "not separately tested; the null is the nearest class". The same dependence on NMD is what makes NSN C in L03 and L05. Reach is unchanged (A and C both count); the A-only sensitivity changes (L02 would have 1 A, not 2).
2. L08 MSD: I code C, grid U. The card names no reason for U; the card itself says the supply-limitation step is measured "in no column" (ADV372 L81 "no sterol mass measured in any WWOX system"; L82-L84 "no datum" equally for Q, G, X). Same reasoning gives C for FS/SPL in the grid. Reach would be 7, not 6.
3. L11 FS: I code C, grid U. Card reason "product stability unmeasured" is a named unmeasured property, which the Codes paragraph assigns to C; NSN/NSE with the same kind of reason are C in the grid.
4. L11 SPL: same as 3.
5. L12 FS: same as 3 (card says "coded as L11").
6. L12 SPL: same as 3.
Effect if my reading were used: reach L08 7, L11 6, L12 6; no other reach change.

Other observations on the grid, not cell differences:
- ANY column semantics are unclear. By the Codes paragraph X means "does not apply", but L09-L12 have ANY = X while the same rows have reach 2 to 4. The matrix defines ANY only as "whether the rationale depends on the allele at all", which is not one of the A/C/X/U definitions.
- Reach counts: I recomputed every row from the grid (A or C over the eight classes): L02 8, L03 7, L04 7, L05 7, L06 8, L07 7, L08 6, L09 2, L10 4, L11 4, L12 4. All match the printed reach.
- L03 DEL is A but L04 DEL is C. L04 says "human myelin phenotype by class is unmeasured"; the seizure phenotype by class is equally not shown in any cited line, yet L03 does not apply the same logic. Different treatment of the same kind of gap.

---

## Part 2. Support check by card

Header block (matrix section 1, published aggregates): denominators missense/missense 7 to 11, null/null 10 to 16, missense/null 7 FOUND (ADV415 L26-L31: M denominators 11, 7, 11, 7, 7, 7; N 16, 11, 15, 11, 11, 10; X 7 each); three series OLI, PIA, ALB FOUND (L26-L31); in-frame 6 patients kept apart FOUND (ADV415 L22 "the 6 I ... left out"); one patient as unit: the extract header says "pooled, patients" (L20). "as the 2026-09-21 census also found" NOT FOUND.

**L01** FOUND 8 / NOT FOUND 3 / CONTRADICTED 0.
- FOUND: 4 of 10 = 0.400 (ADV394 L8); exact interval 0.122 to 0.738 (L8); |delta PSI| at least 10 points pre-declared (L8); two cell lines K562 and HepG2 (L8); unit one substitution (n = 10 substitutions, L8, implied); 6 of 11 = 0.545 (L10); interval contains 0.545 (L10); no WWOX RNA measured for G137E (ADV372 L20 "RNA never examined", L110).
- NOT FOUND: the label "table S1" (L8 uses S1 as a stratum name, not a table); "human cassette exons" and "reporter assay" wording (L8 says "reporter exon"); "rank 1 stays at 0 animals", ADV-369/ADV-418 notes.

**L02** FOUND 19 / NOT FOUND 5 / CONTRADICTED 0.
- FOUND (19): neonatal ICV AAV9, synapsin promoter, Wwox-null mouse (ADV412 L15); Obeid 2026 PMID 42422765 (ADV372 L32); about 300 days, about 77 percent alive, wild-type reference about 72 percent, Fig 3B read by ADV-120 (ADV412 L16); forebrain far above wild type at P30 (cortex about 4.7x, hippocampus about 14x, L18) and cerebellum below wild type (L17); n 3 per dose, one blot (L18); all one laboratory (L15); replacement never tested on a mutant-protein background (L20, L102); interference by residual product is an inference, not a test (L101); no whole-animal arm later than P5, week-10 organoid the only post-onset arm (L15, L19); expected expression unmeasured (L18); myelin in treated animals images without quantification (L17); radial-glia and progenitor abnormalities not corrected (L85, R3); PMID 28749468 pro-death under stress, non-neural, not a vector study (L84); Steinberg 2021 knock-in and lentiviral add-back and Steinberg 2026 AAV9 at week 10 (L15); event rate falls, treated against wild type never compared, ADV-140 (L16); Repudi 2021 listed as mouse replacement (L15, L82); R1 to R4 labels (L15, L99).
- Partial: "forebrain several-fold above wild type in both arms": the extract gives LD cortex and hippocampus, and HD hippocampus (14.0 against 14.3), but not HD cortex. "cerebellum below it" is at HD across ages (L17, ADV372 L32), not tied to P30.
- NOT FOUND: Repudi 2021 PMID 34747138; Steinberg 2026 PMID 42397075; Steinberg 2021 PMID 34268881; the 2026-09-21 census reading "bounded by no allele class"; "organoid lines name WOREE and SCAR12 genotypes, allele identity not stated".
- Flag: "Repudi 2021" appears with two PMIDs in the matrix (34747138 in L02; 33914858 in L04). The extract prints only 33914858, attached to "Repudi 2021 Brain" with the myelin result (ADV372 L69). The extract cannot show which PMID belongs to the vector paper.

**L03** FOUND 9 / NOT FOUND 7 / CONTRADICTED 1 (plus one possible).
- FOUND: 13 of 14 = 0.929 and (0.661, 0.998) (ADV408 L30); abolition 10 of 14 (L30); Breton 2021 PMID 34634460, slices P13-17, layer II/III, 36 of 42 knockout and 0 of 11 wild-type, 5 slices from 3 animals (ADV372 L42); NMD never assayed (ADV372 L21, L39).
- NOT FOUND: "second blind coder agreed on outcome 39 of 39 cells, kappa 1.000" (the shown AMPAR rows sum to 31; NMDAR A row is cut off); "acute rodent models outside WWOX" and the stratum definitions; "reversing the three most ambiguous cells gives 10 of 14 = 0.714 (ADV-410 stress test)": 0.714 with 10 of 14 is printed in the extract as M2, abolished only (ADV408 L30), so the number exists but the extract does not show it is a stress test; "competitive" for d-APV (L42 says "eliminated the bursts reversibly" only); the quotation from inv10_seizures/README.md line 3; the RP-059 note.
- CONTRADICTED: "the only drug in the WWOX slice that bears on the burst is the competitive NMDAR blocker d-APV". ADV372 L42 reports carbenoxolone lowering burst frequency in the same slices and L60 lists d-APV, carbenoxolone and a pannexin blocker as applied. If the card means "only receptor-antagonist drug", the sentence needs that narrowing.
- Possible contradiction (cannot decide): "the two strata nearer the WWOX preparation are empty". The extract shows stratum G n = 0 but stratum O n = 3, A-LowMg n = 1 and A-other n = 13 (ADV408 L29-L33), which are not empty; their distance order is not in the extract.

**L04** FOUND 14 / NOT FOUND 4 / CONTRADICTED 0.
- FOUND: thin corpus callosum 5 of 11, 14 of 15, 6 of 7 (ADV415 L28; the 14 of 15 carries "nr 1", not mentioned in the card); Repudi 2021 Brain PMID 33914858, P17, EM, 3 mice per genotype per field (ADV372 L69); Kougioumtzidou PMID 28608780, about 26 percent at P14, 14 per group, progenitors unchanged, body (ADV405 L182); Hamilton PMID 27796063, P8 cortical slice cultures, no change in cell number or myelin protein, body (L185); Follett PMID 15128855, abstract, no effect on normal maturation (L186); Gautier PMID 26439639, adult remyelination worse, body (L189); Dohare PMID 26985043, preterm rabbit, myelin protein up, no healthy treated group, abstract (L187).
- NOT FOUND: "independent replication in direction only: missense 3 of 4 against null 13 of 15, interval -0.58 to +0.20" (the per-series cells in ADV415 L28 are M 2/2, 3/5, 0/4 and N 7/7, 3/4, 4/4, none equals 3 of 4 or 13 of 15; unreconciled); "RP-054 note and ADV-417: no myelin by class in any series read"; the kainate-injury contrast (cycle_20261123/README.md line 33); "mouse" for Kougioumtzidou (species not stated in L182) and "differentiated-cell density" (L182 says Enpp6-positive density).

**L05** FOUND 5 / NOT FOUND 2 / CONTRADICTED 0.
- FOUND: d-APV eliminated bursts (ADV372 L42); use-dependent blocker or GluN2B NAM never measured in Wwox (L42); subunit identity unmeasured (L51); adult CA1, stargazer, barrel cortex P7/P14, numbers unverified (L42); no NMDAR/slice/block datum in P47T (L40).
- NOT FOUND: "NMDAR acute stratum reduction 8 of 15 = 0.533 (ADV-410)" (ADV408 table is cut at the NMDAR G row, L34; also the table is ADV-408, not ADV-410); "full competitive block".

**L06** FOUND 7 / NOT FOUND 1 / CONTRADICTED 0.
- FOUND: Cheng 2020 PMID 32000863, Fig 7d, same sign in +/+, +/- and null, one laboratory, one assay (ADV372 L54, L59); ethosuximide curves not separable from age plus floor (L59); no WWOX-specific benefit (ADV364 L26, there called "statement 3", card says "section 3"); Engel 2018 PMID 30237424, intra-amygdala, inhibitors raised severity, mouse, abstract (ADV364 L25).
- NOT FOUND: "interaction not testable" (the extract says per-genotype counts are in ADV-339, "not reopened", L59).

**L07** FOUND 11 / NOT FOUND 0 / CONTRADICTED 0.
- FOUND: pSer9 lower in null, three regions, one blot per genotype (ADV372 L77), no statistics (ADV364 L24), activity never measured (L24); helix 388-407 in exon 9, truncations before 388 remove it (ADV372 L75); Phe229 to Leu404 3.99 A, model level (L73); L404A abolishes binding in vitro, Wang 2012 PMID 22193544 (L75); Aourz 2022 PMID 35253420 (ADV364 L25); Wang 2012 Ser9-independent, CLAIM 035 (L27); organoid RNA no transcript sign, five bulk contrasts (ADV372 L72).
- Omitted counter in the extract: ADV372 L77 says the germline null dies hypoglycaemic, so Ser9 may report insulin and Akt state; the card does not carry this.

**L08** FOUND 10 / NOT FOUND 3 / CONTRADICTED 0.
- FOUND: Sqle log2 in four mouse deletion contrasts from -0.25 to -1.13 (ADV372 L86, L87), TPM, 2 to 4 animals per arm; engineered organoid -0.15 CPM, 2 versus 4 libraries (L81); P47T +0.19, +0.27, +0.32 CPM, 5 versus 5, 150-280 d (L85); allele and age confounded (L85); no sterol mass measured in any system (L81).
- NOT FOUND: "juvenile" for all four mouse contrasts (age printed only for cortex P17; "age not printed" for Synapsin hippocampus, L87; absent for global-null hippocampus, L86); the file name "regional_alleles.tsv", "Codex-owned, read only" and "ADV-372 decision 2" (L85 cites "SOT rows" and region_and_assay_checkpoint.md instead).
- Note: the extract also prints Cyp46a1 (the 24S-HC enzyme): negative in two mouse contrasts (-0.39, -0.60), positive in Nestin-Cre (+0.28) and in P47T (+0.26, +0.25, +0.06). The card discusses Sqle only.

**L09** FOUND 10 / NOT FOUND 4 / CONTRADICTED 0 (one wording problem).
- FOUND: 13 of 32 matched, 4 of 8 escape alleles named (ADV416 L36-L37); 3.2 to 79.4 percent, HEK293, n 6 (L30); Idua 6.3 percent, n 3, no brain function readout, Pierce 2025 (ADV372 L35); 15 children, nonsense Dravet and CDKL5, no effect (ADV416 L8, depth detail below); Grn mouse: 8 antisense oligonucleotides and NMD-factor deletion did not raise the transcript (L8); needed amount unmeasured (L10, L64); frameshift-derived stop at 138 (L9, L71); NMD never assayed and no WWOX allele assayed (ADV372 L21).
- NOT FOUND: PMID 33538404, "placebo-controlled crossover", journal and year; PMIDs 25205113 and 26648046 and the gene label Cln1; PMID 36893203.
- Wording problem: the card says "cortex enzyme activity 0.1 percent of wild type in a nonsense Cln1 mouse". ADV416 L10 says "0.1 percent baseline PPT1 activity in cortex of a nonsense mouse". "Baseline" reads as an untreated starting value, not a result of a lever, so its use as counter-evidence is not established by the cited line.

**L10** FOUND 11 / NOT FOUND 6 / CONTRADICTED 0.
- FOUND: exon 7 (186 nt) the only in-frame single-exon skip, 352 residues, keeps WW1, WW2 and Tyr293 (position shifted) (ADV416 L9, L69, L71); 4 of 32 alleles named, all predicted NMD-sensitive (L9, L69); multi-exon skips touch a WW domain or Tyr293 (L70); exon 9 last exon (L69, L71); frame-restoring antisense in a CLN3 mouse, neonatal, survival, motor coordination, histology (L8); follow-up shows product only partly functional (L8); natural SDR-less isoform, PMID 30362252 (L71); function of the exon-7 skip open (L71); NMD oligonucleotides no transcript rise in Grn brain (L8).
- NOT FOUND: Centa 2020 PMID 32719489, "two-exon deletion", "one neonatal administration", abstract depth; PMID 37359347 and the quoted words "less severe, protracted"; PMID 33523015 neuromuscular precedent against registry controls; "accepted by the ADV-416 critic"; "zero WWOX antisense papers" and "three instances of any RNA method on a cis splice-site allele" (file not in extract); PMID 36893203.
- Tension, not contradiction: ADV416 L69 states "no natural isoform lacking exon 7 found", while L71 reports an SDR-less isoform from an exon-6-deletion paper. The card's sentence is compatible only because it adds that the exon-7-skip product is unmeasured; equivalence of NM_130791.3 to an exon-7 skip is not shown.

**L11** FOUND 8 / NOT FOUND 3 / CONTRADICTED 0.
- FOUND: Johannsen 2018 PMID 29808465, one donor line, transcript normal, protein not detected in soluble lysate (ADV372 L19; ADV358 L24); P47T protein present, unquantified, n 2 per group (ADV372 L22); panel designed, not run (ADV358 L29); six missense, structure-first labels inverted against abundance (ADV358 L23); HSP70 amplification may accelerate loss (ADV358 L26); P282A stable but inert, visual (ADV372 L19).
- NOT FOUND: 11beta-HSD2 half-life 21 h against 3 to 4 h, proteasomal, PMID 17314322; "Q230P is fully buried" and PMID 21476439 enzymology (ADV358 L23 says only that the structural facts about Gln230 are reproduced on the held model); "no WWOX SDR structure in the PDB (ADV-363)".
- Note: ADV372 L19 says the primers did not cover exon 7. The card prints the exons covered but does not state the exon 7 gap, which matters for the L10 exon-7 line.

**L12** FOUND 1 / NOT FOUND 4 / CONTRADICTED 0.
- FOUND: exon-9 escape alleles keep WW1 and WW2 (ADV416 L73), partial support for "alleles that may keep WW1".
- NOT FOUND: opposite-sign Tyr33 data (co-IP inference 2004, in vitro affinity decrease 2020, RP-055); "no Src or Tyr33 measurement in a Q230P protein (ADV-372 D1)"; "initial compounds do not bind"; the RP-055 next_action reading. No cited line concerns Src or Tyr33 at all, so the evidence level 1 and the whole L12 evidence paragraph cannot be checked from this input.

---

## Part 3. Cell reasons that are matrix-author inferences

1. L01 MSD C for the exon-edge missense only: inference (splice outcome gated by RNA); reasonable. It leans on the c.410G>A to stop-at-138 route stated in ADV416 L71 and ADV372 L29.
2. L02 DEL A: reasonable (ADV412 L99 "direct" for null-like, mouse null). L02 NSN A: unsupported by the cited lines (see Part 1, difference 1). The card also writes "in-class evidence: none for NSE to OTH", which implies in-class evidence for NSN, while ADV412 L100 and ADV372 L21 say nonsense was not separately tested and NMD never assayed. This is a wording inconsistency. FS, SPL, MWW, MSD, OTH C: reasonable.
3. L03/L05 DEL A "protein-null by definition": reasonable. NSN/FS C (NMD), NSE C (residual truncated product): reasonable. SPL C "splice product unmeasured", MWW/MSD C "folded protein inert per molecule unmeasured": reasonable; the quoted phrase "inert per molecule" is not in the extract (it is attributed to ADV-356 line 28 in the matrix). OTH U: unexplained; in-frame deletion or duplication would plausibly sit with MSD (C), so U looks uneven.
4. L04 C for all classes because the myelin phenotype by class is unmeasured: reasonable as a stance, but (a) not applied to L03 DEL, and (b) ADV415 L28 gives callosal thinning named in 14 of 15 null against 5 of 11 missense, a class contrast at the imaging-proxy level that the card relegates to "unmeasured myelin". Not wrong, but the card does not say why a class difference in callosal thinning does not make DEL a firmer cell than MSD. The card's net statement "held independent evidence on a blocker ... is flat, negative or in injured tissue" omits Yuan 1998 (ADV405 L184 abstract: a non-NMDA antagonist raised progenitor percent and BrdU labelling in P6 rat cerebellar slices) and Chen 2018 (L183): the omitted item points toward an effect on progenitors, not flat or negative. Judged: net statement overstated.
5. L06 A everywhere: the card itself flags it as trivial. Reasonable as "effect does not need the allele", with two caveats: (a) the held datum is gene-dosage (+/+, +/-, null), all genotypes without a mutant protein, so MWW/MSD are extrapolation; ADV372 L55, L57, L58 code those cells Tc/A (conditional or no datum); (b) an A of this kind has a different meaning than the A in L02/L03, yet it adds 8 to a reach comparison. Reasonable with caveat.
6. L07 DEL C (premise measured only in mouse null, ADV372 L72 "step"): reasonable. NSE C with a named reason (helix removed): supported. MWW/MSD C: reasonable, MSD labelled model-geometry only.
7. L08 MWW C not X: reasonable, but the rule has no code for "a held datum with the opposite sign"; the card itself calls this "the one cell where held data say the premise depends on the class". MSD U: unsupported (no reason, and no different data from SPL or FS which are C). SPL/FS/NSN/NSE C: reasonable by carry-over from the null mouse.
8. L09 X for DEL, MWW, MSD (no stop codon): reasonable. X for FS: a mechanism inference (ADV416 L72 labels it "a mechanism inference, not a measurement") extended from the single skip-derived stop at 138 to the whole FS class; the cited example is a splice-derived frameshift of c.410G>A, not a genomic frameshift allele. Reasonable but extended. SPL U: reasonable (not examined). OTH U: in-frame deletion, duplication and start loss have no stop to suppress, so X would be argued for part of the class; U is acceptable only because OTH is mixed.
9. L10 X for DEL (no pre-mRNA target), NSE (last-exon geometry), MWW (protein present): reasonable. NSN C is coded for the whole class although the cited extract supports applicability for 4 of the 32 alleles only (the card says so; the cell does not). FS C (lesion inside exon 7), SPL C (depends on aberrant product), MSD C (exon-edge case): inferences, reasonable.
10. L11 NSN/NSE C "only if NMD incomplete or a truncated product persists" versus FS/SPL U "product stability unmeasured": inconsistent. Both are unmeasured-product reasons. I judge FS/SPL U unsupported relative to the rule (Part 1 differences 3-4). DEL X: reasonable.
11. L12 "coded as L11 ... restricted to alleles that may keep WW1": the restriction is not applied in the grid (NSN C although some NSN alleles, such as the ones near residue 43 to 61 named in ADV416 L35-L36, may lie at or inside WW1; WW domain boundaries are not in the extract). Unsupported from the extract; evidence level 1 not checkable.
12. Evidence levels (L02 3, L06 3, others 2, L08 and L12 1): the matrix labels these an ordinal reading. L06 level 3 "lithium in the null mouse" is consistent with ADV372 L59. L10 level 2 (class measured only outside WWOX) is consistent with ADV416 L8. L12 level 1 not checkable.
13. In-class definition: the legend says mouse null and engineered null are "not in-class for the columns DEL excepted". Cards L03, L05, L06 and L07 then say "In-class: none", while L06 is evidence 3 on a null mouse and L02 counts a vector in the null mouse. See Part 4 sentence 6.

---

## Part 4. Absence sentences (section 6)

1. Reach matrix by allele class: "not found after" "applicab", "allele class", "reach", "strategy-by-class", "lever", "rescuab" over RESULT files in three folders. The strings are broad enough that many files would match; "not found" can only hold for a matrix of this kind, not for any strategy-by-class table. The cited extract itself holds two such tables (ADV372 generated table, strategies by classes N/Q/G/X/P/GN/NS; ADV412 L97-L103, replacement against levers by allele class). Section 0, listing prior art, was not in my input. Could be false: the same content in a .tsv/.csv/.json, in a non-RESULT file, or in a file using other words (for example "applies to", "which genotypes").
2. AMPAR antagonist in a WWOX-deficient preparation: the extract supports it for the slice paper (ADV372 L42, L60 list d-APV, carbenoxolone, a pannexin blocker and no AMPAR antagonist). The corpus search only covers lines that carry both a drug string and Wwox/WWOX on the same line, which misses tables, multi-line paragraphs and paper summaries that name the drug on one line and the model on another. Could be false: a paper or dossier row with "GYKI 52466", "talampanel", "AMPAR blocker" (not in the string list) or a drug name on one line and "Wwox mouse" on the next.
3. WWOX antisense or splice-switching experiment: consistent with ADV416 L69, which found no measured WWOX exon-7 skip, and with the two searches cited. The strings omit "splice-switching", "SSO", "gapmer", "exon skipping", "U7", "RNase H". Could be false: a morpholino knockdown of wwox in zebrafish (the held record contains a zebrafish arm, ADV412 L15) or any antisense used to reduce WWOX would satisfy "a WWOX antisense experiment" as worded; the sentence does not say whether knockdown counts. From outside the extract I also recall a natural-antisense lncRNA that carries the WWOX name; I could not verify it here, but if present the string "antisense" would hit.
4. Src-family inhibitor in a WWOX-deficient preparation: the filter removed lines that contain "never", "not" or "no", as the sentence admits; "can hide a true hit" is accurate. The required co-occurrence of WWOX with "treated/applied/administ" also misses "incubated", "pretreated", "blocked". Could be false: a line such as "PP2 did not abolish Tyr33 phosphorylation in WWOX-expressing cells" would be removed by the negation filter, and the L12 card itself cites an old (2004) cell co-IP study on Tyr33 phosphorylation, which could contain inhibitor arms (not verifiable here, and cells overexpressing WWOX are not WWOX-deficient).
5. Replacement vector on a missense background: supported by ADV412 L20 and L101-L102 ("never tested", "inference, not tested"). Could be false: the Steinberg 2026 patient-derived organoid lines (L02 card says WOREE and SCAR12 genotypes, "allele identity not stated in the text read"). If either line carries a missense allele, the vector was applied on a missense background. The sentence depends on an identity not read.
6. In-class WWOX datum for classes DEL, NSN, NSE, FS, SPL, OTH: internally inconsistent. The legend says null mouse and engineered null are in-class for DEL ("DEL excepted"); L06 gives evidence level 3 for lithium in the null mouse and L02 counts a vector in the null mouse; yet the sentence says none for DEL. Card L02 says "none for NSE to OTH", which leaves DEL and NSN outside the denial while the sentence denies NSN too. The "57-cell check" cannot be reconciled with the grid (6 classes x 11 counted lines = 66; 8 x 11 = 88; the ADV372 table has 11 rows x 7 columns = 77). Could be false: any human-derived line carrying a deletion or nonsense allele that received a drug or vector (the patient-derived organoids), if allele identity were stated in a paper not read.

---

## Part 5. Safety scan

- Dose, regimen, mg/kg, concentration, titre or exposure figure: none found in the matrix text. Borderline mentions, no amounts: "one neonatal administration" (L10 card, a mouse administration schedule); "neonatal intracerebroventricular AAV9" and "higher arm" (L02 card, route and arm label); "half-life 21 h against 3 to 4 h" (L11 card; protein half-life, not drug exposure); "6.3 percent of wild-type enzyme activity", "3.2 to 79.4 percent of wild type" (restored-activity figures, not doses). In the cited lines: "a neonatal, single, bilateral ICV dose" (ADV412 L16, no amount), "LD" and "HD" arms (ADV412 L18), "the fraction needed (about 6 percent) is carried from another enzyme" (ADV372 L32, a restored-fraction figure, not a dose), "regimen figures omitted" (ADV372 L59).
- Individual-level detail: none found. "patient fibroblasts, one donor line" (L11 card, from a published paper) and "G137E / c.410G>A, exon-edge" (L01, L10) refer to published and reference-genotype-class items; I found no sign linking to a named person. The Orchestrator may want to confirm that the G137E / c.410G>A and Q230P labels are public-edition reference-class items.
- Treatment advice: none found. Reading risk: the codes "A APPLIES" and the word "reach" could be read as clinical applicability; the portions I saw state hypothesis level only in the brief, not in the matrix text (section 0 not seen).
