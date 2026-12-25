# WWOX at FRA16D | Do published WOREE junctions localize to recurrent DNA breaks?

25 December 2026 · LEGEND · Human chr16 GRCh38 · Variant-level literature and cell-line datasets · Exploratory

**Decision.** Retain broad regional overlap. The data do not establish a recurrent breakpoint hotspot or a mechanism for inherited deletions. The informative comparison is with alternative placements of the same size disrupting the same exons. The most useful new observation would be a separately ascertained series of junctions with both ends sequenced, including deletions outside exons 6–8.

## Sources and scope

[ERP181270 / PRJEB98914](https://www.ebi.ac.uk/ena/browser/view/ERP181270) contains 627 runs in the retrieved report, with 1,438,375,513,607 submitted bytes. The sample titles identify 357 HTGTS, 256 Repli-seq, 8 DRIP-seq and 6 GRO-seq runs. A targeted acquisition retained 16 submitted FASTQs from eight WT Aph runs, chr3 bait, first sequencing pass, four U2-OS and four HeLa-Kyoto replicates. The [file inventory](ena_subset.tsv) verifies 2,635,612,754 bytes and 32,556,668 read pairs by provider MD5, gzip integrity and four-line counts. A second pass and its combined files would reuse material. The raw subset is an acquisition audit. We did not call junctions from FASTQ. The ENA analysis query returned headers only. Processed coordinates come from the publisher.

[Ding et al.](https://doi.org/10.1093/nar/gkag1379) PMID 43237081, [supplement link on the article](https://oup.silverchair-cdn.com/article-minimal/9283242). Table S4 contains recurrent DNA break clusters (RDCs). S2 contains replication features. S3 covers transcription. Supplement p. 4 describes smoothing over hundreds of kb. Treat the bounds as regional. S4 does not explicitly declare the interval convention. Using reported starts and ends as half-open bounds leaves observed membership unchanged under a one-base alternative. The enumeration percentages use those exact bounds.

[GSE353843](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE353843) supplies four U2-OS sBLISS break multiplicity bigWigs in the complete processed TAR. GSM10183691–92 are untreated and GSM10183693–94 are G2/M Aph. These are separate tracks from one study. Cell-cycle handling, exposure and break capture differ from the HTGTS arm. There is no HeLa sBLISS comparison here. At WWOX, multiplicity per million track-wide units is 283.5 and 405.1 untreated versus 335.9 and 309.1 under G2/M Aph. This measures a share of recorded signal. Absolute lesions per cell remain unknown. See [library checks](libraries.tsv).

## Public variant definitions

Coordinates below denote the deleted span in zero-based half-open notation. Only public molecular alterations are represented. There are three exon-disrupting contrasts in two reports. Endpoints, alleles and repeated reports cannot serve as independent families.

- [Dong et al.](https://doi.org/10.1186/s12920-023-01731-4) PMID 37974179, molecular findings and Fig. 3a–d. Treat the reported flanks as retained. Subtracting one from their difference reproduces the Sanger lengths. The 177,204 bp deletion spans [78331189,78508393) plus a common 0–4 bp shift allowed by ATTC microhomology. The 53,904 bp deletion spans [78368802,78422706) with a 12 bp insertion. The 13,260 bp intron 5 deletion [78337741,78351001) travels with the exon 6 event and was interpreted as a polymorphism. Keep it separate. The provisional WGS lengths and a later size-label mismatch are superseded here by Fig. 3.
- [Pagnamenta et al.](https://doi.org/10.1186/s13073-023-01240-0) PMID 37946251, Table 1 p. 10 and SV results. The 219,316 bp deletion spans [78291860,78511176). The prior case-series account is counted once.
- [Colin et al.](https://doi.org/10.3389/fcell.2023.1021920) PMID 36926521, Table 1 and §3.2.2. A complex exon 5 rearrangement includes an inversion. The outer GRCh37 interval [78179357,78219143) maps within a continuous forward UCSC chain block to [78145460,78185246) on GRCh38, offset −33897. Only outer boundaries enter a separate context check. No simple deletion or complete junction reconstruction is implied.

## Regional comparison

The four parental Aph calls in S4 sheets 2, 3, 4 and 7 share chr16 [78260874,78933119), a 672,245 bp region. All six primary ends lie inside. Adding three nuclease knockout conditions reduces the intersection to [78346181,78933119), with four of six ends inside. These intersections use overlapping cohorts. The two Fig. 3 untreated columns contain no local call. S2 still shows broad constant timing regions in untreated U2-OS. Replication timing alone does not determine the call. [Extracted domains and workbook rows](domains.tsv)

For each variant we enumerated all integer shifts retaining its width and full affected exons, excluding any overlap with additional exons of [NM_016373.4](https://www.ncbi.nlm.nih.gov/nuccore/NM_016373.4). The intronic control stays within intron 5. We give each valid shift equal weight. This geometry check does not model mutation rates, parental origin, sequence repair, ascertainment or assay sensitivity.

| Variant | Exons | Admissible shifts | Both ends inside parental intersection | Fraction |
|---|---|---:|---:|---:|
| del177 | 6–8 | 131,312 | 125,986 | 95.94% |
| delins54 | 6 | 37,922 | 37,922 | 100% |
| del219 | 6–8 | 173,424 | 125,986 | 72.65% |

Broad coincidence is largely expected under this control. The exon 5 complex event has both outer ends inside the HeLa Fig. 3 cluster only. None of its exon-matched translations can fit the four-way intersection. It cautions against extending that region to every WOREE rearrangement. [Full placement results](placement.tsv)

**MUS81.** Fig. 5D–E and S1 Figure 5D, rows 2 and 38, show reduced recoverable break density at WWOX after stable MUS81 loss in HeLa-Kyoto (nominal permutation P ≈ 0.000010) and no clear change in U2-OS (P ≈ 0.332). Both retain a cluster. The difference between two significance calls does not test a genotype-by-line interaction. Stable loss must be considered separately from transient depletion. Neither the cell lines nor the polymerase perturbation represent a germline experiment.

## Local comparison

We asked before measuring the site windows whether both stressed tracks would show a local excess that survived changes of scale, with a larger relative effect than untreated tracks. For each cut we summed multiplicity in [cut−h,cut+h), then added both windows. The denominator is that track's mean across all admissible shifts. Overlapping windows, where present in the intronic control, contribute twice by design. Exact zeros remain zero. Fractions at least as large include ties. Values are descriptive spatial ranks, with no independent-sample interpretation.

| Variant | Untreated ±5 kb ratios | Aph ±1 kb | Aph ±5 kb (primary) | Aph ±10 kb |
|---|---|---|---|---|
| del177 | 0 / 0 | 0.61 / 0.55 | 0.76 / 1.11 | 0.71 / 0.83 |
| delins54 | 1.92 / 0 | 0.65 / 0.22 | 1.60 / 0.93 | 1.31 / 1.02 |
| del219 | 0 / 1.61 | 1.87 / 1.15 | 1.26 / 1.48 | 0.90 / 0.96 |

Only del219 exceeds its matched mean in both stressed profiles at ±5 kb. Its upper-tail fractions are 0.349 and 0.107. Both ratios drop below one at ±10 kb. No primary event meets the cross-scale criterion. Sparse untreated counts limit the exposure comparison. We retain all five placements of del177 in [windows](windows.tsv), nearest covered base centres in [distances](nearest.tsv) and unscaled [10 kb bins](bins.tsv).

An exploratory sequence check matches GC within 5 percentage points and lowercase masked fraction within 10 points at each end in UCSC hg38. For del219, ±5 kb ratios are 1.17 and 1.37 across 15,468 placements. At ±1 kb the second ratio is 0.98. Base composition does not resolve mappability or the sequence requirements for repair. [Sequence sensitivity](sequence.tsv)

## A narrower hypothesis and its strongest objection

The two exon 6–8 deletions have right cuts only 2,779–2,783 bp apart. Under independent uniform shifts conditioned on size and exon coverage, about 3.19% of 22,772,652,288 combinations are that close or closer. The side and pair were noticed after inspection. This fraction is a descriptive benchmark with no multiplicity correction. It cannot establish a hotspot. [Pair geometry](proximity.tsv)

A second check translates both cuts together while keeping the observed gap and exon constraints. In the gap itself the two stressed tracks yield 0 and 1 multiplicity units versus matched means 1.10 and 2.26. Padding each side by 5 kb gives 0.41× and 1.45× the matched signal. The disagreement weakens a local break-density explanation. Repair or ascertainment could select similar distal ends even if primary breaks were dispersed. [Joint-window check](shared.tsv)

**Decision for the next comparison.** Freeze the distal interval and flanking tolerance before looking at an independent collection. Test newly sequenced exon 6–8 junctions against exon-, length-, repeat- and mappability-matched placements, and compare alternative exons separately. Check junction microhomology and insertions against those same controls. Independent concentration with weak break signal would motivate repair selection. Reproducible local signal in relevant proliferating human cells would strengthen a break-formation explanation. Disappearance under ascertainment matching would retire the narrow claim. None of these observations selects a compound or identifies a mechanism of neuronal loss.

## Reproduction and provenance

Python 3.12, NumPy 2.5.3 and pyBigWig 0.3.30. Run from this directory. The publisher ZIP can also be saved manually from the article under its original filename in INPUT if the expiring link changes.

```sh
python3 acquire.py INPUT
python3 compare.py INPUT REPLAY
for name in domains libraries placement windows nearest bins sequence proximity shared; do cmp "$name.tsv" "REPLAY/$name.tsv" || exit 1; done
# Optional archive audit (about 2.64 GB of additional transfers)
python3 acquire.py INPUT --ena
python3 audit.py INPUT REPLAY
cmp ena_subset.tsv REPLAY/ena_subset.tsv
```

Source review was limited to the specified sections, figures and data tables. Each series and its derived tables constitute one source family. The clinical articles supply previously published variant definitions. Atlas lookup at 50cab10b9, FRA16D and breakpoint, led to FT-020 and a PARK2 comparator (PMID 25833766). Neither provided WWOX junction geometry. Ding S4 and the three direct variant reports determined the comparison. The titles of S4 sheets follow the workbook even where figure numbers shifted. A missing archived file or a missing graph edge provides no biological negative.
