# ADV-560 result: PMID 43135548 (WWOX p.Phe237Leu, one Pakistani family), read and placed

SCI window, 2026-12-05. Own worktree. No mandate bound; no delegate; no outside contact beyond
read-only public records; SCI_CODEX untouched. Predictions fixed before the open questions were
checked: `ADV-560_predictions.md` (one of its two predictions was missed, see C2).

## 0 · Header (what was read, from where, and how deep)

- **Paper.** Shah et al., *Hum Mutat* 2026, e-published 2026-12-03. "Clinical and Genetic Insights of
  Developmental and Epileptic Encephalopathies With Intellectual Disability in Three Pakistani
  Families". Identifiers resolved and all three searched (check 1): PMID 43135548, DOI
  10.1155/humu-26-01001, PMC13831380 (`convert_article_ids`, 2026-12-05). Searched by PMID, DOI,
  PMC id, `Phe237Leu`, `F237L`, `c.711C>G`, title fragment and "Kohat" in tracked files, 2026-12-05:
  hits only in the census, the ClinVar table, `assignments.jsonl` and the assignment itself. No
  `files/` directory exists in this checkout. License CC BY 4.0 (PMC XML).
- **Depth: BODY TEXT READ (all sections, Table 1, all figure captions, supporting-information
  list). FIGURES NOT INSPECTED, SUPPLEMENT NOT OPENED.** Text came through the PubMed full-text
  tool. The figure images (pedigree 1A, chromatograms 3A, alignment 3B, ClinVar maps 4A/4B) sit
  behind a reCAPTCHA challenge page on the PMC host (2026-12-05, one request, route stopped); a
  Europe PMC full-text request timed out at 60 s (one request, not retried). The supplement is a
  `.docx` listing DEE genes (Supporting Table 1); not opened. Statements below that depend on a
  figure are marked FIGURE-ONLY and are not made.
- **Intake outcome (step 3): INTAKE NOTE, not a countable PAPER record.** Reason: a complete read
  needs every figure inspected (rule in the repository's memory of IT13 and the read-receipt
  route), and four figures could not be opened by a lawful route. No receipt recorded, no registry
  line, no growth counter. If a later window opens the figures (or the authors' own deposited
  images), the read can be completed then; nothing here needs to be redone except the figure column.
- **Other records read.** ClinVar VCV001026733 (public efetch, XML, 29,194 bytes, sha256
  `df8043d7…a82088`, 2026-12-05); PMC XML (127,864 bytes, sha256 `10a3f017…48615d`) for figure
  file names and licence only. Both live outside git (job temp folder), restricted to the owner.
- **Cost.** See the last line of this file (session census).

## 1 · Extraction, family A only (published family-level data; no individual identifiers kept)

| Item | What the paper states (body text) |
|---|---|
| Family | Four-generation pedigree, first-cousin consanguinity in the third generation (text) |
| Members | **One affected** individual. Genotyped in the text: the affected proband (homozygous), one parent and one unaffected sibling (both heterozygous). **The other parent: no genotype stated in the text** (FIGURE-ONLY whether sampled). Total numbers of unaffected members: not stated in the text (FIGURE-ONLY) |
| Segregation | Homozygous in the proband; heterozygous in one parent and in one unaffected sibling. With a single affected person this is consistent with recessive inheritance and does not test it |
| Seizures | Onset 8 months; generalized tonic-clonic; no seizure frequency, syndrome name, response to treatment or other types stated |
| Development / cognition | Developmental delay; intellectual disability graded **moderate**; "cognitive impairment" |
| Imaging, EEG | **None reported** (the Methods say only basic clinical assessment was possible) |
| Other features | Large skull with prominent forehead, short philtrum, thin upper lip, low hairline, deep-set eyes, thick and closely spaced eyebrows, broad nasal tip, small chin, strabismus, hallux valgus. No ataxia, nystagmus, hypertonia, microcephaly or retinal finding mentioned (the paper itself says nystagmus, hypertonia and microcephaly were absent) |
| Age | Adult, third decade, at evaluation |
| Variant | NM_016373.4:c.711C>G, p.(Phe237Leu), homozygous; Sanger-confirmed; genome build GRCh37 |
| Evidence the authors use | (a) Absent from ESP, 1000 Genomes, ExAC, HGMD and the Pakistan Genetic Mutation Database (gnomAD is named only in the filtering step; **no gnomAD allele count or frequency is given for this variant**); (b) in-silico: MutationTaster 1, PolyPhen-2 0.997, CADD 23.2, REVEL 0.83; (c) conservation: "highly conserved" across mammalian orthologs by Clustal Omega (FIGURE-ONLY, panel 3B; species not stated in the text); (d) segregation as above; (e) phenotype match by HPO similarity; (f) ACMG criteria named: **PM2, PP1, PP3, PP4 → "likely pathogenic"** |
| Functional or structural datum | **None.** No expression, stability, localisation, enzyme or modelling work; the Limitations say in vitro or in vivo studies are still required. The one mechanistic sentence ("would probably cause the protein to lose its normal shape and function") is an inference from conservation |
| Domain | The paper states only that the SDR domain lies in the C-terminal part and gives no residue range for it; **it does not place residue 237 in the domain.** Placement from held sources: the repository audit puts the SDR domain at "conventionally ~aa 121–330" (`analysis/wwox_missense_cma_degradation_audit_20260921.md` line 77) and another held quotation gives "aa #120–414" for the SDR/D3 tail (`analysis/sdr_missense_readout_assessment_20260920.md` line 70). Residue 237 is inside both |
| Other families | B (STXBP1 frameshift, de novo) and C (KCTD3 frameshift) are not WWOX and were not extracted |

## 2 · Checks (each with its label)

**C1. Numbering and nucleotide are coherent.** Residue 237 is Phe in the held AlphaFold model of
Q9NZC7 (`WWOX_Q9NZC7_AlphaFold.pdb`, residue 237 = PHE). The ThermoMPNN table in the repository is
0-based (position 0 = Met): its row 236 is Phe, i.e. residue 237 in 1-based numbering. A third
base C>G change in a Phe codon (TTC→TTG) gives Leu. No numbering trap.

**C2. The ClinVar entry is not the authors' own and not the authors' company (prediction missed).**
VCV001026733, **version 9** (the version the paper cites), created 2021-03-14, last updated
2025-10-05, i.e. before the paper. Five submissions, five different diagnostic laboratories (Labcorp
Genetics/Invitae, Athena Diagnostics, GeneDx, Breakthrough Genomics, Ambry Genetics), **all
Uncertain significance**; no submission by the Kohat group or by the company whose tool they used.
My predicted H2 (company submission, about two in three) was **wrong**. The records carry no
observed-case data, so whether any of the five cases is a DEE patient, or how the cases relate to
this family, is **not testable from the record**; there is no evidence of overlap. A second row
holds the same protein change from a different nucleotide change (c.711C>A, VCV001395159, single
submitter, Uncertain significance, 2022-07-06). One GeneDx comment cites PMID 25411445 (Mignot
2015, *J Med Genet*; held in the repository; its abstract mentions one missense allele and does not
name the residue); read here at abstract level only, so no statement is made about what it says on
codon 237. Internal inconsistency in the paper: Table 1 and the abstract call the variant "Novel"
while the same table says it is present in ClinVar; "novel" can only mean absent from the
literature and from the databases the authors name.

**C3. The authors' own criteria do not reach "likely pathogenic" (prediction confirmed).** This is
**my recomputation from the stated criteria, from my reading of the published rules; verify
against the guideline text before external use; it is not a classification of the variant.**
Stated: one Moderate (PM2) and three Supporting (PP1, PP3, PP4). Under the 2015 ACMG/AMP combining
table the Likely-pathogenic routes with one Moderate need at least four Supporting; under the
points scheme (Supporting 1, Moderate 2) the total is 5, in the VUS range (Likely pathogenic
starts at 6); with PM2 as Supporting (a later ClinGen recommendation) the total is 4. Additional
problems that are visible in the text alone: **PP1 (co-segregation) cannot be applied with one
affected person**; PP4 (phenotype specific for the gene) rests on a non-specific DEE and
intellectual-disability picture plus features not described for WWOX in the held registries
(large skull, strabismus and hallux valgus: not found after "macrocephal", "large skull",
"hallux", "strabism" in `registries/` and `analysis/`, 2026-12-05; the only hit is an unrelated
MLC1 note); PM2 has no stated gnomAD count. Reading: the claim is a **single-family
homozygous VUS-level report with authors' LP label**, plus a not-excluded second locus (the paper
reports no homozygosity-region or other-candidate filtering for family A; only the Methods'
general prioritisation).

**C4. Model-level context, computed here, a prediction and not a measurement.**
(a) In the AlphaFold model of Q9NZC7 (pLDDT 98.9 at residue 237), residue 237 has 26 Cβ neighbours
within 10 Å, against a protein median of 16.5; 84 percent of residues have fewer neighbours, so
it is among the more buried positions (a monomer model, one metric). (b) ThermoMPNN, the table
held in the repository (sign convention of `variant_structural_pipeline.md`: positive =
destabilising), gives F→L **+1.34 kcal/mol**, mean over the 20 substitutions at the site +1.88,
against a median of +0.86 over all 8,280 predictions. **Do not read this as evidence:** the census
(`wwox_missense_stability_census_20260922.md` line 739) records that ThermoMPNN ΔΔG has no
demonstrated relation to measured WWOX abundance and is inverted on the two best-measured alleles.
(c) Spatial neighbourhood in the same model, Cβ–Cβ distance to residue 237: Gln230 (the Q230P
residue) 9.6 Å; Leu239 (the L239R residue) 7.2 Å; Leu404 (the strictly required residue of the
GSK-3β docking motif 388–407 in the working model) 8.9 Å. **Proximity in a predicted monomer says
nothing about function**; it is recorded because three variants the repository works with lie
within about 10 Å of this one, and nothing is inferred from it.

**C5. Phenotype fit to the reference genotype class (class level only).** The working model treats
WOREE through SCAR12 as one continuum with genotype classes N/N, N/M and M/M (claims 008, 013,
017, 033). A homozygous missense is class **M/M**. At class level the reported picture (infantile
onset, moderate rather than profound intellectual disability, survival into adulthood) sits at the
milder end that the continuum allows and does not contradict the class. It does not discriminate
either: the picture is non-specific, EEG and imaging are absent, and the dysmorphology above is
not part of the held class description. Nothing in this file is pooled with any individual-level
record, and none is created.

## 3 · Placement: what changes where (proposals only; the four current files are not touched)

| Row | Now | Proposed after this read |
|---|---|---|
| Census, line 74 (Tier C table): `F237L` cDNA and ClinVar cells "—" | unresolved in the export | Fill with `c.711C>G`, VCV001026733 v9, Uncertain significance, five submitters, no conflicts, last update 2025-10-05 (CSV rows 1001 and 1152; the second row is c.711C>A, single submitter, Uncertain significance) |
| Census, line 441 ("NEVER TESTED on every axis") | NEVER TESTED | **Stays NEVER TESTED** on every protein, transcript and structural axis: the paper reports no such datum (C3). Add one attribute only: "clinically reported once (single homozygous proband, 2026-12-03; authors' LP; ClinVar aggregate VUS)" |
| Allele matrix `sci_allelematrix_20261204` (held on main) | class columns only; no per-variant row | **No change.** F237L belongs to class MSD (SDR missense) and no cell depends on it; the matrix file (`MATRIX_STRATEGY_BY_ALLELE_CLASS_ADV423.md`) names no F237 or Phe237 (grep, 2026-12-05) and names only Q230P, P252A, P282A and G137E as held examples |
| RP-015 premises | no measured stability datum for any SDR missense beyond the Q230P, P252A, P282A, G137E arms | **No new premise.** The paper reports none; C4 values are predictions and the census records that ΔΔG has no demonstrated relation to measured abundance |
| Variant-mechanism rows (decision named by the assignment) | F237L absent | **Does not enter as a measured variant.** It may be listed as a clinically reported, VUS-level SDR missense, a candidate for the matched-expression panel only if a later window chooses it (cost and value unmeasured here) |
| Working-model registry | none | None. A VUS-level single-family report does not change a claim; wait for a second report or a functional datum. **Dated 2026-12-19 (ADV-718): this is a deliberate non-registration, with revival triggers, and it is now findable in the census update of 2026-12-19 and on RP-008; reasons in `ADV-716_result.md`.** |

What the authors add beyond ClinVar: one more observation (a homozygous case with a named
consanguineous family and infantile-onset epilepsy) for a variant that five diagnostic
laboratories hold as VUS without phenotype or segregation text, and a conservation statement not
backed by a stated species list. They do not add function, stability or a second affected relative.

## 4 · Validation rule (assignment close)

- **Decision named:** whether F237L moves from NEVER TESTED to a clinically reported variant in the
  variant-mechanism rows, and whether RP-015 gains a premise.
- **Minimum useful result:** the answer to both, with the evidence depth stated. Reached: F237L
  gains a clinical-report attribute only; RP-015 gains no premise; intake at body-text depth with
  figures unopened.
- **GO action (if the host accepts):** fill the census cells by dated line (C2/§3), keep the
  NEVER TESTED verdict, and add F237L to the candidate list for the matched-expression panel only
  if the panel's choice rule admits VUS-level alleles.
- **NO-GO consequence:** nothing downstream changes; the census keeps two empty cells.
- **Inconclusive use:** the figure-dependent items (second parent's genotype, number of unaffected
  members, species in the alignment) stay open until the figures can be opened; they do not move
  any placement above.

## 5 · Limits

Body text through a tool, figures and supplement unread; ClinVar read once on 2026-12-05 and it
changes; gnomAD not queried. Public read-only requests made, no contact with any person or
service account: ClinVar efetch, PMC XML efetch, one PMC figure request (challenge page), one Europe
PMC request (timeout), PubMed metadata for PMID 25411445. ACMG rules
recomputed from memory of the published tables; structure values are predictions from a monomer
model; no individual-level data exist or were created; nothing here is medical advice, and no dose,
regimen or exposure figure of any drug appears.

**Cost (session_model_census.py --json, own project folder, at file close):** model claude-sonnet-5-5 on 37 of 37 turns, effort high on 37 of 37, first-turn context 32,340, peak context 113,392, cache creation 113,390, cache read 2,574,270, output 30,083; no delegate dispatched.
