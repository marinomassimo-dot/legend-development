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

---

## Correction by ADV, 2026-12-19T03:25Z — four of this note's five claims were already in the census

**ADV wrote this note without reading the census section it claimed to correct.** The retraction is
dated in the census itself; here is what it costs.

| claim above | status |
|---|---|
| the phenotype class is 46,XY DSD, not DEE | **already in §3.3, in bold** — *"NOT oncology, NOT neurology"* |
| conflicting ClinVar, discordant predictors, single case, a second homozygote reported without neurological disease | **already there**, and §3.3 draws that counterweight more sharply than this note did |
| "the six are not six comparable measurements" | **already the census's conclusion**: *"a different tissue, a different phenotype, n=1, no statistic. Q230P ≠ P47T ≠ G372R ≠ A141T ≠ P252A."* |
| "the §3.3 gap is closed" | **misread the gap.** §3.3 says *"Read `full-text` in this act"* and the manifest carries receipt `FTR-20260811-42082822-01`: the paper was read and receipted in August. What the deployment lacks is the **stored artifact** — exactly what ADV-668's file sweep reported |
| the recorded "no statistic" is contradicted by the Figure 1 caption | **stands. This is the one real correction**, and it lands precisely where both instruments said they are blind |

**The receipt is not owed after all, and must not be written.** The ledger refused it twice, correctly:
the manifest pins `7dba7f1de567…` for the article artifact while ADV's re-download is
`e01808b978997b3c…`, and the declared figure artifact is absent. **A re-downloaded copy is not the
artifact the August receipt was written against**, and recording a new receipt against it would assert a
chain that does not exist. The paragraph above headed "Owed, and named rather than skipped" is withdrawn.

**Why this happened, since it is the fourth time tonight.** ADV read the source before reading the
repository's own record of that source, then presented what the record already held as new. The rule
that would have prevented all four: **before writing a correction, read the target — the file, not its
title, and the section, not the grep hit.** The programme's own standing method says a duplicate check
is by content; ADV applied that to other actors' work all evening and not to its own.
