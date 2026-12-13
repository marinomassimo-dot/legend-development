# ADV-617 — Splice alleles among WWOX biallelic loss-of-function families: transcript consequence and rescue routes

**Window:** SCI, bounded, started by ADV (operator order: the science team must not sit idle). **Date:** 2026-12-13.
**Branch:** `sci_adv617_20261213`. Sibling of ADV-616 (`ADV-616_result.md`, `ADV-616_families.tsv`). Public sources only. The unit is the independent family; no individual-level data of any real person. Nothing here is medical advice; no drug, dose, regimen or concentration appears anywhere in this file.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE any new data were looked up

*(Committed on its own, ahead of any lookup. Disclosure of what had been seen before writing this section: (a) `ADV-616_families.tsv`, from which the splice rows were hand-listed — 8 distinct canonical-splice alleles in 13 of the 42 families; (b) the repository's earlier splice work, read as the duplicate check: `analysis/splice_allele_rna_evidence_20260922.md` (exon-phase table, 3 measured splice alleles), `analysis/exon9_cryptic_acceptor_test_20260922.md` (reference-genotype acceptor, cryptic +8), `research/commit_candidates/CC-20260922-EXON7-NATURAL-EXPERIMENT-01.md` (exon-7 in-frame skip judged non-functional on structural grounds). Those files set several of the predictions below by arithmetic; the predictions are therefore not blind to them. What had NOT been done: no new database lookup, no sequence fetch, no splice-predictor run, no PubMed search for this window, no reading of any splice paper for this window.)*

**Definitions fixed in advance.**
- *Splice family:* an independent family in the ADV-616 set A (42) with ≥1 canonical ±1/±2 splice allele (alleles at ±1/±2 plus the two small deletions that remove a canonical site). Count rule of ADV-616 unchanged (siblings merged; patient reuse merged).
- *Resolved consequence:* the allele has an assigned transcript-level outcome, either **measured** (RNA readout in a source) or **predicted** from the NM_016373.4 exon table by a named rule. The evidence tier is always stated beside it; a prediction is never written in the indicative.
- *Routes:* **R-site** = restore the canonical site (a change at DNA level, or a base-level RNA fix): not a splice-modulating route in the strict sense, listed for completeness. **R-skip-frame** = force co-skipping of one or more neighbouring exons so the reading frame is restored (RNA-level, in principle). **R-cryptic** = steer use of a different, in-frame cryptic site. **Neither** = no route in principle.
- *Plausible in principle* (the gate for counting a family as reached by an RNA-level route): the route is mechanistically possible AND the product keeps the reading frame AND retains both WW domains, the catalytic triad (S281/Y293/K297) and the 388-407 region AND does not delete an exon whose in-frame loss is already carried by a published pathogenic in-frame allele in the ADV-616 table (exon 6-8 deletion/duplication, exon 7 deletion). This is a screen on plausibility, never a prediction of function.

**Predictions (point, with range).**
1. Splice families: 13 of 42 (31%) in 8 distinct alleles. Fewer than ~8 independent families with a resolved consequence would trigger the thin-denominator stop. (Predicted: not triggered; every one of the 13 gets a *predicted* consequence.)
2. Default consequence by exon arithmetic: exon skip, frameshift, for the alleles flanking exons 2, 3, 4, 5, 6 (9 families); exon skip, in-frame, for c.606-1G>A (exon 7, 3 families); no exon skip defined for the exon-1 donor allele (1 family; cryptic donor or retained intron 1 expected, translation initiation intact only if the ATG exon is kept).
3. **Measured** transcript data: at most 5 of the 13 families (c.172+1G>C ×2, c.516+1G>A, c.517-2A>G ×2), all at minigene or abstract depth except one; the others predicted only.
4. Reach by route, as a share of the 42: **R-site 13/42 (31%) in principle for the single-base alleles, not by an oligonucleotide, which cannot rebuild an invariant dinucleotide**; **RNA-level routes that clear the plausibility gate: 0-3 families (0-7%)**, most likely 0; the in-frame co-skip arithmetic exists for several alleles but each pairing deletes a WW domain or ≥ a fifth of the SDR domain, or reproduces a deletion carried by published pathogenic alleles.
5. The reference genotype class of this public edition (canonical acceptor of the terminal exon 9, plus a destabilising missense, N/M) carries an allele **not present in any of the 42** and of a different splice class (terminal exon; cryptic +8 predicted in-frame by the repository's earlier work, unmeasured). It is **not** reached by the numerical result of this window (0 of 42 families share its allele); its only conceivable RNA-level route is R-cryptic, conditional on an unmeasured prediction.
6. Ascertainment: direction upward for the splice share (exome and gene-panel pipelines detect ±1/±2 changes cheaply; recurrent alleles in Gulf and founder populations; canonical splice alleles are counted as LoF by rule without RNA proof, although for an in-frame outcome like exon 7 that label is unproven); direction downward for splice alleles outside ±1/±2 (deep-intronic, +3 to +6, branch-point) which are excluded by the definition.

**Decision rule (applies to the splice families reached by an RNA-level route that clears the plausibility gate, family count beside every line).**
- **Reopen** splice-modulating strategies on a numeric basis if ≥6 independent families (≥14% of 42) clear the gate, in ≥2 distinct alleles, not all in one founder lineage. The first realistic target is then the allele with the most families that clears it.
- **Keep deferred** if ≤2 families clear the gate (or no allele does). In that case the numeric result is a negative for RNA-level routes, and the only splice-related route left is R-site (DNA-level), reported separately and not counted as splice-modulating.
- **Indeterminate** in between (3-5 families): name the one measurement that would settle it.
- **Thin denominator:** <~8 splice families with a resolved consequence (measured or rule-predicted, tier stated) → say so and stop; if resolved *measured* is <8 but predicted ≥8, continue and report the result as prediction-tier throughout.
- A reference-genotype statement is always separate from the family counts: it is a class statement, never a share.

---

*Everything below was written after the lookups. Section 0 is unchanged from the dated commit `180dbab42`.*

## 1 · Question

For each distinct canonical splice allele among the independent biallelic-LoF families of ADV-616 (set A, `ADV-616_families.tsv`, sha256 prefix `3556b5c6`): the predicted transcript-level consequence (exon skipping with frame preserved or shifted, cryptic-site use, intron retention); whether a splice-modulating rescue is plausible in principle (restore the site, force a different in-frame product, or neither); the share of families each route reaches; and whether the reference genotype class of this public edition falls in a reachable class. No compound and no dose is recommended. Labels: **[WWOX datum]** = read from a WWOX source or computed on the WWOX reference sequence; **[other model]** = general splicing biology not tested on WWOX; **[hypothesis]**.

## 2 · What was done

1. **Duplicate check by content (done first, cited rather than redone).** The repository already holds, and this window relies on: `analysis/splice_allele_rna_evidence_20260922.md` (exon-phase table from ClinVar coordinates; census of 3 measured splice alleles; NMD premise withdrawn), `analysis/exon9_cryptic_acceptor_test_20260922.md` (reference-genotype acceptor `c.1057-2A>G`, cryptic acceptor, `p.Gln353_Gln354del`), `research/commit_candidates/CC-20260922-EXON7-NATURAL-EXPERIMENT-01.md` (in-frame exon-7 skip judged non-functional on structural grounds, rule D-30), `research/commit_candidates/CC-20261004W7-B-SPLICE-MEASURED-01.md` (PMID 42248868, exon-8 donor `c.1056+5G>C`, blood RNA-seq), `research/tx001_experiment_decision_packet_20260921.md` and `DL-BIO-002`, `DL-MECH-045`, `DL-MOL-011` (an oligonucleotide cannot rebuild a destroyed invariant AG; a base- or prime-editing lever is the mechanistically valid one). **No ASO design file for a WWOX splice allele exists**: PubMed `WWOX antisense oligonucleotide` returns 0 records (2026-12-13). What is new here is the *family-count denominator per allele* (from ADV-616), the *complete enumeration of frame-restoring co-skips with a domain screen*, the *in-frame cryptic candidates per allele* and the *route-by-route reach*.
2. **Recomputed on the reference.** NM_016373.4 (NCBI nuccore; CDS 1,245 nt, exon boundaries identical to ADV-616 §2 and to the earlier ClinVar-derived table); GRCh38 chr16 windows (NC_000016.10) at every exon junction; UniProt Q9NZC7 domains (WW1 16-49, WW2 57-90, NAD-binding 131-137, residue 260, proton acceptor 293). The canonical `AG` (acceptors) and `GT` (donors) were checked present at all 16 junctions. The script is `ADV-617_compute.py` (inputs fetched from public sources; no patient data); every number in § 3-§ 5 can be regenerated from it.
3. **PubMed re-sweep** (`WWOX` + splicing, minigene, ASO; 2019 onward): 6 records with a splicing word, of which 4 are already in the repository's census (39101447, 38407561, 30853297, 42721537) and 2 are cancer records (32669614 [DOI](https://doi.org/10.1038/s41374-020-0466-8) on an RNA-binding-protein effect in head and neck cancer; 41661231 [DOI](https://doi.org/10.1080/15257770.2026.2624447), a fusion-gene meta-analysis): **no new measurement on any of the 8 alleles.** Retrieved through the PubMed tools; metadata only, no full text read in this window.
4. **Reporting against ADV's disjoint label table**, per ADV's message of 2026-12-13 (table verified by this window from the TSV).

**Disjoint label table (families, n = 42 / 35 / 34).** Rows are the NS and SPL labels of `ADV-616_families.tsv`; a family with both counts once under "both" and must never be added to both shares.

| Labels in the family | n = 42 | n = 35 (drop 7 in-frame DEL_IF / DUP_IF families: F06, F14, F15, F16, F17, F20, F36) | n = 34 (also drop F34, out-of-frame duplication) |
|---|---|---|---|
| NS only | 14 | 14 | 14 |
| SPL only | 12 | 11 | 11 |
| both NS and SPL (F29) | 1 | 1 | 1 |
| neither | 15 | 9 | 8 |
| **Families with ≥1 SPL allele** | **13** (31.0%, CI 19.1-46.0) | **12** (34.3%, 20.8-50.8) | **12** (35.3%, 21.5-52.1) |

*(ADV recounted 14/12/1/15, 14/11/1/9, 14/11/1/8 and 22 SPL alleles in 13 families; reproduced exactly from the TSV. Denominator note: the 42 follows ADV-616's written definition, which includes exon-level deletions/duplications, so the in-frame exon events are inside the definition; 35 and 34 are reported variants, not corrections, and this window treats the in-frame events differently only where a line says so. 42 → 35 removes the 7 DEL_IF/DUP_IF families (F06, F14, F15, F16, F17, F20, F36); 35 → 34 removes F34 (out-of-frame duplication). The only splice family dropped by either variant is F14, `c.173-1G>T` + in-frame 6-8 duplication. Where an SPL label conflicts with the documented or predicted consequence, §3 splits the two criteria: the label is the site class; the consequence tier is a separate column. The conflict cases are A1 (SPL label, in-frame predicted product, 3 families) and A8 (SPL label, no exon skip defined, 1 family).)*

## 3 · The splice alleles, with family counts, predicted consequence and routes

Families are independent families. "Fam." = families carrying the allele (n = 42 / 35 / 34). Exon lengths and mod 3 are computed on NM_016373.4: exon 2 = 65 nt (mod 3 = 2), exon 3 = 58 (1), exon 4 = 179 (2), exon 5 = 107 (2), exon 6 = 89 (2), exon 7 = 186 (0, the only in-frame internal exon), exon 8 = 265 (1). [WWOX datum]

| # | Allele (site) | Fam. 42 / 35 / 34 | Default consequence **[predicted by rule; never measured unless stated]** | Product after default skip | NMD (50-55-nt rule, prediction only) | Measured? |
|---|---|---|---|---|---|---|
| A1 | `c.606-1G>A` (exon 7 acceptor) | 3 / 3 / 3 (F04, F05, F13; two Saudi, one UAE) | skip of exon 7, **in-frame** (186 nt) | 352 aa, internal 62-aa deletion (aa 203-263), no PTC | **not expected** | no |
| A2 | `c.517-2A>G` (exon 6 acceptor) | 2 / 2 / 2 (F23, F24; Yemenite-Jewish founder) | skip of exon 6, frameshift | 238 aa then PTC, 253 nt upstream of last junction | predicted | **yes: cDNA sequencing, skipping of exon 6 (PMID 30853297, abstract depth)** |
| A3 | `c.172+1G>C` (exon 2 donor) | 2 / 2 / 2 (F29, F41; F41 homozygous via isodisomy) | skip of exon 2, frameshift | 45 aa then PTC, 856 nt upstream | predicted | **yes: minigene, loss of exon 2 (PMID 39101447, full text held)** |
| A4 | `c.173-1G>T` (exon 3 acceptor) | 2 / 1 / 1 (F14, F18; F14 drops in 35/34) | skip of exon 3, frameshift | 59 aa then PTC, 821 nt upstream | predicted | no |
| A5 | `c.409+1G>T` (exon 4 donor) | 1 / 1 / 1 (F10) | skip of exon 4, frameshift | 102 aa then PTC, 571 nt upstream | predicted | no |
| A6 | `c.516+1G>A` (exon 5 donor) | 1 / 1 / 1 (F42; homozygous via paternal isodisomy) | skip of exon 5, frameshift | 137 aa then PTC, 538 nt upstream | predicted | **yes: mRNA sequencing, exon 5 deleted (PMID 38407561, abstract depth)** |
| A7 | `c.229_230+2del` (exon 3 donor; also removes the last 2 exonic nt) | 1 / 1 / 1 (F26) | skip of exon 3, frameshift (same product as A4) | 59 aa then PTC | predicted | no |
| A8 | `c.107+2_107+5del` (exon 1 donor) | 1 / 1 / 1 (F35) | **no exon skip is defined** (exon 1 carries the start codon): cryptic donor or retained intron 1 | retained intron 1: in-frame stop 4 nt into the intron (36-aa product) | predicted | no |
| | **Total** | **13 / 12 / 12** | | | | **5 / 5 / 5 families on a measured allele** |

**Counts by consequence tier (families; n = 42 / 35 / 34).** Frameshift exon skip: 9 / 8 / 8; in-frame exon skip: 3 / 3 / 3; no exon skip defined: 1 / 1 / 1. Measured allele: 5 / 5 / 5 (A2 ×2, A3 ×2, A6 ×1; none of the five is dropped by the 35/34 variants; F29 is counted on its allele, measured in another family's system, not on its own report). Predicted only: 8 / 7 / 7.

**Intron retention** [WWOX datum for the sequence, other model for the rule]. After every donor allele, the first in-frame stop lies 4-20 nt into the retained intron (exon 1: 4; exon 2: 20; exon 3: 4; exon 4: 17; exon 5: 12; exon 6: 4; exon 7: 10), so a retained-intron transcript is a PTC transcript at once. For acceptor alleles retention means reading through the preceding intron, with the same stop pattern. Intron sizes (earlier repository table) are 1.3 to 222.6 kb for introns 2-5, so a retained intron would be an extremely long precursor and is not expected to be a stable, detectable species; retention is **not expected as a main outcome for A2-A7**. [hypothesis; none measured]

### 3.1 · Route by route

**R-site (restore the canonical site)** [hypothesis; DNA-level or base-level, not an oligonucleotide route]. A splice-switching oligonucleotide cannot rebuild a destroyed invariant `AG` or `GT` (the repository's `DL-MOL-011`; general splicing biology [other model]). A base-level change (single-nucleotide alleles) or a prime-edit-type change (the two small deletions) can in principle. Reach, families: single-base alleles A1-A6 = **11 / 10 / 10** of 42 / 35 / 34 (26.2%, CI 15.3-41.1; 28.6% in 35); deletion alleles A7, A8 = 2 / 2 / 2 (13 / 12 / 12 in total, prime-edit-type only). Caveats: heterozygous carriers of a null allele are unaffected (WWOX datum per ADV-616, gnomAD LoF o/e 1.49), so correcting *one* allele might suffice [hypothesis]; in 4 of the 13 families (F14, F18, F26, F29) the other allele is itself an in-frame duplication, frameshift or stop, so only the splice allele is addressed and the other stays null. This route is listed for completeness and is **not counted as splice-modulating** in the decision rule of § 0.

**R-skip-frame (force a frame-restoring co-skip).** Computed completely: of all 21 contiguous multi-exon skip sets among exons 2-8, exactly **7 keep the reading frame**: exons 2-3 (41 aa), 3-4 (79 aa), 4-6 (125 aa), 4-7 (187 aa), 2-6 (166 aa), 2-7 (228 aa), 6-8 (180 aa). Every one fails the screen of § 0: 2-3 and 3-4 delete WW1/WW2 residues (WW2 57-90 spans exons 2-4); 4-6, 4-7, 2-6, 2-7 delete WW2 and the NAD-binding stretch (131-137) and also remove exon 6 or 7; 6-8 removes the catalytic triad and residue 260 and is the deletion carried by published families (F06, F36 in the ADV-616 table, plus the 6-8 duplication in F14). Exon 7 alone is in-frame but deletes residue 260 and is carried by published families (F15, F16). [WWOX datum for the arithmetic and the domain map] **Reach: 0 / 42, 0 / 35, 0 / 34 (0%, CI 0-8.4).** No allele can be rescued by a frame-restoring co-skip that keeps both WW domains and the catalytic residues.

**R-cryptic (steer use of a different, in-frame site).** Dinucleotide candidates within 60 nt of each destroyed site that keep a full-length open reading frame (computed by rebuilding the product; NO strength score, because SpliceAI/MaxEntScan lookups were unreachable from this environment — the public lookup returned 404 and no local predictor is installed). Results:

| Allele | In-frame candidates (offset, effect) | Domain screen (§ 0) | Crude strength screen (see below) | Measured outcome contradicts? |
|---|---|---|---|---|
| A1 `c.606-1G>A` | -39 (adds 39 intronic nt, 427-aa ORF); +51 (loses 51 exonic nt, aa ~202-219, 397 aa) | pass (no domain residue; inside the SDR fold) | tract 0.67 / 0.73 vs 0.73 for the canonical site; the +51 site has `G` at -3 (weak context) | not measured |
| A2 `c.517-2A>G` | +12 (aa ~173-177, 410 aa); +57 (aa ~173-192, 395 aa) | pass | tract 0.40 / 0.60 vs 0.80 canonical: weaker | **yes: measured outcome is exon-6 skipping** |
| A6 `c.516+1G>A` | -24 (aa ~165-173, 406 aa) | pass | donor consensus match 3/9 vs 7/9 canonical: very weak | **yes: measured outcome is exon-5 deletion** |
| A4 `c.173-1G>T` | +24, +45 (aa 58-66 / 58-73) | **fail** (inside WW2) | — | not measured |
| A7 `c.229_230+2del` | -12 (aa 73-77) | **fail** (inside WW2); computed on the reference sequence, the deletion itself changes the local context, so this row is approximate | — | not measured |
| A3 `c.172+1G>C`, A5 `c.409+1G>T`, A8 `c.107+2_107+5del` | none keeps a full-length ORF (the in-frame candidates add intronic sequence with a stop, or none exists) | n/a | n/a | A3: measured skipping |

*The crude strength screen* is a pyrimidine-fraction score of the 15 nt upstream of the candidate `AG` (acceptors) and a count of matches to `MAG|GTRAGT` (donors). It is a stand-in for a real predictor, not one, and is used only to rank candidates against the destroyed canonical site of the same exon.

**Reach by R-cryptic, three nested readings (families; n = 42 / 35 / 34):**

| Reading | Families | Alleles | Share (42) | Share (35) |
|---|---|---|---|---|
| (i) Letter of § 0: any full-length in-frame candidate that passes the domain screen: A1, A2, A6 | **6 / 6 / 6** | 3 | 14.3% (6.7-27.8) | 17.1% (8.1-32.7) |
| (ii) plus the measured-outcome screen (drop alleles whose measured product is exon skipping: A2, A6) | **3 / 3 / 3** | 1 (A1) | 7.1% (2.5-19.0) | 8.6% (3.0-22.4) |
| (iii) plus the crude strength screen (A1's two candidates are not weaker than the canonical site by this measure) | 3 / 3 / 3 | 1 | 7.1% | 8.6% |

Reading (i) is the reading the pre-fixed rule literally produces. Its flaw is mine and is stated here: every 120-nt window holds 2-9 `AG`/`GT` dinucleotides, so the screen written in § 0 discriminates almost nothing. Readings (ii) and (iii) add two screens that were *not* in § 0 and are therefore **post-hoc**; they are reported as sensitivity, not substituted for the rule.

## 4 · Numbers (summary)

| Quantity | k / n (42 / 35 / 34) | Share % (95% CI), n = 42 |
|---|---|---|
| Families with ≥1 canonical splice allele | 13 / 12 / 12 | 31.0 (19.1-46.0) |
| … with a **measured** transcript outcome on their allele | 5 / 5 / 5 | 11.9 (5.2-25.0) |
| … frameshift exon skip (predicted or measured) | 9 / 8 / 8 | 21.4 |
| … in-frame exon skip (A1 only) | 3 / 3 / 3 | 7.1 |
| … no exon skip defined (A8) | 1 / 1 / 1 | 2.4 |
| R-site, single-base alleles | 11 / 10 / 10 | 26.2 (15.3-41.1) |
| R-skip-frame, passing the domain screen | 0 / 0 / 0 | 0 (0-8.4) |
| R-cryptic, letter of § 0 (i) | 6 / 6 / 6 | 14.3 (6.7-27.8) |
| R-cryptic, with measured-outcome screen (ii) | 3 / 3 / 3 | 7.1 (2.5-19.0) |
| Reference genotype's allele among the 42 | 0 / 0 / 0 | 0 (0-8.4) |

The **stop rule is not triggered**: 13 independent families (12 in 35/34) carry a splice allele with a resolved consequence; 8 are predicted only, 5 measured. The measured count alone is below 8, so every consequence in § 3 is **prediction-tier**, as § 0 required.

## 5 · The reference genotype class

The reference genotype of this public edition is an **N/M** class: a canonical acceptor of the terminal exon 9 (`c.1057-2A>G`) plus a destabilising missense (working model, worked example B; the allele is ClinVar VUS and never measured). It is **not among the 42**: no family in set A carries an exon-9 acceptor allele (0 / 42), and an N/M family is by definition outside the LoF/LoF denominator (set B of ADV-616). Therefore **no share of the 42 families "reaches" it**; the statement below is a class statement.

- **Exon skipping is not defined** for it (there is no exon 10); the outcome set is cryptic acceptor, intron-8 read-through or an alternative terminal exon (earlier repository analysis; unchanged). [WWOX datum for the architecture]
- This window independently reproduces the cryptic candidate by sequence scan: an `AG` whose first exonic base is c.1063 (offset +6 from the canonical start), which deletes 6 nt, keeps the frame and gives a 412-aa ORF (`p.Gln353_Gln354del`), plus a second in-frame candidate at +51 (397 aa). The crude tract score of the +6 candidate is 0.53 against 0.80 for the canonical site: weaker. [WWOX datum for the sequence; the use of the site is **prediction, unmeasured**]
- **Is it in a reachable class?** It is the **only allele in this whole analysis whose default outcome is already a near-full-length, in-frame protein** (every one of the 8 alleles of § 3 defaults to a frameshift, an internal deletion of ≥ 62 aa, or a retained-intron stop). If the cryptic +6 site is used, the class is a hypomorph and the relevant RNA-level lever would be to *increase* its use, i.e. the R-cryptic class, conditional on a measurement nobody has made; the earlier repository analysis already warns (D-30) that the two deleted residues sit in a buried-core-adjacent helix, so "in-frame" is not "functional". R-skip-frame does not apply (no neighbouring exon downstream); R-site applies in principle (single-base allele). **Verdict: the reference genotype class is not reached by the numerical result of this window and is reachable only conditionally, by R-site (DNA-level) in principle and by R-cryptic if its predicted cryptic outcome is real. [hypothesis]**

## 6 · Prediction scorecard (§ 0 vs observed)

| # | Predicted | Observed | Verdict |
|---|---|---|---|
| 1 | 13 of 42 in 8 alleles; thin stop not triggered | 13 / 42, 8 alleles; stop not triggered | hit (partly known from the table beforehand) |
| 2 | 9 frameshift skip, 3 in-frame skip, 1 no skip | 9 / 3 / 1 | hit (arithmetic) |
| 3 | measured: at most 5 families | 5 (A2 ×2, A3 ×2, A6 ×1) | hit; the PubMed re-sweep found no new one |
| 4 | R-site 13/42 in principle; RNA-level routes passing the gate 0-3 families, most likely 0 | R-site 11 single-base + 2 deletions; R-skip-frame 0; **R-cryptic 6 by the letter of the gate**, 3 after post-hoc screens | R-site, R-skip hit; **R-cryptic by the letter missed (above range)**: the gate was too permissive |
| 5 | reference allele not among the 42; only conceivable RNA-level route R-cryptic | 0 / 42; cryptic +6 in-frame candidate reproduced | hit |
| 6 | ascertainment upward for splice share | see § 7 | consistent |

## 7 · Ascertainment bias (direction on the splice share, 13 / 42)

| Bias | Direction | Basis |
|---|---|---|
| Detection method: ±1/±2 alleles are called routinely by exome and panels; large deletions need CNV methods | **Upward** for the splice share relative to deletions | ADV-616 § 8 |
| Founder and regional recurrence: `c.606-1G>A` in 3 families (Saudi ×2, UAE), `c.517-2A>G` in 2 (Yemenite-Jewish founder), `c.172+1G>C` in 2 (Chinese families, one by isodisomy) | **Upward** for the family count; lineage-collapsing would merge the two Saudi A1 families and the two A2 families, giving at least 2 fewer independent lineages (13 → ≤ 11) | ADV-616 § 6 |
| Homozygosity: 9 of the 13 splice families are homozygous (consanguinity, founders or isodisomy for F41, F42) | **Upward** for the homozygous share; two of the "homozygous" alleles arise from one-parent isodisomy | TSV flags |
| Label without RNA: all 13 are LoF only by canonical-site rule, only 5 have any RNA readout, and the in-frame outcome of A1 is not proven LoF | **Upward** for the "LoF" label (A1's 3 families may not be null) | § 3 |
| Alleles outside ±1/±2 (+3 to +6, branch point, deep intronic, exonic splice-affecting missense) are excluded by definition | **Downward** for the true splice-affecting share | definition; ClinVar holds `c.1056+5G>C` (exon-8 donor, measured partial exon deletion, PMID 42248868), not among the 42 |
| Newer abstract-only series (set C of ADV-616) | unknown | ADV-616 |

Net: the point share (31%) is probably an over-estimate of the true *canonical* splice share among LoF families and an under-estimate of the *splice-affecting* share; no direction can be given for the sum.

## 8 · What holds, what does not

**Holds [WWOX datum].**
- 13 independent families (31.0%, 19.1-46.0) carry 8 distinct canonical splice alleles; the consequence of each is resolved at prediction tier by exon arithmetic on NM_016373.4, and at measured tier (exon skipping with frameshift) for three alleles in 5 families.
- No frame-restoring co-skip keeps both WW domains and the catalytic residues: the reach of R-skip-frame is 0 of 42 under any of the three denominators. This is arithmetic on the transcript and the UniProt domain map, independent of any assay.
- No oligonucleotide route can restore a destroyed invariant site (restates the repository's earlier position); site restoration is a DNA-level question reaching 11 of 42 families through single-base alleles in principle.

**Does not hold / not established.**
- No consequence of A1, A4, A5, A7, A8 has been measured; no allele has been tested with an NMD block, a quantified aberrant:normal ratio, or any correction arm; no WWOX splice-modulating experiment of any kind exists (0 records for `WWOX antisense oligonucleotide`).
- The R-cryptic count is not a measurement: it rests on dinucleotide presence plus a crude score; a real predictor lookup (SpliceAI or MaxEntScan) was not reachable and is the cheapest upgrade.
- The exon-skip frame statements for A2, A3, A6 are measured only at abstract depth (A2, A6) or in a minigene (A3); neither measurement quantified a minor cryptic product.
- "Plausible in principle" is a screen, not a function prediction; the earlier repository analysis (D-30) shows an in-frame product can be non-functional.

## 9 · Rival explanation

The 13 families may over-represent alleles that are easy to find in consanguineous and founder populations and under-represent splice alleles whose outcome is leaky (hypomorphic) and whose carriers present as the milder SCAR12 phenotype and sit outside the LoF denominator altogether. If leaky splice alleles are the ones where an RNA-level lever would pay off, the numerical reach found here (0 to 3 families of 42) would be a property of the LoF denominator, not of splice-modulating strategies in WWOX: the more promising population would be the missense/splice-leaky (N/M, M/M) families that this window did not enumerate. A second rival for A1: the Saudi and UAE `c.606-1G>A` homozygotes behaving as nulls (earlier repository natural experiment) is consistent both with the in-frame exon-7-skipped protein being non-functional *and* with a cryptic-site product being non-functional; the numbers here cannot tell them apart.

## 10 · Decision it changes

Pre-fixed rule, applied literally: R-cryptic reaches 6 families (14.3%, ≥ 6 and ≥ 14%), 3 alleles, not one founder lineage → **"Reopen" by the letter, at the edge of every threshold**. R-skip-frame reaches 0 families. Reading the same data with two screens that § 0 lacked (measured outcome; crude strength), the reach falls to 3 families (7.1%, CI 2.5-19.0), one allele → **"Indeterminate" (3-5 families)**.

**Recommended reading (interpretation, not a datum):** do **not** reopen splice-modulating strategies as a programme on a numeric basis. The RNA-level co-skip route is closed numerically (0 of 42), and the only RNA-level route with a remaining numerical footprint (R-cryptic) depends on a measurement that does not exist and on three families of one allele. What the numbers do support:
1. **The first realistic RNA-level target, if one is wanted, is `c.606-1G>A`** (3 families, 7.1% of 42; 8.6% of 35): it is the recurrent splice allele with no measured outcome, with two in-frame cryptic candidates of non-inferior crude strength, and with a natural default (exon 7 skip) already judged non-functional. The one measurement that would settle it is the RNA readout of that allele (patient-derived cells, with and without an NMD pathway block) — an assay measurement, never a dose or a compound.
2. **The larger numerical footprint is R-site**: 11 of 42 families (26.2%) carry a single-base canonical splice allele, plus 2 deletion alleles. This is a DNA-level question, outside splice modulation, and is the route the earlier repository analysis already named.
3. **The reference genotype class is not in the 42**, and the splice result does not transfer to it numerically; its class-level route (cryptic +6 in-frame) is the same R-cryptic question on a different allele and is equally unmeasured.

## 11 · Next step

1. File this as the numeric basis for the splice axis on the roadmap: R-skip-frame closed numerically; R-cryptic indeterminate on one allele; R-site is DNA-level. No commit candidate written here.
2. Cheapest upgrade: run SpliceAI and MaxEntScan on A1, A2, A6 and the reference allele from a host with access (the public lookup was unreachable here) and replace the crude screen.
3. Resolve the measured tier at full text for A2 (PMID 30853297) and A6 (PMID 38407561), which are abstract-depth only, and read whether a minor cryptic product was reported.
4. Enumerate the missense/splice-leaky families (set B of ADV-616, about 30) before concluding on splice-modulating strategies in WWOX as a whole; this window enumerated only the LoF/LoF set.

## 12 · Provenance and receipts

- **No full text was read in this window.** PubMed metadata only (two records, § 2); sequences from NCBI nuccore (NM_016373.4; NC_000016.10 windows) and UniProt Q9NZC7; repository analyses read as documents (listed in § 2). No `FULLTEXT_READ_RECEIPT` is claimed and none was appended; the ledger is not touched from a task branch.
- Measured-allele statements (PMIDs 39101447, 38407561, 30853297) are taken from the repository's earlier census, which cites them at the depth stated in § 3; this window did not re-read them.
- PubMed attribution: article metadata retrieved through the PubMed tools, DOIs [10.1038/s41374-020-0466-8](https://doi.org/10.1038/s41374-020-0466-8) and [10.1080/15257770.2026.2624447](https://doi.org/10.1080/15257770.2026.2624447).
- Method for computed fields: CDS and exon boundaries from NM_016373.4 (CDS 126-1370 of the mRNA record); exon skip = removal of the exon's coding nucleotides and re-translation to the first stop; NMD call = stop ≥ 55 nt upstream of the last junction of the modified transcript (prediction only); in-frame cryptic candidates = `AG` (acceptors) or `GT` (donors) within 60 nt, rebuilt into a full coding sequence and kept only if the ORF reaches the native-length stop; domain screen from UniProt features. The deleted-allele rows (A7, A8) use the reference sequence and are approximate. Script: `ADV-617_compute.py`.
