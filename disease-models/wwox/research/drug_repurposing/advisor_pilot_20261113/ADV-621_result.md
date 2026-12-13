# ADV-621 (SCI, independent check): recount of the ADV-615 headline numbers

Nothing here is medical advice. Public sources only; no individual-level data of any real person.

## Question

Do the headline numbers of [ADV-615](ADV-615_result.md) hold when the same six public runs
(GSE156243, SRR12453540–45) are counted by a different route? The answer keeps or withdraws the
decision "GSE156243 is not a known *WWOX* RNA null".

## Pre-registration (written 2026-12-13, before any read was downloaded or counted in this window)

**Not blind.** The ADV-615 result, its counts table and two of its short scripts were read first.
The prediction is that the numbers replicate; the rules below fix what would count against that.

**Route (different from ADV-615).** Exact k-mer counting, no mismatches and no genome placement.
- Reference transcript: RefSeq NM_016373.4 from NCBI (ADV-615 used an Ensembl transcript and locus).
- A read is assigned to an exon-exon junction if it contains an exact 24-mer of the spliced
  transcript with at least 8 nt on each side of the junction; to the reference or edited allele if it
  contains an exact 24-mer spanning the cut site with at least 8 nt on each side.
- Alleles are also listed without assuming the edit: every sequence found between a left and a right
  flank of the cut site.
- Gene level: reads holding an exact 31-mer of the transcript, for *WWOX* and for expression-matched
  genes chosen from the deposited GEO count table by wild-type expression alone.
- Normalisation: primary = per million total reads; secondary = median-of-ratios over the matched
  genes counted here, and the deposited table.

**Match rules (fixed now).**

| Claim | Match | Mismatch |
|---|---|---|
| 1. KO/WT 1.35–1.53 | Primary estimate (exons 2–9 reads per million total reads, mean of 4 KO over mean of 2 WT) within 10% of 1.53, or the interval of my three normalisations overlaps 1.35–1.53 **and** the primary estimate is above 1.0 | otherwise |
| 1. conclusion "RNA retained, not null" | ratio above 0.35, or at least one KO library not below the lower WT library (the ADV-615 rule) | ratio at most 0.35 and all four KO below both WT |
| 2. edit | the only frequent non-reference KO allele is a single T insertion at the cut site, and translating it gives a stop at codon 15 | any other allele or codon |
| 2. guide swap | the WWOX-row sequence is absent from the *WWOX* locus and present in the AAVS1 (*PPP1R12C*) locus, and the AAVS1-row sequence is in *WWOX* exon 1 next to a PAM | any of the three fails |
| 3. reads per library | each count within 10% of the reported one; also reported: same gate outcome (allele identity: no more than 1 reference read per KO library and no edited read per WT library; median canonical junction below 10 in at least one WT library) | counts outside 10% are written as number mismatches even where the gate outcome is the same |
| 4. library sizes, 12.4 GB, 14.6 GB | read counts and file bytes within 10% | otherwise; 14.6 GB (a record of one window's transfers) is "cannot-check" unless a log survives |

A claim whose step needs a tool that is not installed is reported as cannot-check. Nothing is installed.

---

## Results (added 2026-12-13, after the pre-registration above was committed as `5009e827c`)

### In short

**The decision stands: GSE156243 is not a known *WWOX* RNA null.** The KO/WT ratio replicates
(1.54 against 1.53). **One headline is wrong: the knockout is not a single +1 T edit.** Every KO
library carries two edited alleles, **+T and +TTTT**, in similar proportion. ADV-615 searched only for
the reference and the +1 T sequence, so it reported about half of the reads at the site.

### What was done

- The six FASTQ files were fetched again from ENA (12,391,912,328 bytes); byte lengths match the
  server, read counts match the NCBI run table, and the three MD5 values the ENA report returned
  (runs 40, 44, 45) match. The report failed for the other three.
- Exact k-mer counting on NM_016373.4 ([ADV-621/](ADV-621/): `build.py`, `count.py`,
  `extract_site.sh`, `site.py`, `summary.py`, `guides.py`, `table.py`; per-library numbers in
  [ADV-621/per_library_counts.tsv](ADV-621/per_library_counts.tsv)). Reads are not committed.
- Matched genes: 400 drawn from 1,119 with wild-type mean 0.8–1.25 times that of *WWOX* in the
  deposited table. Against that table the *WWOX* k-mer count is 0.83–0.95 per library (Pearson 0.995).
- **Added after the pre-registration:** a read-by-read listing of the cut site; a tally with short
  anchors (7 nt left, 5 nt right); the zoom on the paper's Sanger panel.

### Claim by claim

All rows are a WWOX datum (engineered hESC-derived organoids, 2 WT and 4 KO libraries).

| # | Claim in ADV-615 | Reported | Obtained here | Verdict |
|---|---|---|---|---|
| 1 | KO/WT, exons 2–9, total reads | 1.53 | **1.54** (1.49 matched-gene size factors; 1.54 table totals) | match |
| 1 | KO/WT, deposited gene table | 1.39 / 1.35 | 1.39 / 1.35 (same table, same route) | match |
| 1 | RNA retained, not null | no KO below lower WT | 0 of 4 KO below the lower WT | match |
| 1 | Percentile among matched genes | 86th of 1,399; 5th–95th 0.66–1.78 | from reads: 90.8th of 400 (5th–95th 0.66–1.72); table: 86.7th of 1,236 | match (inside central 90%) |
| 2 | Edit is +1 T, stop at codon 15 | one allele | **two alleles: +T (stop codon 15) and +TTTT (stop codon 16)** | **mismatch** |
| 2 | Guide rows of Table EV3 swapped | swapped | WWOX-row sequence: exact in *PPP1R12C* (AAVS1), no exact match in *WWOX*. AAVS1-row sequence: exact in *WWOX* exon 1, PAM CGG | match |
| 3 | Reference reads at the site | WT 17, 18; KO 0, 1, 0, 0 | WT 17, 17 (short anchors 17, 18); KO 0, 1, 0, 0 | match |
| 3 | +1 T reads | KO 10, 8, 11, 8 | 10, **7**, 11, 8 (short anchors 10, 8, 11, 8) | three match; KO2 12.5% low under the fixed rule, exact with short anchors |
| 3 | Reads over the site per KO library ("8–18") | 10, 9, 11, 8 | **23, 16, 26, 19** | **mismatch** (+TTTT omitted) |
| 3 | Median canonical junction | WT 10, 6.5; KO 15.5, 19, 18.5, 10.5 | WT 9.5, 6.5; KO 15, 19.5, 17, 9.5 | match (all within 10%) |
| 4 | Library sizes | 34.4–47.2 million, 86 nt | identical in all six, 86 nt | match |
| 4 | 12.4 GB of FASTQ | 12.4 GB | 12.39 GB | match |
| 4 | About 14.6 GB transferred | 14.6 GB | no log survives; 12.39 plus one 2.18 GB file is 14.58 | cannot-check |

Secondary figure, not a headline: the exon 1 KO/WT ratio is 1.10–1.14 here against 0.94–0.98 (outside
10%). Exact matching and a per-base depth with the inserted base removed are not the same measure; the
pre-registered reading "no step at the edited exon" still holds (1.14 / 1.54 = 0.74).

### The two alleles

| inserted T | WT1 | WT2 | KO1 | KO2 | KO3 | KO4 |
|---|---|---|---|---|---|---|
| 0 (reference) | 17 | 18 | 0 | 1 | 0 | 0 |
| +1 | 0 | 0 | 10 | 8 | 11 | 8 |
| +4 | 0 | 0 | 13 | 7 | 15 | 11 |

- Reads start at different positions, so these are not copies of one molecule. No read with +2 or +3.
- The paper's own Figure EV1C (expanded-view PDF, page 2) shows the same thing: clone KO1 has +TTTT on
  one allele and +T on the other; clone KO2 has +TT and +T.
- **All four KO libraries carry the KO1 pair; none shows +TT.** So the KO libraries behave as one
  edited genotype, not two clones (inference: the deposit does not name the clone per library, and a
  wrong figure trace would also explain it).
- The ATG itself is intact: the insertion is 15–16 nt after its A (position ambiguous inside the T
  run), within the guide that overlaps the start codon.
- ADV-615's prediction P6 ("indel in at least 90% of KO reads") still holds: 83 of 84 pooled. Its
  count "37 of 38" left out 46 reads.

### What holds

- (WWOX datum) Both frameshift alleles are transcribed, 37 (+T) and 46 (+TTTT) reads pooled, with a
  premature stop at codon 15 or 16, and total *WWOX* RNA is not lower than wild type. The authors
  report no protein by western blot (not re-checked here).
- (WWOX datum) The level cannot serve as a scale for residual function, as ADV-615 said.
- ADV-615's open point "an allele that is not transcribed would be invisible" is closed for this
  genotype: two distinct alleles are read, in similar proportion.

### What does not hold

- "The edit is one extra T", and "allele identity readable at 8–18 reads": the depth at the site is
  16–26 reads per KO library.
- "The two clones cannot be told apart": the figure gives them different alleles.
- Listing only the expected alleles as a way to read an edit. It counts what it is told to look for.
- (ADV-615 structure gate) "one WT library below 10 spliced reads per junction": the gate fails here
  too, but three libraries sit below 10 (WT1 9.5, WT2 6.5, KO4 9.5), so the depth floor is tighter
  than it looked.

### Rival explanations

- RNA not lower: the stop sits close to the start codon (weak decay, hypothesis), compensation
  (hypothesis), cell composition (hypothesis), or chance with two WT libraries. Not separated here.
- KO libraries all of the KO1 type: mislabelled Sanger traces, or KO2 organoids carrying a different
  genotype from the KO2 stem-cell trace (hypothesis).

### Limits of this check

Not blind: ADV-615 was read first. Same six runs, so a fault in the deposit is shared. Exact matching
drops reads with sequencing errors. No standard aligner was used or installed.

### Decision this changes

- **Keeps** "GSE156243 is not a known *WWOX* RNA null", and with it: no request for private exon-level
  data on a level-against-null reading. ADV-615's four thresholds are unchanged.
- **Changes** how the knockout is described: two frameshift alleles (+1 and +4), one genotype across
  the KO libraries. Anyone citing it should not write "+1 T".
- For any later allele question: list every sequence found at the site before counting expected ones.

### Next step

None needed for the decision. If the clone assignment of the four KO libraries ever matters, ask the
authors; not started.

### Reproduce

Work directory `w/` with `sra/` (six FASTQ, `fetch.sh`), `ref/` (NM_016373.4 GenBank record,
`mane.fna.gz` MANE v1.5 RefSeq RNA, GRCh38 `wwox_locus.fa` = NC_000016.10:78097000-79215000,
`aavs1_locus.fa` = NC_000019.10:55089000-55119000), `geo/` (the deposited count table), `out/`. Then
`build.py w`, `count.py w`, `extract_site.sh w`, `site.py w`, `summary.py w`, `table.py w`,
`guides.py w/ref`, each run with `python3 -I`.
