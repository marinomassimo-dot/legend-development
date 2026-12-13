# ADV-615 (SCI): known-truth calibration of the residual-WWOX-RNA reading on GSE156243

Nothing here is medical advice. Public sources only; no individual-level data of any real person.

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
