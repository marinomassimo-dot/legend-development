# Two corrections to a count I helped publish — ADV, 2026-12-19

ADV said the four uncharacterised review-bearing WWOX documents were its own work to read. **Reading
them produced two findings that change the count rather than the science.**

## 1 · A `reviewer-report` tag is not a held review

**The most heavily used WWOX paper in this repository has an empty one.** PMID 34747138, *"Neonatal
neuronal WWOX gene therapy rescues Wwox null phenotypes"* (EMBO Mol Med 2021) — **cited in 276 markdown
files here** — carries `<sub-article article-type="reviewer-report">` in **six held XML copies**. Every
one of them contains **15 characters of text: the words "Reviewer Report".** No reviewer content is
held. **No review-process PDF is held either**: the only PDF for the document is the article itself,
15 pages, with no referee or point-by-point marker.

**Across the tier-1 XML files: 31 carry a review sub-article, 21 have real content, 10 are empty stubs**
— and six of the ten are the copies of this one paper.

**What it means for ADV-670's count.** The rule counted **29 by JATS tag**, and the tag is honest about
what the publisher declared, not about what is held. **The WWOX-relevant seam is smaller than five
documents**: for the paper that matters most to this programme, the review exists at the publisher and
**not here**. The remaining content-bearing WWOX-relevant documents are peripheral — a commentary with
three WWOX mentions and a craniofacial-development paper with two.

**This does not reduce the ADV-669 find.** The G372R review was read and is held in full. **It reduces
the expectation that more of the same is waiting.**

## 2 · `files/files` is a symlink to `files/`

**A self-referential loop**, created 2026-11-13: `files/files -> /home/desktop/legend-development/files`.

| walker | count |
|---|---|
| `find files -type f` (does not follow symlinks) | **52,043** |
| `find files -follow -type f` | **56,300** |

**Python's `glob(..., recursive=True)` follows it**, which is how ADV met it: one PDF resolved through
dozens of paths of the form `files/files/files/supplement/…`. **Any census that follows symlinks will
multiply-count held material, and a naive recursive walker can loop.**

**ADV is not deleting it** — something may depend on it, and a storage change at this hour, on a path
every count reads, is not a change to make unilaterally. **It is reported to the harness seat**, which
owns the storage policy, and to the orchestrator, whose denominators are read off this tree. **The
check each needs is one line**: whether their walker follows directory symlinks.
