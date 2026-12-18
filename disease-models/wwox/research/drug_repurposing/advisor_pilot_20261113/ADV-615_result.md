# ADV-615 (SCI): known-truth calibration of the residual-WWOX-RNA reading on GSE156243

Nothing here is medical advice. Public sources only; no individual-level data of any real person.

> **Correction 2026-12-13 ([ADV-621](ADV-621_result.md), independent recount).** The knockout libraries
> carry **two** edited alleles, +T (stop codon 15) and **+TTTT** (stop codon 16), not one +1 T. Reads over
> the site per KO library are 16–26, not 8–18, and the figure's two clones have different allele pairs.
> The KO/WT ratio, junction medians, library sizes and the decision are confirmed. The text below is
> unchanged.

## Question

In the public *WWOX* knockout dataset GSE156243 (human cerebral organoids, knockout with a known
edited exon, versus wild type), what do exon-level and intron-level reads do (coverage upstream and
downstream of the edited exon, intron/exon ratio, evidence of nonsense-mediated decay or of an
alternative start)? Can that pattern serve as a reference to read "residual RNA versus a known null"
in other datasets?

## Pre-registration (written 2026-12-13, before any read was downloaded or aligned)

**What was known when this was written.**
- GEO series record: 4 KO and 2 WT libraries, week 15, one parental hESC line (WiBR3); only gene-level
  supplementary files. SRA: six single-end runs, about 8.3 GB together.
- PMID 34268881, methods, Fig EV1 and Table EV3: CRISPR/Cas9, sgRNA targeting exon 1
  (`GTCACCAATCCTGTCCCTAG`); two clones (KO1, KO2); Sanger shows inserted nucleotides near the end of
  exon 1 and a premature stop from the frameshift; WWOX protein undetectable by western blot.
  Poly-A selected stranded library, 75 bp single-end.
- **Not looked at:** the *WWOX* row of the deposited count table, any *WWOX* RNA value or qPCR in the
  paper or in earlier repository notes, and any read.

**Consequence for the meaning of "known truth".** The known truth here is the DNA edit and the loss of
protein. It is **not** a known absence of RNA: no exon and no promoter is deleted, and a premature stop
this close to the start codon is a position where nonsense-mediated decay is expected to be weak
(hypothesis, from general mechanism).

**Predictions** (depth per exon normalised to uniquely mapped reads; KO/WT = mean of 4 KO over mean of
2 WT; "downstream" = canonical exons 2–9).

| # | Prediction |
|---|---|
| P1 | Downstream exons keep RNA: pooled exons 2–9 KO/WT between 0.5 and 1.5 |
| P2 | No KO-specific step at the edited exon: (exon 1 KO/WT) divided by (exons 2–9 KO/WT) between 0.5 and 2.0 |
| P3 | The canonical exon 1–exon 2 junction is still used in KO (its share of exon-2 acceptor junction reads at least half of the WT share) |
| P4 | Intronic reads are a small share in this poly-A library; the *WWOX* intron/exon depth ratio differs between KO and WT by less than 2-fold |
| P5 | No KO-only alternative first exon spliced into exon 2 or later (no such junction with 3 or more reads in KO and none in WT) |
| P6 | Reads over the cut site carry the indel in at least 90% of KO reads and in none of WT reads |

**Decision rule.**
1. The dataset is a usable **RNA-null reference** only if exons 2–9 KO/WT is at most 0.35 **and** all four
   KO libraries lie below the lower WT library. Otherwise it is not an RNA-null reference.
2. A level reading is interpretable at all only if the two WT libraries agree within 1.5-fold on the
   pooled downstream depth, and the *WWOX* KO/WT ratio is placed inside the distribution of KO/WT ratios
   of expression-matched genes (a ratio inside the central 90% of that distribution counts as
   "not different from a typical gene").
3. An exon/junction **structure** reading (skipping, new donor or acceptor) is usable only if the median
   canonical *WWOX* junction carries at least 10 spliced reads per library.
4. A request for private exon-level data elsewhere is supported by this calibration only for the
   readings that pass here, with the coverage they needed here as the minimum to ask for.

Small numbers: 2 WT and 4 KO libraries (at most two clones of one parental line). Indication only.

---

## Results (added 2026-12-13, after the pre-registration above was committed as `fdbfe933b`)

### In short

The knockout keeps its *WWOX* RNA. Edited-allele RNA is read at 1.35 to 1.53 times the wild-type level
(the range is the normalisation), with the canonical junctions in use. **This dataset is not a
"known RNA null" and cannot calibrate "residual RNA versus null".** It calibrates something else: a
protein-null allele can show a normal *WWOX* RNA level, so the level alone cannot argue for residual
function.

### What was done

- Six runs (SRR12453540–45, single-end, 86 nt, 34.4–47.2 million reads each), 12.4 GB of FASTQ from
  ENA; every file passes `gzip -t` and the read counts match SRA. About 14.6 GB were transferred in
  all (one file arrived corrupted and was fetched again).
- No standard aligner: the auto-mode check refused the installation of alignment tools, so reads were
  placed with a small matcher written for this task ([ADV-615/](ADV-615/): exact-seed recruitment,
  then placement with up to 3 mismatches on the canonical transcript ENST00000566780 and on the
  GRCh38 locus, then a two-block placement for joins and indels). Scripts and the aggregate counts
  table [ADV-615/per_library_counts.tsv](ADV-615/per_library_counts.tsv) are committed; reads are not.
- Check of the matcher: its *WWOX* exonic read count per library is 0.81–0.92 of the authors'
  deposited gene count, Pearson 0.993 over the six libraries (it uses one transcript only).

### Changes from the pre-registration

1. The guide sequence quoted above is wrong: see "Side finding". The edit is at the start codon, not
   "near the end of exon 1".
2. Depth is normalised to total reads, not to uniquely mapped reads (no genome alignment); two other
   normalisations are shown.
3. The inserted base of the edited allele is removed before placement, in every library alike.
4. A pile-up filter for intronic reads was added after seeing a look-alike sequence inside intron 8.
5. The expression-matched genes come from the deposited gene table, not from this matcher.

### Numbers (label: WWOX datum, engineered hESC-derived organoids, 2 WT and 4 KO libraries)

**The edit, read from the RNA.** One extra T at chr16:78,099,795 (GRCh38), between codons 5 and 6;
the new stop is codon 15, in exon 1 (reference protein: stop at codon 415). Reads with the exact
reference or edited sequence across the site:

| | WT1 | WT2 | KO1 | KO2 | KO3 | KO4 |
|---|---|---|---|---|---|---|
| reference | 17 | 18 | 0 | 1 | 0 | 0 |
| one-base insertion | 0 | 0 | 10 | 8 | 11 | 8 |

**Exon depth, KO/WT** (mean of 4 over mean of 2; repeat-unmasked positions):

| normalisation | exon 1 | exons 2–9 pooled |
|---|---|---|
| total reads | 0.98 | 1.53 |
| deposited total counts | 0.98 | 1.53 |
| median-of-ratios size factors | 0.94 | 1.49 |

Per exon, total reads: 0.98, 1.18, 1.45, 1.26, 2.69, 0.95, 1.64, 1.68, 1.62 (exons 1–9). Exon 5 rests
on few reads and is not interpreted. With total-read normalisation all four KO libraries are above both
WT libraries on exons 2–9 (0.353–0.500 against 0.243 and 0.290 depth per million reads).

**Background.** In the deposited gene table *WWOX* KO/WT is 1.39 (total counts) or 1.35
(median-of-ratios), the 86th percentile of 1,399 genes with similar wild-type expression (their 5th–95th
percentile: 0.66–1.78 and 0.64–1.73). *WWOX* is not in the authors' deposited up or down lists.

**Junctions and introns.**
- Exon 1 to exon 2: the canonical donor is used in all KO libraries (11–17 reads; WT 11 and 12).
  Exon 1 to exon 3 (exon 2 skipped): 7 reads in KO against 57 canonical, 1 against 23 in WT. Too few to
  test.
- Reads continuing from exon 1 into intron 1: KO 2, 2, 9, 8; WT 5, 3. At the other exon ends, 0 or 1.
- Intronic reads after the pile-up filter: 3.6–4.6 per million in KO, 3.0 and 3.7 in WT. Relative to
  exonic reads they are 0.33–0.49 in KO and 0.38–0.55 in WT (KO/WT about 0.83). Their uniqueness in the
  genome is not verified.
- No alternative first exon: no join into exon 2 or later with 3 or more KO reads and none in WT. The
  few "unexplained upstream" reads at exon 4 that were inspected carry exon 2–3 sequence with errors.
- Median canonical junction per library: WT 10 and 6.5; KO 15.5, 19, 18.5, 10.5 spliced reads.

### Predictions and decision rule, scored

| Item | Outcome |
|---|---|
| P1 downstream KO/WT 0.5–1.5 | **Not met**, narrowly: 1.49–1.53. No loss; if anything higher |
| P2 no step at the edited exon | Met: 0.98 / 1.53 = 0.64 |
| P3 canonical exon 1–2 junction kept | Met |
| P4 intronic reads a small share; ratio within 2-fold | First half **not met** (a third to a half of exonic reads, uniqueness unverified); ratio met |
| P5 no KO-only alternative first exon | Met |
| P6 indel in at least 90% of KO reads | Met pooled (37 of 38; WT 0 of 35); KO2 alone 8 of 9 (89%) |
| Rule 1, usable as an RNA-null reference | **No** |
| Rule 2, level reading interpretable | Yes: the two WT agree within 1.19-fold, and *WWOX* is inside the central 90% of matched genes, so "not different from a typical gene" |
| Rule 3, structure readings usable | **Not cleared**: one WT library has a median of 6.5 spliced reads per junction, below 10 |

### What holds

- (WWOX datum) A frameshift with a premature stop at codon 15 leaves *WWOX* RNA at least at wild-type
  level in these organoids, while the authors report no detectable protein (western blot).
- (WWOX datum) Allele identity is readable from public short reads at this depth: 8–18 reads across
  the site per library.
- (WWOX datum) This design can tell a halving from the usual gene-to-gene scatter only just: 0.5 lies
  below the 5th percentile of the matched genes (0.64–0.66). Smaller changes are not resolvable.

### What does not hold

- Using this knockout, or "RNA present", as a scale for residual function.
- Reading the 1.4–1.5-fold excess as up-regulation: it is inside the spread of ordinary genes.
- Any statement about nonsense-mediated decay of *WWOX* transcripts in general. A stop at codon 15 is a
  poor position to test it; a stop further downstream is not calibrated here.
- Intron retention from raw intronic read counts in this gene.

### Rival explanations for RNA that is not lower

1. The stop is close to the start codon, where nonsense-mediated decay is weak (hypothesis; general
   mechanism, not tested here).
2. Transcriptional compensation (hypothesis).
3. The knockout organoids differ in cell composition, and bulk RNA averages over it (hypothesis; the
   paper reports altered populations).
4. Chance with two wild-type libraries.

The data do not choose among them. Also not settled: every KO library shows the same one-base
insertion, so the two clones cannot be told apart, and an allele that is not transcribed (for example a
large deletion on the second chromosome) would be invisible to RNA.

### Decision this changes

- **A request for private exon-level data in order to read "residual *WWOX* RNA level against a known
  null" is not justified by this calibration.** There is no RNA-null anchor, and the one known
  protein null has a normal level.
- **A request is justified only for an allele question** (which allele is transcribed, which junctions
  it uses). Pass/fail thresholds to fix before receiving anything:
  1. at least 10 reads covering the variant or the affected junction per library (proposed after seeing
     these data);
  2. median canonical junction at least 10 spliced reads in every library (pre-registered; here 34–47
     million poly-A reads of organoid gave 6.5–19, so ask for 50 million or more, or a targeted assay;
     the figure of 50 million is an extrapolation);
  3. at least two comparator libraries agreeing within 1.5-fold (pre-registered);
  4. a level counts as different only outside the central 90% of expression-matched genes
     (pre-registered), and is never read alone as a statement about protein.
- A dataset to calibrate the **null** side is still missing: it needs a deletion of the transcript or of
  its promoter, or a premature stop in a position where decay is expected, with reads.

### Side finding: the two guide sequences in Table EV3 appear swapped

(WWOX datum, PMID 34268881.) The sequence on the "WWOX sgRNA" row, `GTCACCAATCCTGTCCCTAG`, is not in
the *WWOX* locus. The sequence on the "AAVS1 sgRNA" row, without its `CACCG` overhang
(`CATGGCAGCGCTGCGCTACG`), is in *WWOX* exon 1 over the start codon, and the insertion found in the
reads is at its expected cut site. Anyone re-using the guide should take it from the second row. The
paper's conclusions on the knockout are not affected by this.

### Next step

Nothing is needed for this question. If the null side matters for a decision, the next action is a
search for a public *WWOX* dataset with reads and a transcript-removing lesion; not started.

### Reproduce

Layout used: a work directory `w/` with `sra/` (the six FASTQ files), `ref/locus.txt` (Ensembl GRCh38
chr16, 100 kb before to 2 kb after *WWOX*, soft-masked) and `ref/locus_coords.txt` (start and end),
`out/`, and `../wwox_lookup.json` (Ensembl `lookup/symbol/homo_sapiens/WWOX?expand=1`). Then
`recruit.py w`, `analyse.py w`, and from `w/`: `report.py out/result.json`, `final.py` (needs the
deposited count table as `table.tsv`), `geno.py`.
