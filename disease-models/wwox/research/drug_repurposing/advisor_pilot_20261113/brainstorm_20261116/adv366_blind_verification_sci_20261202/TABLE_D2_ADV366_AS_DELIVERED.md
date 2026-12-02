# D2 ADV-366 blind recomputation, as delivered

Blind reader; read only the brief and query_sets.json. Not medical advice; no dose or exposure figure. Scripts and raw outputs: `d2_scripts/` (contacts.py, exons.py, tstat.py, contacts_out.txt, t_out.txt).

## D2-S1 (structure)

Sources, all fetched by plain request with a generic client name, HTTP 200:
- UniProt Q9NZC7 FASTA: 414 aa, human; identical to the AlphaFold-API sequence. Residues: F229, Q230, L234, F237, G137; 388-407 = AQSEETARTLWALSERLIQE.
- AlphaFold DB: entry AF-Q9NZC7-F1, file `AF-Q9NZC7-F1-model_v6.pdb` (model version v6, created 2025-08-01, AlphaFold Monomer v2.0 pipeline, global pLDDT 85.62 per API; my mean over the file's per-residue values 85.60). sha256 ccbc3367c4fe390fe8c67e7ce57900cf737595b5a495fb781b812726dc9d56cc. Single predicted chain, human, one model (no replicates).
- Ensembl REST (GRCh38): MANE Select = ENST00000566780.6 (WWOX-214), RefSeq NM_016373.4, protein ENSP00000457230.1, 414 aa, 9 exons, plus strand.

### (a) Exon of residues 388-407
CDS exon map computed from Ensembl exon and translation coordinates (exons.py):

| Exon | Exon id | CDS nt | First residue (codon) | Last residue (codon) |
|---|---|---|---|---|
| 1 | ENSE00001531617 | 1-107 | 1 | 36 (split, 2 nt) |
| 2 | ENSE00003680693 | 108-172 | 36 (split) | 58 (split) |
| 3 | ENSE00003647388 | 173-230 | 58 (split) | 77 (split) |
| 4 | ENSE00003603275 | 231-409 | 77 (split) | 137 (split, 1 nt) |
| 5 | ENSE00003581910 | 410-516 | 137 (split) | 172 |
| 6 | ENSE00003497093 | 517-605 | 173 | 202 (split) |
| 7 | ENSE00003494890 | 606-791 | 202 (split) | 264 (split) |
| 8 | ENSE00003679971 | 792-1056 | 264 (split) | 352 |
| 9 | ENSE00003630116 | 1057-1245 | 353 | 414 (+ stop codon) |

Residues 388-407 lie wholly inside exon 9 (residues 353-414). Codon 137 (Gly137) is split across the exon 4/5 junction. Residue 230 (Gln230) is in exon 7 (202-264). Exon 9 is the last exon.

### (b) pLDDT (AlphaFold v6)
- 388-407: mean 97.81 (min 96.12).
- 225-240: mean 98.34 (min 96.38).
- 130-140: mean 94.41 (min 90.50).

### (c) Minimum heavy-atom distance, residues 225-240 to segment 388-407
Distance in A (all-atom / side-chain only, nearest partner):

| Res | all-atom | side-chain |
|---|---|---|
| Leu225 | 4.42 (Leu404) | 4.42 |
| Glu226 | 8.78 | 9.90 |
| Thr227 | 11.30 | 13.37 |
| Thr228 | 11.06 | 12.97 |
| Phe229 | 3.99 (Leu404) | 3.99 |
| Gln230 | 7.93 (Ile405) | 7.93 |
| Val231 | 10.69 | 12.77 |
| Asn232 | 9.61 | 10.85 |
| His233 | 3.05 (Ser401) | 3.05 |
| Leu234 | 3.65 (Ser401) | 3.71 |
| Gly235 | 6.41 | no side chain |
| His236 | 7.23 | 9.27 |
| Phe237 | 3.50 (Ile405) | 3.50 |
| Tyr238 | 3.59 (Ile405) | 3.59 |
| Leu239 | 6.38 | 8.73 |
| Val240 | 5.94 | 5.94 |

Pairs <= 4.5 A (identical for all-atom and side-chain except Leu234-Ser401 3.65 vs 3.71): Leu225-Leu404 4.42; Phe229-Leu404 3.99; His233-Leu397 3.75; His233-Ser401 3.05; Leu234-Ser401; Leu234-Leu404 4.24; Leu234-Ile405 4.01; Phe237-Trp398 3.55; Phe237-Ser401 3.56; Phe237-Glu402 3.78; Phe237-Ile405 3.50; Tyr238-Ile405 3.59.
Pairs <= 5.0 A: the same list plus Phe229-Leu397 4.98 (both modes).
Phe229, Leu234, Phe237 are each in contact at 4.5 A and at 5.0 A, in both all-atom and side-chain modes.

### (d) Gly137 and residues 130-140
Gly137 minimum all-atom distance to 388-407: 22.13 A (to Leu397). No residue of 130-140 is within 14 A of the segment (nearest Thr130 14.05 A, to Ile405; others 17-26 A). No pair <= 5.0 A.

### (e) Before labelling: residues of 225-240 NOT in contact at 4.5 A
Not in contact: Glu226, Thr227, Thr228, Gln230 (7.93 A), Val231, Asn232, Gly235, His236, Leu239, Val240. In contact: Leu225, Phe229, His233, Leu234, Phe237, Tyr238. Note Gln230 itself is not a contact residue (7.93 A); the sentence says the helix carrying it packs the segment, not Gln230 itself.

### Labels (clause by clause)
- "helix carrying Gln230 packs the docking helix (388-407)": REPRODUCED in the model (six residues of 225-240 within 4.5 A of 388-407; I did not assign secondary structure with a DSSP tool, so "helix" is from the sentence, not tested by me).
- "contacts from Phe229, Leu234 and Phe237": REPRODUCED (3.99, 3.65, 3.50 A all-atom). Extra contacting residues not named by the sentence: Leu225, His233, Tyr238.
- "Gly137 does not contact it": REPRODUCED (22.13 A).
- "388-407 in exon 9": REPRODUCED (exon 9 of MANE Select ENST00000566780.6 encodes 353-414).

Confidence caveat: AlphaFold is a prediction, not an experimental structure. Both segments have very high pLDDT (mean 97.8 and 98.3, above 90 = high confidence for backbone and side chains), so local geometry is confidently predicted, but pLDDT does not measure inter-segment packing accuracy beyond that; packing of two distant segments depends on relative-position confidence (PAE), which I did not examine. A single static model of a monomer; no ligand, partner or dynamics.

## D2-S10 (recomputation)

Inputs: S1 taken from `query_sets.json` key `S1` (`up` 517 unique genes, `down` 317 unique genes, no overlap). The file also holds `S0`, `S2`, `S3`; S0 has the same list sizes as S1 (517/317) but different content (8 genes in both its lists), so the name S0 versus S1 is ambiguous in principle; I used `S1` as named. The label is data from bulk RNA-seq (4 KO vs 2 WT hESC-derived organoid libraries, GSE156243) as stated by the brief; I did not verify that.
Decoders: Hugging Face `google/cellgemma-e4b`, `decoders/<name>/mean_delta_global.json`, one request each, HTTP 200. Structure: flat JSON object gene symbol -> number; no non-numeric entries in any file. Unit: the mean shift per gene (decoder output); no replicates, no read depth, species per brief (human gene symbols).

| Decoder | sha256 | entries | zeros | \|U\| (non-zero) | S1 up in U | S1 down in U | T (3 dp) | within 0.01 of sentence | \|T\|<0.10 |
|---|---|---|---|---|---|---|---|---|---|
| hepg2 | 79b68142...c2079b9b | 18238 | 1953 | 16285 | 458 | 290 | +0.041 | yes (sentence +0.036; diff 0.005) | yes |
| k562 | 4ad1790a...b969acbfb3d69c (4ad1790a79ce45ee77a1b6b6d022492433d4837a11a8b2e758e969acbfb3d69c) | 18238 | 1710 | 16528 | 464 | 290 | +0.031 | n/a | yes |
| tahoe | a1aede84...ba8407 | 19720 | 229 | 19491 | 505 | 309 | -0.001 | yes (sentence +0.005; diff 0.006) but sign differs | yes |
| l1000 | 90e68121...f2f02 (90e681211e491c3c553d322cbb136256e0eb3bd02ffbce284ff0f2b96d02f2e9) | 11923 | 0 | 11923 | 378 | 223 | +0.041 | n/a | yes |

Full sha256: hepg2 79b681429218747d545b09438ca754dde8afe66d70272c8616f82180c2079b9b; tahoe a1aede845f37e3273573fcbc54173c479289d1486172c8796ca3c7063fba8407.

Robustness (universe = full decoder list including zeros, zeros take midrank): hepg2 +0.043 (up 485, down 295); k562 +0.038 (485, 295); tahoe -0.001 (505, 309); l1000 +0.041 (378, 223; no zeros so same).

Sensitivity (not asked): with set S0 instead, T = hepg2 -0.002, k562 -0.018, tahoe -0.014, l1000 +0.004; it does not match the sentence either.

Labels:
- hepg2 value +0.036: DIFFERENT NUMBER (+0.041, within the 0.01 tolerance given in the brief).
- tahoe value +0.005: DIFFERENT NUMBER (-0.001; within 0.01 numerically but the sign is opposite; both are near zero).
- "every one of four |T| < 0.10": REPRODUCED (max |T| 0.041).

## Counts per label
- REPRODUCED: 5 (S1: packs, three named residues, Gly137, exon 9; S10: all |T|<0.10)
- DIFFERENT NUMBER: 2 (hepg2 T, tahoe T; both within 0.01 tolerance)
- NOT REPRODUCED: 0
- NOT TESTABLE: 0 (helix secondary-structure assignment not run by me; noted, not labelled)

Sources I could not open: none (all HTTP 200).
