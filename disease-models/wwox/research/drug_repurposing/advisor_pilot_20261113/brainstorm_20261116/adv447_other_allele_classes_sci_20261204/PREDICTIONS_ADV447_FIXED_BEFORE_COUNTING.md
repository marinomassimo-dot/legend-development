# ADV-447 predictions, fixed before any OTHER-class allele was counted (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Allele-class level only; counts as printed; no individual-level detail.

Honest timing note: before writing this file I had read the assignment, the ADV-423 matrix (OTH column: 2 lines reach, 9 of 11 coded U; the definition "in-frame deletion or duplication, start loss, non-coding"), the ADV-415 result (PIA S1: 6 patients "in-frame-containing"), and I had seen the held ClinVar extract only as a header and a row count (1,327 records; 1,038 single-nucleotide records, 79 deletions, 73 copy-number gains, 61 copy-number losses, 47 duplications; 200 pathogenic or likely pathogenic rows in the pathogenic file). I had not classified any record by consequence and had opened no cohort for OTH types.

Definitions (fixed now). OTH = any allele whose consequence is none of: whole-gene or multi-exon deletion (DEL), nonsense (NSN/NSE), frameshift (FS), canonical splice-site (SPL), missense (MWW/MSD). The ADV-423 text puts in OTH: in-frame deletion or duplication, start loss, non-coding. This task adds: synonymous and deep-intronic with a splice consequence, UTR variants, large intragenic duplications, mosaicism.

| # | Prediction | Basis |
|---|---|---|
| P1 | Among the 200 pathogenic or likely pathogenic ClinVar records of the held extract, 10 percent or fewer (20 or fewer) fall in OTH by the definition above. | Null-type alleles dominate WWOX-DEE tables (ADV-415: 15 of 34 classified patients N/N). |
| P2 | The commonest OTH type among those records is the small in-frame deletion or insertion; start-loss records 0 to 3; UTR records pathogenic or likely pathogenic 0 to 2; synonymous or deep-intronic records with a splice consequence 0 to 5. | Small in-frame events are what a short-read caller reports most; start-loss and UTR variants are rarely classified pathogenic without functional data. |
| P3 | Intragenic duplications and copy-number gains are common in the extract as a whole (more than 100 records) but almost none is pathogenic or likely pathogenic with exon-level extent printed (5 or fewer). | The extract lists 120 gain/duplication records, mostly spanning the fragile-site region of the gene. |
| P4 | Across the three held per-patient series (OLI, PIA, ALB) 10 percent or fewer of the printed alleles are OTH (at most about 5 of about 70 alleles), all of them in-frame events; no start-loss, UTR or synonymous allele is printed in any of the three. | PIA has 6 patients "in-frame-containing" but a patient with one in-frame allele has another allele of a different class. |
| P5 | No cohort prints a phenotype for the OTH class as a class; the phenotype statement for in-frame alleles is a per-patient clause or a pooled-with-null sentence. | ADV-415: classes were rebuilt by SCI from per-patient columns; no printed per-class table. |
| P6 | Mosaicism: no published WWOX case series reports a mosaic allele (0 entries). | Series are germline trio or panel based. |
| P7 | The one measurement that resolves the commonest type is a protein-level one (does the in-frame product accumulate and fold, or is it cleared), not an RNA measurement. | An in-frame event leaves the reading frame intact; splice effect is the exception, not the rule. |

Counterexample to P7 (named now): if the in-frame events found sit on an exon boundary or remove a splice enhancer, the first question is RNA, and P7 is refuted for that allele.

Two explanations for "OTH has the fewest lines" (named before analysis): (E1) the class is truly rare and heterogeneous, so no programme line was built for it; predicted observable: few alleles and no recurrent type. (E2) the class is under-ascertained because short-read pipelines and cohort tables code non-coding, start-loss and in-frame events coarsely or not at all; predicted observable: cohorts print a "not classified" or "other" stratum, or exclude non-coding variants by design. Counterexample to E1: a recurrent in-frame or start-loss allele in several unrelated families. Counterexample to E2: cohorts that sequenced non-coding regions and found none.
