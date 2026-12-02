# ADV-369 result: a collaborator-ready measurement brief for the RNA outcome of c.410G>A (SCI, 2026-12-02)

Hypothesis level. Not medical advice. WWOX c.410G>A (p.Gly137Glu) is an allele class; no individual-level detail. No dose, regimen, concentration or exposure figure of any drug appears in this folder. No outside contact beyond plain public requests with a generic client name; no spend; nothing installed. No external report was involved, so no report hash applies. Predictions were fixed before any sequence was read: `PREDICTIONS_ADV369_FIXED_BEFORE_ANY_SEQUENCE.md` (committed 9100e4b25). One disclosed prior: the ADV-368 SpliceAI value for this allele was read before that file was written.

## Decision first

1. **The brief exists and is complete enough for a laboratory decision to be an execution step**: `COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md` (stand-alone: no internal row identifiers, no individual detail; it can be handed over as it is). What a laboratory still has to do is choice of host, reading the vector map, ordering synthetic DNA and its own primer and specificity checks; none of that is a design question.
2. **The minimum that separates exon 5 skipping from a cryptic acceptor** is a minigene with native flanks (insert 1,175 nt) read with a vector-anchored primer and the exon 4 or 6 primer pair A, at single-nucleotide fragment resolution, plus Sanger of every band. The reason is a computed fact: the AG that the variant itself creates (c.410-411) is a cryptic acceptor whose product is only 2 nt shorter than normal (pair A: 226 against 228), which no gel shows. Skipping (121) is easy to see; the cryptic product is the one a gel-only assay would miss.
3. **A new computed fact that bears on RP-037 and on every "G137E protein" arm**: skipping exon 5 puts a TAA stop at codon 138, one codon after codon 137 (codon 137 becomes Ala, GCA, from c.409 plus the first two bases of exon 6). The product is a 137-residue N-terminal fragment at best and a predicted NMD target (535 nt from the last junction; rule, not measurement). A stop made by a frame shift is not a point nonsense change: suppression or read-through at it continues in a shifted frame and cannot give wild-type WWOX. So an aberrant RNA outcome would move G137E out of the protein-directed arms and would not enter it into the suppressor-tRNA or read-through class as a rescuable allele.
4. **The held design was thinner than the assignment's duplicate check said.** `missense_splice_reclassification_risk_20260921.md` section 6 (Tier 1 and Tier 2, lines 288 to 312) already outlines an exon 4-5-6 minigene and carrier RT-PCR with an NMD block. What it lacks, and this brief adds: primers, amplicon table for every outcome, frame and stop for every outcome, controls, assay ranking, resources and the decision tree. The assignment's grep (minigene appears only for other alleles) missed this file because it uses the word "cassette" in the G137E sentence. Recorded as a correction, not a conflict.
5. **P1 stays UNMEASURED.** Nothing here is an RNA result.

## Prediction scoring (failures first)

| # | Prediction | Outcome |
|---|---|---|
| P-E | all four ClinVar alleles at c.410/c.411 alter "the same first-base acceptor position class" | **WRONG AS WRITTEN.** c.411 is the second exonic base, not the first; the same file called it the second-base control, so the sentence contradicted itself. What was not predicted and was found: only G>A creates an AG (c.410-411); G>T, G>C and c.411G>T do not (`receipts/intron_cryptic_and_minigene.txt`, last block) |
| P-A | frame shifted +2; first stop within 40 codons of codon 137 | **Met**, more tightly than predicted: stop at codon 138 (TAA, last base c.414), codon 137 = Ala |
| P-B | both WW domains retained; at most about 180 residues | **Met**: 137 residues (the WW2 domain is held as residues 51 to 101, PDB 1WMV, ADV-365 premise P5) |
| P-C | NMD by the 50 to 55 nt rule | **Met by arithmetic**: 535 nt from the remaining 8|9 junction; not a measurement |
| P-D | (no prediction of the c.412 stop) | stop at codon 162 (TGA); 568 nt from the last junction |
| nominal sizes | pair A 218, 111, 216; pair B 473, 366, 471, 384, 277, 294, 187 | **All met**, recomputed by the same size function at the nominal layout (`receipts/primers_amplicons.txt`, last block). Sizes for the real primers differ (A 228, 121, 226) only because the primers moved to real sequence, as the file's section 6 declared |
| section 0 | exon lengths 107, 65, 58, 179, 107, 89, 186, 265, 189 reproduce | **Met**: 9 of 9 lengths and spans from the Ensembl transcript; exon 1 differs in untranslated length only (held 5' UTR 460 or more, Ensembl 124: the held table is ClinVar-derived across transcripts; no bearing here) |
| P-F | positive control c.516+1G>A gives the skipped band; S318L normal | decision rules, to be scored by the executing laboratory; S318L is in exon 8, so it is a backbone control (section 5 of the brief) |

## What it changes in LEGEND, row by row (internal; not in the collaborator brief)

| Item | If RNA normal | If RNA aberrant (skip, or cryptic acceptor) | Note |
|---|---|---|---|
| P1 (ADV-365 premise map) | a folded Gly137Glu protein is the object; premise state: MEASURED in the host used | MEASURED splice lesion in the host used; the allele leaves the protein-class lever table | host and construct qualify the statement: a minigene is not the endogenous allele |
| RP-015 (variant mechanisms; G137E class E of the lever table) | the G137E arm of the matched-expression panel opens (cDNA constructs; the panel then reads H4 against H5) | the G137E arm closes to a comparison with a null-like product; class E stands | the panel's cDNA arm is read only if RNA is normal |
| RP-037 (suppressor tRNA, class E) | no change | G137E does not enter as a rescuable allele: the stop at codon 138 arises from a frame shift (section 3 of Decision first) | RP-037's own wording concerns point nonsense alleles and exon 9 escape alleles |
| RP-057 and RP-058 (SCI_CODEX mandates) | the G137E arm of either mandate text may run, as the held cross-links already say | the G137E arm does not run; the Q230P arm is unaffected | both rows already state the dependence (cross-link of 2026-12-02) |
| ADV-358 (matched panel), ADV-359 (R1, H4 to H6), ADV-363 (2 by 2) | G137E arm becomes a valid comparator | G137E arm becomes a null comparison | ADV-359's exon geometry (Gly137 is 22.1 angstrom from the GSK-3beta segment) is not touched here |
| RP-054 and other strands | none | none | |

No dated line was added to any portfolio row: the assignment names none, and ADV decides rows.

## Method and checks

- **Held table reproduced from an independent source.** Ensembl REST (transcript ENST00000566780, cDNA, exons, genomic segments, 2026-12-02): 9 of 9 held exon lengths and spans; exon 5 at chr16:78,164,183 to 78,164,289 as held. The wild-type base at c.410 and c.411 is G, and codon 137 is GGG.
- **Computations** (`receipts/`, stdlib, `python3 -I`): `exon_table_check.py`, `products_and_ptc.py`, `primers_amplicons.py`, `intron_cryptic_and_minigene.py`; outputs as `.txt` (several tables per file, so not `.tsv`) and `exon_table_check.tsv`; segment sha256 in `intron_cryptic_and_minigene.txt`.
- **Blind recompute** (`delegate_blind/`, one delegate, sonnet, effort high asked; read back below): it received only the coding sequence, the exon table and the six primer sequences; it reproduced every amplicon size (33 cells), every first-stop codon, protein length and stop triplet, and every distance to the last junction. Its own assumptions are stated in its file: the exon table was taken as given, NMD not computed.
- **Public resources checked 2026-12-02** (each carries date, query and corpus in the brief, section 6): Cellosaurus HEK293T CVCL_0063; ATCC CRL-3216 page title "293T"; Human Protein Atlas WWOX "RNA cell line distribution: detected in all"; Addgene 32485 pSpliceExpress (Kishore 2008, PMID 18930792, DOI 10.1016/j.gene.2008.09.021, resolved by PubMed esummary); Cellosaurus search `WWOX` returned 27 entries (four "HAP1 WWOX (-)" entries; supplier and edit not stated in the returned fields); UCSC `snp151Common` for exons 4 to 6 (one common variant in exon 6, rs11545029 at chr16:78,386,878 = c.535, `avHet` 0.495, observed A/C/G/T; the label "missense" is the track's function field; the reference base G matches the coding sequence).
- **Negatives, each with date, query, corpus.** PubMed 2026-12-02: `WWOX AND (Gly137Glu OR G137E OR "c.410G>A") AND (splicing OR "exon 5" OR minigene OR RT-PCR)`, 0 hits; `WWOX AND ("exon 5" OR "exon five") AND (skipping OR splicing)`, 3 hits (PMIDs 38407561 and 22071891, the held splice papers M-2 and B-1; 25403906, held in the paper registry, not opened for this question); `WWOX AND minigene`, 2 hits (39101447, the held exon 2 minigene of c.172+1G>C; 32669614, a trans-acting splicing-factor study listed in the held splice census, no WWOX allele). Held files: 27 files in `disease-models/wwox` contain the string `c.410G>A`; of those, one outlines the minigene (see Decision first 4) and none holds a primer or an amplicon table. A cell line carrying c.410G>A: not found after Cellosaurus search `WWOX` (27 entries, none described as carrying it), 2026-12-02. A vector map or insert-size limit for pSpliceExpress: not read (the page text states neither).
- **Numbers carried from elsewhere, with labels.** SpliceAI maximum delta 0.02 and BDGP acceptor 0.81 to 0.58: ADV-368 result, step 1, table "The target next to the controls", row "WWOX c.410G>A" (the units are scores for one variant; species human). "6 of 11 controls with SpliceAI below 0.2 aberrant": ADV-368 step 1 summary table, row "All controls", column "SpliceAI below 0.2" (units are variants from published papers, 24 of 26 in one gene, species human). The held outcomes of c.516+1G>A, c.517-2A>G and S318L: `splice_allele_rna_evidence_20260922.md` section 1.1, M-2 and M-3, and `missense_splice_reclassification_risk_20260921.md` (patient RNA at abstract level; not minigene results).
- **Clause 5 (discriminated or only investigated).** In the follow-on (brief, section 9) the RNA readout discriminates "splice lesion against missense protein"; the G137E cDNA protein arm shares the preparation but does not test the splicing question and carries no predicted outcome for it ("investigated only").

## Limits

- Amplicon sizes cover the coding sequence only; primer specificity against the whole transcriptome was not run; Tm values are a nearest-neighbour estimate; the vector map was not read, so vector-anchored primers are specified by role only.
- The calibration (ADV-368) is dominated by one gene; the sizes are certain, the outcome is not.
- NMD status is the 50 to 55 nt rule, not a measurement; a minigene cannot test it.
- The rs11545029 phasing marker is a catalogue entry (UCSC `snp151Common`), not a verified genotype of any cell line.
- No Codex dossier was opened; SCI_CODEX was not contacted; the frozen RP-045 prediction and the sealed ADV-174 and ADV-175 material were not touched; no mandate was bound or touched; mandate_watch not touched.
- Derived-view check (`repurposing_view.py`) not needed: no card, receipt row or ranking input was added.

## Cost (session_model_census.py on this window's transcript and the delegate's; the project folder also holds many older transcripts, which are not this job)

Own window: 49 turns, model claude-sonnet-5-5 on every turn, effort read back "high", peak context 190,478 tokens, cache read 5,283,143, cache creation 179,772, output 67,026 (at the time of the check, before this file was written). Delegate (blind recompute): 5 turns, claude-sonnet-5-5 and effort high as asked (read back), peak context 31,185, cache read 93,365, output 7,625. No paid service; no spend.

## Files

`PREDICTIONS_ADV369_FIXED_BEFORE_ANY_SEQUENCE.md`, `COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`, `RESULT_ADV369_SCI_20261202.md` (this file), `DELEGATE_BRIEF_BLIND_RECOMPUTE.md`, `delegate_blind/` (`RESULT_BLIND_RECOMPUTE.md`, `compute.py`), `receipts/` (four scripts, `exon_table_check.tsv`, `products_and_ptc.txt`, `primers_amplicons.txt`, `intron_cryptic_and_minigene.txt`). Third-party raw files (Ensembl JSON and sequence, UCSC and Cellosaurus JSON, HPA JSON, Addgene and ATCC pages) are not copied into the repository; segment hashes are in `intron_cryptic_and_minigene.txt`.
