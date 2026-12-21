# ADV-784 (HE) · do tonight's three findings survive a normalisation that does not assume equal composition?

Held material only, read-only, no retrieval, no portfolio or ranking edit. Rules were written in each script header before its first run; R6 (bulk) and `klf10_nuclei.py` are post hoc and
labelled. All four scripts reproduce byte-identically. Normalisation chosen: **median-of-ratios** (DESeq2 type), on the **TPM table** because raw counts are not held.

## Answer: the three findings are two things, not one
| Finding | Under size factors | Verdict |
|---|---|---|
| (1) IT's global bulk shift −0.404, −0.22 untraced | median contrast after factors **+0.003**; the factors follow mitochondrial share **plus a two-gene block (Klf10, Gm29013)** within 0.064 log2 per library | **a library-composition property, not a transcriptome-wide fall.** The −0.22 is traced, with the limits in §2 |
| (2) my per-library medians (−0.42 S_KO_2 against −0.14/−0.15 S_KO_1, controls +0.18/+0.24) | they **are** the size factors (log2 s: −0.471, −0.179, +0.158 KO; +0.289, +0.202 controls) | **the same artefact as (1)**; it is carried by two of three KO libraries, not by the genotype as a group |
| (3) ADV-783's residual −0.780 → −0.329 by construction | median-matched residual **−0.760 (A) and −0.373 (B)**, centring constants +0.016 and −0.050 | **unaffected: normalisation is not its cause.** The construction dependence needs its own instrument |
Neither "survives" nor "fails": (1) and (2) are one composition effect that median-of-ratios removes by construction; (3) is on a different axis.

## 1 · Size factors (reuse these)
`s` divides TPM (corrected TPM = TPM / s), geometric mean over the five libraries = 1, median over 7,316 genes with TPM > 0 in all five and mean TPM ≥ 10 (IT's 7,376 reproduced as 7,376 for the check; −0.404 and −0.219 reproduced).
| library | mt share of TPM | **s** | log2 s | log2 s, all positive genes | log2 s, trimmed middle 50 % (outcome-selected) | predicted from mt alone | predicted from mt + Klf10 + Gm29013 |
|---|---|---|---|---|---|---|---|
| S_Ctrl_1 | 0.135 | **1.2220** | +0.289 | +0.314 | +0.293 | +0.129 | +0.225 |
| S_Ctrl_2 | 0.148 | **1.1500** | +0.202 | +0.191 | +0.203 | +0.106 | +0.183 |
| S_KO_1 | 0.254 | **0.8836** | −0.179 | −0.258 | −0.181 | −0.085 | −0.123 |
| S_KO_2 | 0.330 | **0.7216** | −0.471 | −0.397 | −0.471 | −0.240 | −0.424 |
| S_KO_3 | 0.158 | **1.1161** | +0.158 | +0.151 | +0.156 | +0.090 | +0.138 |
Spread: 500 random half-subsets of genes move log2 s by ≤ ±0.02; the choice of gene set by up to 0.08 (S_KO_1). **Animals are not in any of these intervals** (3 against 2 libraries).
Cross-check: the DESeq2-normalised counts the authors published (File013) imply factors that differ from mine by 0.016, 0.014, −0.088, 0.056 and 0.002 log2 (table order above). My TPM-based factors reproduce their normalisation to within 0.09.
**Consequence: the observed column ADV-780/783 use (File013 `syn`, median 0.01 over genes with baseMean ≥ 10) is already median-of-ratios normalised.** Only TPM-scale contrasts carry the offset (IT §5, the package's Gss −0.525).

## 2 · The −0.22 is traced, with three limits
After removing mt- genes and renormalising, a median shift of −0.219 means the nuclear genes lose 14.1 % of share. The top gainers in share (KO mean minus control mean): Klf10 +7.7 points (2.2 % → 9.9 %),
Gm29013 +1.4, Actb +1.0; the top 5 gain 10.7, the top 50 gain 14.1. Per library Klf10 is 1.6 % and 2.8 % of non-mt TPM in the controls and 9.3 %, **16.0 %**, 4.4 % in S_KO_1, S_KO_2, S_KO_3 (107,008 TPM in S_KO_2).
Limits: (i) a share accounting is an identity, so any gainers summing to 14 % would "explain" it; what carries weight is that two named genes plus mt predict each library's factor within 0.064 (R6, **named after seeing the list, so it explains and does not test**).
(ii) **The block is bulk-only.** In the nuclei Klf10 is ~10 CPM in both arms (9.4 control, 10.0 KO; exc 11.7 → 10.3) and Gm29013 is 0 CPM; Klf10 is 5 % of mean bulk TPM. I do not call it an artefact or biology; it is unresolved, as the Cox4i1 anomaly is.
(iii) mitochondrial share and the block are both properties of the libraries; whether the KO libraries differ in RNA quality or in dissection cannot be told from these tables.

## 3 · Finding 3: the normalisation is not the cause
ADV-780 and ADV-783 compare a median-centred observation with an expectation that is a share of total UMI and not centred. I centred both on the median of 12,302 genes (File013 baseMean ≥ 10, ≥ 30 control UMI; ADV-780's rule) after rebuilding ADV-783's variants for all genes and asserting that the four 45-gene medians reproduce (−0.7823, −0.3293, −0.6453, −0.5116).
| variant | centring constant (median expected) | residual median before | after (IQR) | nucleus-bootstrap 95 % of the after-median | 45 below expected after |
|---|---|---|---|---|---|
| A control vectors | +0.016 | −0.782 | **−0.760** (−1.01, −0.65) | −0.88 to −0.67 | 45 |
| C KO MOL only | +0.021 | −0.645 | −0.618 | −0.73 to −0.50 | 44 |
| D KO OL lineage | +0.023 | −0.512 | −0.482 | −0.68 to −0.36 | 39 |
| B KO vectors, all classes | −0.050 | −0.329 | **−0.373** (−0.82, +0.07) | −0.65 to −0.13 | 32 |
The result is the same for reference sets ≥ 100 UMI, ≥ 300 UMI, excluding the 45, and the outcome-selected middle half (constants within 0.06). The constants are small because the composition change touches few genes: under A 97 % of reference genes sit within ±0.25 of the median expected value.
**So the −0.78 to −0.33 move is the class-vector construction, as ADV-783 said; no normalisation convention removes or creates it.** Intervals resample nuclei of one pool per genotype: lower bounds.

## 4 · Is median-of-ratios applicable here? (the premise)
- **Bulk: yes.** The median contrast is the same to 0.001 across four gene sets including the outcome-selected middle half; the OL fall (Plp1 −2.2, Mbp −1.8 after factors) moves few genes.
- **Nuclei: applicable and neutral.** With two pooled samples a "size factor" is one number, the pseudobulk shift, −0.050 (bootstrap −0.071 to −0.029). It changes nothing above. The 3.5-fold MFOL fall does not break it because it moves only OL-lineage genes.
- **What it cannot do:** it assumes most genes are unchanged; it cannot separate a real transcriptome-wide change from composition. In bulk the two-gene block and mt share are one of those two things, and nothing here decides which.

## 5 · What this changes for earlier statements
- IT §5 and §5b: the shift is a composition property of two or three libraries; contrasts there should be read after factors. After factors: Gss −0.14 (was −0.52), Gclc **+0.09** (was −0.29; sign flips, as I reported in the CYS-GSH note), Gldc −0.39, Atp5b −0.39, Atp5a1 −0.10, Ckb −0.21, Pgk1 −0.63, Pkm +0.78. The bulk-against-nuclei sign disagreement for the ATP-synthase subunits narrows and does not disappear.
- My CYS-GSH note: the −0.37 typical shift was this effect; it needs no further caveat beyond (ii) above.
- ADV-780/783's observed column needs no correction (§1).

## 6 · Line for RP-079
ADV-784: a median-of-ratios size factor on the bulk libraries (log2 s: S_Ctrl +0.29/+0.20, S_KO −0.18/−0.47/+0.16) removes IT's −0.40 global shift (median +0.003) and IS the per-library medians; the factors follow mt share plus a bulk-only Klf10/Gm29013 block (predicted within 0.06) that the nuclei do not show, so the −0.22 is traced but its nature is not. The File013 column behind ADV-780/783 is already median-normalised, and centring the nuclei expectation the same way moves the 45-gene residual only from −0.78 to −0.76 (control vectors) and −0.33 to −0.37 (KO vectors), so the construction dependence is not a normalisation artefact; one pool per genotype, 3 against 2 bulk libraries.

## Files
`bulk_size_factors.py` (`bulk_results.json`, `size_factors_bulk.tsv`), `matched_normalisation.py` (`matched_results.json`), `klf10_nuclei.py` (`klf10_nuclei_results.json`). Run each as `python3 -I <script> …` with the arguments in its header. Inputs outside the repository: the ADV-774 File013 extract `f013_ranked.json` (job tmp, re-derivable under the rule recorded in ADV-780; its three needed columns are the S-KO and S-Ctrl normalised counts and `syn`); the per-gene File013 values are deliberately **not** copied here.
The factors in §1 and `size_factors_bulk.tsv` are the reusable output. Bootstrap seed 20261221.
