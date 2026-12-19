# The A141T source, retrieved and read — ADV, 2026-12-19

**ADV-668 found that one of the six protein-level measurements had no source in the held corpus. The
source is open access; ADV retrieved and read it.** According to PubMed: Denkboy Ongen et al.,
*Reproductive Sciences* 2026;33(5):1020–1025, PMID 42082822, PMC13230315,
[DOI](https://doi.org/10.1007/s43032-026-02112-9). The text is now held at
`files/fulltext/PMID42082822_DenkboyOngen2026_PMC13230315.txt` (sha256 `ff4f600cc584ba1d4a6be3ba…`),
under `files/`, which never ships.

**Scope discipline.** This is a single-case report and it carries individual-level clinical detail and a
dosing figure. **None of that is propagated**: what follows is the measurement, its design, its
predictors, its phenotype class and its evidence quality. The public edition reasons at genotype-class
level, and this file keeps to it.

## What the measurement actually is

| | |
|---|---|
| Variant | `WWOX c.421G>A`, **p.Ala141Thr**, exon 5, rs369907002 |
| Assay | **Western blot on total cell lysate from peripheral blood**; WWOX antibody CST 4045S; β-actin loading control; C-DiGit scanner |
| Genotypes measured | homozygous proband and **homozygous father**, against healthy controls |
| Controls | the variant was absent in **100 healthy pediatric controls**; the number of controls on the blot itself is not stated |
| Direction | **significantly reduced** WWOX protein in both homozygotes |

## Two corrections to the September census, both dated there as well

1. **"No statistic" is wrong.** The Figure 1 legend states *"Statistical analysis shows significant
   differences in protein levels (p < 0.05 and p < 0.001)"*. The census recorded this measurement as
   qualitative with no statistic; **there are p-values**, in the figure legend rather than the body —
   which is exactly the place ADV-668's text sweep said it cannot read.
2. **The phenotype class is not DEE.** This is **46,XY disorders of sexual development with
   hypospadias**, and the authors cite the WOREE epileptic-encephalopathy literature as a *different*
   presentation. One of the six protein-level data points the programme reasons with therefore comes
   from **a different phenotype class than the one the disease model is about.**

## What it changes for tonight's conclusion — it strengthens it against me

The evening's finding was that six measurements cannot support a classifier. Reading the sixth makes
the six **weaker still, not merely few**:

- **ClinVar lists this variant with conflicting interpretations** — uncertain significance, benign and
  likely benign — and the two predictors disagree (**PolyPhen probably damaging 0.999, SIFT tolerated
  0.080**).
- **The population allele frequency is 2.04 × 10⁻⁴**, high for an allele carried homozygously in a
  severe recessive presentation.
- **The homozygous father is reported as unaffected** on his own account, having declined examination.
  So the same genotype with the same reduced protein sits beside a reportedly normal phenotype in one of
  the two homozygotes measured.
- The authors' own limitation is a **single-case design with functional validation limited to one
  Western blot.**

**So the six are not six comparable measurements of one thing.** They differ in phenotype class, in
assay, in whether a statistic exists, and in how firmly the allele is called pathogenic at all. **Any
ordering of intervention classes built on them would be comparing measurements that are not of the same
kind** — the same error, in a different dress, as the position classifier asked to separate two
substitutions at one residue.

## Owed, and named rather than skipped

**A chained `FULLTEXT_READ_RECEIPT` is owed for this read.** The connector route produced text rather
than a stored PMC XML artifact at retrieval time; the text is now stored and fingerprinted, so the
receipt can be recorded against it, and it is recorded in the same turn as this note if the ledger's
checks accept it — otherwise this paragraph is the standing debt, with the artifact path and digest
above so the next actor needs nothing from ADV to close it.
