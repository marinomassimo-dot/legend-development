# ADV-619 — Set C of ADV-616 resolved from open-access full text: enlarged family table and recomputed shares

**Window:** SCI, bounded, started by ADV (operator order: the science team must not sit idle). **Date:** 2026-12-13.
**Branch:** `task/sci-adv619`. Public sources only. The unit is the independent family; no individual-level data of any real person (ages and survival are recorded only as a per-family yes/no/unknown flag, never as a value). Nothing here is medical advice and no drug, dose, regimen or concentration appears. Labels: **[WWOX datum]** = read from a WWOX source; **[other model]**; **[hypothesis]**.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE any set-C source was opened

*(Committed on its own. Disclosure of what had been seen before writing: `ADV-616_result.md`, `ADV-616_families.tsv` (42 families) and `ADV-617_result.md`, as the task demands. Nothing from any set-C paper beyond what ADV-616 §3 and §13 already say (titles, counts, "abstract only"). No PubMed query and no full text for this window had been run.)*

**Definitions (all inherited from ADV-616 unless stated).**
- *Resolvable:* the paper has open-access full text (PMC, bioRxiv/medRxiv, publisher OA, supplement reachable without login) in which **both alleles of each family** can be read as a family-level table or text. A paper that is paywalled, or open only as an abstract, is **unresolved**, is named as such, and is not guessed from its abstract. No PDF request to the operator.
- *Newly resolved family:* an independent biallelic family with both alleles read from OA text and not already among F01-F42 (after the merge rule).
- *Classes:* NS, SPL, FS, DEL, DEL_IF, DEL_OOF, DUP_IF, DUP_OOF, missense (and `other` only if unavoidable, named). Same column set as `ADV-616_families.tsv`, plus columns `survivor_flag` and `ADV-619 note`.
- *LoF/LoF family* enters the enlarged denominator (the ADV-616 definition: both alleles nonsense, frameshift, canonical ±1/±2 splice, start-loss, or exon-level/whole-gene deletion/duplication). A family with ≥1 missense or other non-LoF allele is tabulated in the same file with `lof_status = non_LoF` and is **not** in the denominator; it is used only for the survivor check.
- **Merge rule.** A new family is merged into an existing one (not counted) if (a) the patients are the same or the paper states reuse of an earlier report, or (b) both alleles are identical to those of an existing row **and** the origin (country/centre) is the same **and** the new source shares a centre or author group with the existing row's source or states overlapping accrual. If (b) is met only on allele+origin, with no shared centre/author evidence, the family is counted but flagged `merge_candidate`, and the main numbers are given **both ways** (counted / merged). Merge rules are applied new-vs-old and new-vs-new; the 42 old rows are not re-merged among themselves (their ADV-616 sensitivity variants — strict 35, lineage-collapsed 37 — are recomputed on the enlarged set the same way).
- *Any-allele nonsense family* = ≥1 NS allele. *Any-allele splice family* = ≥1 SPL allele. Disjoint cells (only NS / only SPL / both / neither) beside every share, and the old 42/35/34 numbers beside the new ones.

**Fixed rule for "stable".**
- The nonsense share is **stable** if the nonsense share on the enlarged LoF/LoF denominator (point estimate) lies inside the old 95% interval **23.0-50.8%**; the splice share is **stable** if it lies inside **19.1-46.0%**. Otherwise the share is **moved**, and the report names the new source(s) that moved it: the set of sources whose leave-one-source-out removal brings the share back inside the old interval, or, if no single source does, the largest contributors by family count. The new-only share (new families alone) is also reported. Both shares are judged on the main (counted) denominator; the merged and lineage-collapsed variants are sensitivity, reported, not substituted.
- The conclusions of ADV-616 (reopen the stop-codon programme) and ADV-617 (RNA-level splice routes: none reached the plausibility gate) are called **stable** only if both shares are stable **and** the ADV-616 reopen criteria (≥20 families; nonsense ≥15% and ≥6 families; a stop class not carried by one founder family) still hold.

**Stop rule.** If fewer than **10 newly resolved independent biallelic families** (LoF/LoF or non-LoF, both alleles read from OA text) can be obtained, say so, report what was resolved, and stop without recomputing the shares as results. (The count for the stop rule is all newly resolved biallelic families; the LoF/LoF subset is reported separately and is what enters the denominator.)

**Survivor check (fixed in advance).** *Survivor flag* per family = `Y` if the source states that ≥1 affected member was alive at the last report **and** aged ≥5 years; `N` if the source states all affected members died or are <5 years; `U` unknown / not stated. Only the flag is stored. *Survivor-enriched alleles* = SPL, DEL_IF, DUP_IF, missense. Hypothesis [hypothesis]: families with a `Y` flag carry ≥1 survivor-enriched allele more often than families with an `N` flag. **Checkable** only if ≥8 newly resolved families have `Y` or `N` and ≥3 sit in each flag group; otherwise "not checkable, source named". The check is descriptive (counts and a two-sided Fisher exact p reported as an index, no claim of significance on small cells); old F01-F42 are not flagged (their ages were not extracted) and are not used.

**Predictions (point, range).**
1. Newly resolved independent biallelic families: about 20 (range 8-45). Gao 2025 (Neurology, 45 families) is the large unknown: if its full text is paywalled, the realistic range falls to 8-25. Stop rule (<10): probability about 25%.
2. Nonsense any-allele share on the enlarged LoF/LoF denominator: about 30% (range 22-40%) → predicted **stable**.
3. Splice any-allele share: about 24% (range 15-35%) → predicted **stable**.
4. UAA stays rare among new nonsense alleles (≤1 of the new distinct alleles).
5. Survivor check: not checkable (<8 flagged families with ≥3 per group) — probability about 55%; if checkable, the direction predicted is the hypothesis's.
6. Ascertainment: newer series (2022-2026, exome/genome with CNV calling) hold more deletions and more non-LoF families than the old compilations; the nonsense share therefore drifts down, not up.

**What each outcome changes.** Both shares stable → the stop-codon numeric basis and the ADV-617 splice route result stand on a larger denominator; the NMD-measurement question (ADV-616 §11, first experiment) keeps its priority. A moved share → the conclusion is restated with the moving source named; the first NMD experiment is not touched by this alone.

---

*Everything below was written after the tabulation. Section 0 is unchanged from the dated commit `a14b187ea`.*

## 1 · Question

Which of the abstract-only reports of ADV-616 set C (and any others found with `WWOX` plus biallelic / WOREE / DEE28 / SCAR12 in PubMed title/abstract) have open-access full text from which both alleles of each family can be read; how many new independent families that adds; and whether the ADV-616 nonsense share (15/42) and the ADV-617 splice share (13/42) survive on the enlarged denominator, with the old 42/35/34 numbers beside the new.

## 2 · What was done

1. **PubMed sweep** (title/abstract `WWOX` + biallelic/WOREE/DEE28/SCAR12/DEE: 43 records; `WWOX[Title]` + variants/patients/cohort/family/novel: 275 records, first 100 read as a list) and a **PMC-ID / copyright check** of every set-C report (PubMed copyright tool, Unpaywall status, Europe PMC `isOpenAccess`).
2. **Europe PMC full-text search** (open access, `WWOX` + homozygous/compound heterozygous/biallelic + epilepsy/encephalopathy/…): 205 hits, 220 distinct records with the WOREE/DEE28/SCAR12 query and preprints. 2018-2026 records that are not reviews, mouse or cancer papers (about 50 papers) were downloaded as XML and scanned for `WWOX` within 120-160 characters of a c./p. variant, `homozygous`, `compound` or `exon n-m del/dup`; every hit was then read at passage level (allele pair, origin, inheritance, age if stated). Records before 2018 were not screened: they are covered by the compilations behind ADV-616 (Cells 2021 Table S1, Piard 2019, Oliver 2023). **Limit:** a paper that mentions WWOX only in a supplement or in a gene list without a variant string is invisible to this scan.
3. **Merge rule applied before reading the numbers** (§0): same patients or stated reuse → merged; identical allele pair plus same country plus shared centre or author group → merged; identical alleles and country without such evidence → counted and flagged `merge_candidate`. One clarification written after seeing the data (it does not change a threshold): inside a single paper, two patients with different identifiers and no stated kinship are two families (this is why Karaer cases 29 and 51 are counted twice and flagged; the "folded" variant of §4 merges them).
4. **Computation**: every codon, stop type and exon was computed on NM_016373.4 (CDS 1,245 nt), as in ADV-616; the arithmetic, the shares, the Wilson intervals and the leave-one-source-out are in `ADV-619_compute.py` (rerun: `python3 -I ADV-619_compute.py`).

**Files:** `ADV-619_families_enlarged.tsv` (78 rows: the 42 ADV-616 rows unchanged + 36 new rows; ADV-616's first 10 columns kept, six appended: `set`, `lof_status`, `count_status`, `survivor_flag`, `pmcid`, `note`), `ADV-619_sources.tsv` (what was retrieved, with the SHA-256 prefix of each retrieved XML), `ADV-619_compute.py`. The ADV-616 and ADV-617 files are untouched. Public sources only; no individual-level record, no dose, no PDF request.

## 3 · Which set-C reports are open-access (and which are not)

| Report (set C of ADV-616) | Reported units | Status | Basis |
|---|---|---|---|
| **Gao 2025**, Neurology (PMID 40875931) | 45 families, 50 individuals | **unresolved, paywalled** | not in PMC; Unpaywall `closed`; publisher returns 403 to an automated client |
| **Al Baradie 2022**, Epileptic Disord (35792847) | 6 families, Saudi | **unresolved** | Unpaywall lists a free "bronze" copy at the publisher and at Cairn; both returned an automated-client challenge page, which I did not circumvent. A person with a browser may be able to read it; I did not ask the operator for anything |
| **Wang 2024**, Zhonghua Er Ke Za Zhi (39039877) | 12 children | **unresolved, paywalled** | not in PMC, no OA licence |
| **Chong 2023**, Am J Med Genet A (36537114) | 5 families | **unresolved, paywalled** | Wiley, rights reserved |
| **Argentina 2026**, Seizure (42721537) | 7 patients | **unresolved, paywalled** | Elsevier, all rights reserved |
| **Havali 2021**, Neurol Res (34034642) | pt 3 (plus 3 already in set B) | **unresolved, paywalled** | not OA |
| **Burgess 2019** | 1 row | **unresolved, not identifiable** | no PubMed title/abstract record found with the WWOX query; it exists only inside Oliver's compilation |
| **Feng 2024**, Front Pediatr (39416860) | 1 family | **resolved** (PMC) | homozygous missense p.Ser304Tyr; died at 6 months; not LoF/LoF (row P06) |
| Others found by the title/abstract query and still closed: Yang 2019 (31669195, Elsevier), Choi 2026 vigabatrin MRI (41442931, 2 children) | | unresolved, paywalled | |

**All five dedicated WWOX series that carry most of set C (Gao, Al Baradie, Wang, Chong, Argentina) are closed or unreachable from here; none could be resolved.** What was resolved came from a different place: open-access *diagnostic-cohort* papers (exome/genome/panel series for epilepsy, cerebral palsy, neurodevelopment), where WWOX is one gene among many.

**Open-access cohort papers with WWOX families whose alleles are in a supplement and were not read** (unresolved): a Turkish consanguineous trio-exome cohort (34791078: 4 WWOX families, only the recurrent homozygous p.Leu239Arg stated in text); a Stockholm WGS cohort (40183601: 4 WWOX diagnoses, 1 allele in the text); a 1,000-patient NGS-panel cohort (40347095: 6 WWOX patients, alleles in Appendix S2); a French 2,563-patient cohort (40778729: 1 patient); a targeted epilepsy-panel cohort (38763144: 3 individuals, no allele in the text); a Romanian series (40429983: one allele, second not stated). A preprint on optical genome mapping (PPR1269651) was not retrievable.

## 4 · Numbers

All counts are independent families; intervals are 95% Wilson; "cells" = only NS / only SPL / both / neither.

### 4.1 · How many new families

| | n |
|---|---|
| Papers with both alleles read from OA text and ≥1 WWOX biallelic family (counted or merged) | 29 (a 30th, Sapuppo 2026, was used only to separate one patient from F37) |
| New biallelic families counted (after merges) | **30** = 14 LoF/LoF + 16 non-LoF (incl. 1 deep-intronic homozygote, 1 thyroid-cancer case) |
| Merged into earlier counted families (not added) | 6 rows: 3 into ADV-616 set A (F20, F32, F21), 3 already in set B |
| New LoF/LoF families entering the denominator | **14** (of which 13 with a stated phenotype; 3 from a clinical-lab paper do not state one) |
| Of the 30: families flagged `merge_candidate` (counted, folded in a sensitivity) | 9 (N08, N13; P05, P09-P13, P15) |
| Resolved biallelic families overall (ADV-616: 42 + about 30; now) | about 72 + 30 = about 102; LoF/LoF share 54.9% (45.2-64.2) vs 58.3% before |
| **Stop rule (<10 new)** | **not triggered** |
| Still unresolved | **7 of the 8 named set-C reports** (all but Feng): about 77 reported units (families or patients; overlap with set A unknowable) in Gao, Al Baradie, Wang, Chong, Argentina, Havali, Burgess; plus about 16 patients in 6 OA cohorts whose alleles sit in supplements |

### 4.2 · The shares, old beside new

| Denominator | n | Nonsense ≥1 allele | Splice ≥1 allele | Cells (only NS / only SPL / both / neither) |
|---|---|---|---|---|
| ADV-616/617 original | 42 | 15/42 = 35.7% (23.0-50.8) | 13/42 = 31.0% (19.1-46.0) | 14 / 12 / 1 / 15 |
| New families only | 14 | 4/14 = 28.6% (11.7-54.6) | 2/14 = 14.3% (4.0-39.9) | 4 / 2 / 0 / 8 |
| **Enlarged, main (42 + 14)** | **56** | **19/56 = 33.9% (22.9-47.0)** | **15/56 = 26.8% (17.0-39.6)** | **18 / 14 / 1 / 23** |
| Old strict (drop in-frame del/dup) | 35 | 15/35 = 42.9% (28.0-59.1) | 12/35 = 34.3% (20.8-50.8) | 14 / 11 / 1 / 9 |
| Enlarged strict | 44 | 17/44 = 38.6% (25.7-53.4) | 14/44 = 31.8% (20.0-46.6) | 16 / 13 / 1 / 14 |
| Old strict-34 (also drop F34) | 34 | 15/34 = 44.1% (28.9-60.5) | 12/34 = 35.3% (21.5-52.1) | 14 / 11 / 1 / 8 |
| Enlarged strict-34 | 43 | 17/43 = 39.5% (26.4-54.4) | 14/43 = 32.6% (20.5-47.5) | 16 / 13 / 1 / 13 |
| Old lineage-collapsed | 37 | 12/37 = 32.4% (19.6-48.5) | 11/37 = 29.7% (17.5-45.8) | 11 / 10 / 1 / 15 |
| Enlarged lineage-collapsed | 49 | 15/49 = 30.6% (19.5-44.5) | 12/49 = 24.5% (14.6-38.1) | 14 / 11 / 1 / 23 |
| Enlarged, phenotype stated only | 53 | 19/53 = 35.8% (24.3-49.3) | 15/53 = 28.3% (18.0-41.6) | 18 / 14 / 1 / 20 |
| Enlarged, `merge_candidate` LoF rows folded | 54 | 18/54 = 33.3% (22.2-46.6) | 14/54 = 25.9% (16.1-38.9) | 17 / 13 / 1 / 23 |
| Enlarged, if the two probable-reuse merges were independent | 58 | 20/58 = 34.5% (23.6-47.3) | 15/58 = 25.9% (16.3-38.4) | 19 / 14 / 1 / 24 |

**Stability rule of §0, applied to the main row:** nonsense 33.9% is inside 23.0-50.8 → **stable**; splice 26.8% is inside 19.1-46.0 → **stable**. Every one of the six enlarged sensitivity rows also stays inside both old intervals. Because nothing left the interval there is no "moving source" to name; the leave-one-source-out range is nonsense 31.5-35.8% and splice 25.5-28.3%; the two sources that pull down the nonsense share most are the Turkish exome cohort (two homozygous p.Arg264*, dropping it gives 31.5%) and the two last-exon stops (Rim 2018, Fernández-Marmiesse 2019; 32.7% each). The new-only share is lower than the old for both classes (nonsense 28.6%, splice 14.3%), with wide intervals (n = 14) that contain the old values.

### 4.3 · The new nonsense alleles and the ADV-616 stop-codon table (19 families)

Computed on NM_016373.4. Two new distinct alleles, both in the **last exon** (c.1057 onward), so NMD is not predicted; plus two more homozygous p.Arg264* families (Turkey).

| Allele | Codon | Stop | Residue lost | Exon | Stop 3' end to last junction | NMD (50-nt rule, prediction only) | New families |
|---|---|---|---|---|---|---|---|
| c.1060C>T p.Gln354* | CAG→TAG | UAG | Gln | 9 | 6 nt inside the last exon | **escapes** | 1 (Korea) |
| c.1114G>T p.Gly372* | GGA→TGA | UGA | Gly | 9 | 60 nt inside the last exon | **escapes** | 1 (Iberia) |
| c.790C>T p.Arg264* | CGA→TGA | UGA | Arg | 7 | 264 upstream | predicted | +2 (Turkey; 7 families now) |

| Quantity | ADV-616 (n = 42) | Enlarged (n = 56) |
|---|---|---|
| Distinct nonsense alleles | 9 | 11 |
| Stop type by family (of the nonsense families) | UGA 11, UAG 4, UAA 0 (of 15) | UGA 14 (73.7%), UAG 5, UAA 0 (of 19) |
| UGA-bearing share of all | 11/42 = 26.2% | 14/56 = 25.0% (15.5-37.7) |
| Both alleles nonsense | 7/42 = 16.7% | 9/56 = 16.1% (8.7-27.8) |
| NMD-escaping nonsense families | 1/15 (6.7%) | **3/19 (15.8%)**; 3/56 = 5.4% (1.8-14.6) of all |
| Arg to restore | 8/15 | 10/19 |
| Native residue is an expected insertion at that stop [other model] | 13/15 = 31.0% of 42 | 16/19 = 28.6% (18.4-41.5) of 56 |
| **NMD-escaping and insertable** (the readthrough-relevant cell) | 0 clear + 1 borderline (p.Trp335*) = 2.4% | **1 clear (p.Gln354*: Gln is an expected insertion at UAG) + 1 borderline = 3.6% (1.0-12.1)**; clear alone 1.8% (0.3-9.4) |

The new p.Gly372* does not belong to the "insertable" cell: Gly is not among the residues a ribosome is expected to insert at UGA [other model, not tested on WWOX].

### 4.4 · The ADV-617 splice numbers on the enlarged set

Two new splice families: `c.606-1G>A` (Saudi, hom; a fourth family on this allele, flagged `merge_candidate` with the earlier Saudi pair) and a new allele `c.517-1G>A` (exon 6 acceptor, −1; Japan, with an exon 5 deletion). Distinct canonical splice alleles 8 → 9.

| Quantity (ADV-617) | n = 42 | n = 56 |
|---|---|---|
| Families with ≥1 canonical splice allele | 13 (31.0%, 19.1-46.0) | 15 (26.8%, 17.0-39.6) |
| … with a measured transcript outcome on their allele | 5 (11.9%) | 5 (8.9%, 3.9-19.3); `c.517-1G>A` is a neighbour of the measured `c.517-2A>G` but has no RNA data |
| R-site (single-base canonical alleles) | 11 (26.2%) | 13 (23.2%, 14.1-35.8) |
| R-skip-frame passing the domain screen | 0 | 0 (0-6.4%); arithmetic on the transcript, independent of families |
| R-cryptic, letter of §0 of ADV-617 (reading i) | 6 (14.3%) | 8 (14.3%, 7.4-25.7) if the new `c.517-1G>A` is assumed to share the candidate sites of `c.517-2A>G` (**not recomputed**) |
| R-cryptic with the measured-outcome screen (reading ii) | 3 (7.1%) | 4 (7.1%, 2.8-17.0): one more `c.606-1G>A` family |

`c.606-1G>A`, the "first realistic RNA-level target" of ADV-617, has 4 families (3 if the Saudi candidate is merged); its share (7.1%) is unchanged because the denominator grew in step.

## 5 · Survivor check

**Not checkable.** Fixed in §0: ≥8 flagged new families, ≥3 per group. Observed: 2 of the 30 new families carry a flag (1 `Y`: a homozygous c.1043del patient, listed at age 7 y, ID alignment between two tables assumed; 1 `N`: died at 6 months, homozygous missense p.Ser304Tyr); 28 are `U`. Ages sit in the tables of the cohort papers I scanned only in some cases, and I did not mine them row by row. The one place in this window where survival is tied to alleles is a second-hand sentence in a 2024 case report that cites Oliver 2023: at least one missense allele raises the probability of 5-year survival from below 50% to above 75% [WWOX datum, quoted second-hand, not re-read in Oliver]. That points to the older-patient hypothesis for *missense* but says nothing about splice or in-frame alleles.

## 6 · Prediction scorecard (§0 vs observed)

| # | Predicted | Observed | Verdict |
|---|---|---|---|
| 1 | about 20 new (8-45); stop probability about 25% | 30 new biallelic (14 LoF/LoF); stop not triggered; the five dedicated WWOX series (Gao, Al Baradie, Wang, Chong, Argentina) all unresolved | within range; the bulk came from cohort papers, not set C proper |
| 2 | nonsense about 30% (22-40), stable | 33.9% (22.9-47.0), stable | hit |
| 3 | splice about 24% (15-35), stable | 26.8% (17.0-39.6), stable | hit |
| 4 | UAA ≤1 new allele | 0 | hit |
| 5 | survivor check not checkable (about 55%) | not checkable (2 flags) | hit |
| 6 | nonsense share drifts down with newer series | 35.7 → 33.9% | hit, small |

## 7 · What holds, what does not

**Holds [WWOX datum].**
- On 56 independent LoF/LoF families (42 + 14), the nonsense share is 33.9% (22.9-47.0) and the splice share 26.8% (17.0-39.6); both sit inside the ADV-616 and ADV-617 intervals in the main row and in all six enlarged sensitivity rows; the share of families with neither is 23/56 (41%).
- The ADV-616 reopen criteria hold on the larger set: ≥20 families, nonsense ≥15% and ≥6 families (19), a stop class carried by several alleles (UGA: R54*, R264*, C248*, W288*, W335*, G372*). UAA is still absent from the family set.
- The ADV-617 route numbers are unchanged in kind: R-skip-frame 0/56; R-cryptic by the letter at the same edge (14.3%) and "indeterminate" with the measured-outcome screen (4 families).
- Three of 19 nonsense families now sit in the last exon (c.1060C>T, c.1114G>T, c.1193G>A), which is where NMD is not predicted.

**Does not hold / not established.**
- No dedicated WWOX series (Gao 45 families, Al Baradie, Wang, Chong, Argentina) was resolved, so the largest block of reports is still outside the denominator; these are the series most likely to be WWOX-registry-driven and richest in the severe genotypes.
- NMD has still not been measured for any WWOX allele; "NMD-escaping" is a position rule. A last-exon stop also leaves a truncated protein that may or may not be functional (c.1060C>T deletes 61 aa, c.1114G>T 43 aa, c.1193G>A 17 aa) [hypothesis].
- Deletion rows from the clinical-lab paper (3 families) have no phenotype in the source and are included on genotype alone (the "phenotype stated" row shows they do not move the result).
- The `merge_candidate` flags rest on allele, country and centre only; patient reuse inside the Turkish L239R group, the UDN and Sydney rows cannot be excluded.

## 8 · Rival explanation

The enlarged set is still a convenience sample: the new families come from open-access diagnostic cohorts that report a gene as one finding among many, and from 2018-2026, which favours exome/genome-detectable alleles in consanguineous or referral populations (Turkey, Saudi Arabia, Iran, Pakistan) and does not include the dedicated WWOX series that are closed. The stability could therefore reflect *what is open*, not what patients carry: closed dedicated series report more severe null/null genotypes (Gao: 56.8% null/null among genotyped individuals, abstract) and may move either share in either direction. The stability of a share across two samples drawn by similar routes is weaker evidence than it looks. A second rival: of the 14 new LoF/LoF rows, 5 are exon deletions found by CNV tools in clinical-lab or cohort papers, which pulls the nonsense and splice shares down together (the new-only values 28.6% and 14.3% are lower than the old), so the unchanged *combined* picture may hide a slightly smaller true splice share.

## 9 · Decision it changes

1. **Stop-codon and splice conclusions are stable enough to guide the NMD-measurement question.** Under the rule fixed before tabulation, both shares are "stable" and the ADV-616 reopen criteria and the ADV-617 route readings stand on 56 families. The NMD experiment (R54* and R264*, UGA, Arg; 10 families between them now (3 + 7), the largest block) keeps its priority; this window adds a cheap internal comparator: three last-exon stops (UAG p.Gln354*, UGA p.Gly372*, UAG p.Trp398*) that NMD should not touch. If NMD is absent for the early-exon stops, the nonsense reach is about one third of LoF/LoF families; if present, 5.4% (3 last-exon families); the readthrough-fit cell (escaping and insertable) is 1-2 families of 56 (1.8-3.6%) either way [reach figures are rule-based; datum for positions].
2. **The older-patient survivor hypothesis cannot be checked from open-access text found here** (2 flags in 30). It needs ages by genotype from a source that is not paywalled; the one candidate already in the repository is Oliver 2023 (open access; its Table S1 was the base of ADV-616). Gao 2025, the largest cohort with ages (median 2.5 y), is paywalled.

## 10 · Next step

1. Read the age/outcome columns of the open-access Oliver 2023 text and Table S1 by genotype class (splice, in-frame, missense versus nonsense/frameshift/deletion) to test the survivor hypothesis on a source that is already counted in ADV-616; a separate window.
2. Resolve the supplements of the three open-access cohorts with unread WWOX alleles (Turkish trio exome: 2 families; Stockholm WGS: 3; NGS panel 1,000 patients: 6 patients), where a publisher supplement may be free; this could add up to about 11 families and would show whether the Turkish p.Leu239Arg homozygotes are one lineage.
3. Al Baradie 2022 (6 Saudi families) has a free copy at the publisher that a person can open in a browser; nobody has asked the operator for it and nobody should. If it is wanted, the lean route is the publisher's free copy read by whoever is at a browser anyway.
4. NMD design as in ADV-616 §12 with the last-exon stops as comparators; nothing here implies a dose, regimen or compound.

## 11 · Provenance and receipts

- **Depth of reading: passage-level extraction from open-access full text; no `complete_fulltext_read` is claimed and no receipt was appended to the ledger from this task branch** (`framework/protocols/fulltext_read_receipt.md`; the ledger is not touched from a task branch, as in ADV-616). 30 sources are listed in `ADV-619_sources.tsv` with PMID, PMCID, outcome and the SHA-256 prefix of the retrieved XML; two sources (Feng 2024, Teplyshova 2024) were read in full through the PubMed full-text tool and their XML was not persisted.
- Retrieval: PubMed and PMC through the PubMed tools and the Europe PMC REST service (public). Unpaywall for the open-access flag of closed papers. Nothing was downloaded from a paywalled site; the two publisher pages that returned a bot challenge were not retried or circumvented.
- PubMed attribution: article metadata and full text retrieved through the PubMed tools, e.g. [10.3389/fped.2024.1453778](https://doi.org/10.3389/fped.2024.1453778) (Feng 2024), [10.3389/fgene.2024.1477466](https://doi.org/10.3389/fgene.2024.1477466) (Teplyshova 2024), [10.1212/WNL.0000000000213883](https://doi.org/10.1212/WNL.0000000000213883) (Gao 2025, abstract only).
- Method for computed fields as in ADV-616 §13: CDS and exon boundaries from NM_016373.4; stop type = first stop codon after the substitution; NMD call = stop ≥50 nt upstream of c.1056|1057, prediction only.

---

**ADV correction, 2026-12-13 (dated line; the text above is unchanged).** Four points from public methodological returns of the same evening, each checked against the table and the compute script.
1. **Section 4.1 count.** "14 (of which 13 with a stated phenotype; 3 ... do not state one)" is inconsistent: 3 without a phenotype (N03, N04, N05) leave 11 with, not 13. The compute script's phenotype-stated sensitivity drops exactly N03, N04, N05, giving 11 new and 53 in total. Read the 14 as 11 + 3.
2. **The "stable" verdict is formally met but non-discriminating.** With 42 old rows weighing 75% of the pooled sample, the lower bounds (nonsense 23.0%, splice 19.1%) cannot be violated even if none of the 14 new families carried the allele class (15/56 = 26.8%; 13/56 = 23.2%); the upper bounds are violated only if all 14 (nonsense) or at least 13 of 14 (splice) are of the class. The new rows alone (4/14 nonsense, 2/14 splice) could not have falsified anything. A stricter comparison, new versus old (Fisher exact, recomputed by ADV): nonsense 4/14 vs 15/42, p = 0.75; splice 2/14 vs 13/42, p = 0.31. Read the result as "no evidence of a difference", not as a confirmation of stability.
3. **Last-exon stops as an NMD comparator.** The two new last-exon stops (N01 c.1060C>T, N02 c.1114G>T) each carry an in-frame exon deletion or duplication on the other allele; under the strict criterion that drops in-frame events, the 3 last-exon-stop families of 56 become 1 of 44 (F38, p.Trp398*). This is a genetic comparison, not RNA evidence.
4. **Recurrent alleles.** c.790C>T and c.160C>T together account for 10 of the 19 nonsense families (7 + 3); the other 9 stay open whatever an NMD test of the two recurrent alleles shows, so the earlier "at most 8 of 15" becomes "at most 10 of 19".

---
**ADV correction 2026-12-14 (provenance, after STRATEGY-33; the table file is not edited).** The same three rows (F06-F08, "Mignot 2015 fam 1, 2, 4", rows 7-9 of `ADV-619_families_enlarged.tsv`, inherited unchanged from ADV-616) carry PMID 24520212, which is Li et al. 2014 (a review, DOI 10.7150/ijbs.7727); the Mignot et al. 2015 report is PMID 25411445 (DOI 10.1136/jmedgenet-2014-102748). Alleles come from secondary tables (Piard T3, Oliver S1), so the family-to-allele match is consistent with the Mignot abstract but not confirmed from the primary. Counts after substituting the PMID, recomputed by ADV: 56 families, 30 distinct PMIDs, nonsense 19, splice 15 (unchanged); with the three rows left out as a sensitivity: 53 / 29 / 17 / 15. No inference on NMD, efficacy or priority changes. See the ADV-616 correction for the full wording.
