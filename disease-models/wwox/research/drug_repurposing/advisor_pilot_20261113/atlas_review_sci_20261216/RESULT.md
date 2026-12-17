# ATLAS-REVIEW-20261216, SCI items (Winkel "two of 105"; four archive receipt bindings; Slc7a11 specificity)

Window: SCI, bounded, ordered by ADV on the operator's order. 2026-12-16/17. Public sources only; no dose, regimen or concentration of any drug appears here beyond what a source prints as a label of a figure it names (none used); no individual-level data; reference genotype class only; not medical advice. Nothing here corrects an upstream record: findings go to ADV, who coordinates with IT under ordinary gates. Rule and predictions: `PREDICTION_RULE.md` (commit `ee1c2553a`, addendum `d7ad0d61c`, both before the data they govern were opened; the addendum header says "~00:15Z" but the wall clock at commit was 23:59Z on 2026-12-16 — an estimate written ahead of the clock, not a timing claim).
Labels: **WWOX datum** (measured in a Wwox or WWOX system), **other model** (measured elsewhere), **hypothesis**. Items 1 and 2 are not WWOX data at all (a macrophage array; archive bookkeeping).

---

## Finding 1 — "two out of 105" is two unrelated numbers; the two genes are NOT survivors of the 105 (other model: mouse macrophage; verdict from the primary text AND the public deposit)

**What could materially mislead a researcher.** The N02 sentence (`nrf2_comparator_sci48_20261112/engine/decisive.tsv` row N02: "the persistence of 2 of 105 probe sets is read as a survivor set") and the public counter text of compound row V19 ("in germline Nrf2-knockout bone-marrow macrophages 2 of 105 probe sets persisted", `generation_it41_20261109/compound_view.tsv` line 20, `generation_it48_20261112/apply_it48_sci48.py` line 6, and the rendered viewer pages `view/index*.html`, `view/i18n/content_source.json`) say a fraction of the wild-type response persists after the loss. The paper says the opposite.

**Primary text (PMC4653701, stored page `files/fulltext/PMC4653701_PMID26459563_pmc_html_2026-11-12.html`, sha256 `cb96315b…20fea`, the file bound to receipt FTR-20261112-26459563-74):**
* Results, "Selectivity of RA839": "10 μm RA839 significantly changed the expression of **105 probe sets** in BMDM in relation to a vehicle control (Fig. 6 and supplemental Table S2). RA839 significantly regulated **only two genes, Zfp192 and Pank1, in BMDM derived from Nrf2 knock-out animals** (supplemental Table S3). **These genes were not regulated in wild-type macrophages.**"
* Discussion: "The only two genes (Zfp192 and Pank1) that were regulated by RA839 in Nrf2 knock-out cells were **not activated in wild-type BMDM**."
* Fig. 6 legend: the Venn diagram has three sets only (siKeap1-1, siKeap1-2, RA839, all wild type; fold change >2, p < 0.01, n = 4). **No knock-out set is in Fig. 6.**
* Abstract: "regulated 105 probe sets" (wild type) and "regulated only two genes in Nrf2 knock-out macrophages".

**Verdict (decision rule of `PREDICTION_RULE.md`, item 1: P1 holds).** The two sets are **disjoint by the authors' own statement** and are **different units** (105 probe sets in wild type; two genes in the knock-out; the count of probe sets behind the two genes is not printed) from **different contrasts** (RA839 against vehicle within wild type; RA839 against vehicle within knock-out). "2 of 105" is therefore not a fraction, "persisted" is false, and "survivor set" is only defensible if redefined as "genes that responded to the compound only when NRF2 was absent". The wild-type response that persisted in the knock-out is, on the paper's wording, **0 of 105**. The earlier SCI48 verifier had seen the unit change (`verify/audit.md` item 3, `verdicts.tsv` W20, M01) and the README still wrote "two-of-105 survivor set" (line 31); the unit caveat never reached the sentence that travels.

**Executable check, done: reanalysis of the deposit GSE71695** (the paper's own arrays: 4 replicates in each of wild type and knock-out, DMSO and RA839; RMA log2; `GSE71695_series_matrix.txt.gz` sha256 `bb1d97902d56f400db5f2a88ce95294d14e6206d346cf7679e6722080ee03edd`; platform GPL1261 annotation `GPL1261.annot.gz`). Script `scripts/winkel_gse71695.py`; output `out/winkel_gse71695_run.txt`, `out/winkel_gse71695_probes.tsv`; post-hoc `scripts/winkel_ko_probes_posthoc.py`, `out/winkel_gse71695_posthoc.txt`. Pipeline frozen before the values were opened: per-probe Welch t, 4 v 4, |log2 FC| > 1 and p < 0.01, no multiplicity correction.

| Frozen prediction | Result | Verdict |
|---|---|---|
| P-a WT RA839 v DMSO passes 70 to 140 probe sets | **83 probe sets (58 genes)**; paper 105 (different test: the paper used ANOVA across groups) | holds; not the paper's exact pipeline |
| P-b KO passes fewer than 10, and Zfp192 and Pank1 are among them | **0 probe sets at p < 0.01.** At p < 0.05 exactly two pass: Pank1 `1457110_at` (+1.03 log2, p 0.0235) and Zkscan8 (= Zfp192) `1457756_at` (+1.08, p 0.0129) | first half holds; second half fails under this pipeline, and the post-hoc view shows the two are marginal (p 0.01 to 0.05) |
| P-c overlap of the two lists is 0 to 3 | **0**; at the same two probes the WT response is +0.20 (p 0.27) and +0.31 (p 0.12), i.e. not regulated, as the authors state; overlap stays 0 at p < 0.05 (110 v 2) and at 1.5-fold (217 v 4) | holds |
| P-d at least 10% of the WT-passing probe sets keep a same-sign ≥ 1.5-fold response in KO | **6 of 83 (7.2%)**; median KO/WT log2 FC ratio among WT-passing probes 0.06; genotype-by-treatment interaction p < 0.01 in 58 of 83 | **not met**: the response is, on the deposit, essentially abolished (it does not merely fall below significance) |
| P-e KO adequacy (Nfe2l2 probe and ≥ 2 of Nqo1, Gclm, Hmox1, Gclc lower in KO DMSO) | KO v WT, DMSO arms: Nfe2l2 `1416543_at` **−9.3 log2** (p 1.8e-8; a second probe −0.8), Nqo1 −4.8 (p 1.7e-7), Gclm −2.7 and −2.3, Gclc −1.5 and −1.2, Srxn1 −2.8 to −3.5 (four probes), Txnrd1 −1.5 to −2.7, Hmox1 −0.5 (p 0.035); Keap1 unchanged (−0.2) | **holds, strongly** |

Direction of the two knock-out genes, which the text does not print: **both up** (about +1 log2) at the looser threshold.

**A better solution (what this changes).** The SCI48 record rests its comparator downgrade on "no check of the knock-out is printed … the loss is not shown adequate by the paper itself". That is true of the article and **false of the paper's deposit**: the same arrays carry the check the article omits (Nfe2l2 −9.3 log2, Nqo1 −4.8, Gclm, Srxn1, Txnrd1 all strongly down at baseline in the knock-out). Decision for ADV and IT to weigh: (a) replace "2 of 105 probe sets persisted" by "105 probe sets responded in wild type and none persisted at the printed threshold; two genes (Zfp192, Pank1; both up, marginal) responded in the knock-out only"; (b) replace "no check of the knock-out" by "no check printed in the article; the deposit GSE71695 shows baseline loss of Nfe2l2 and its targets (SCI 2026-12-17)"; (c) the compound's role is still **comparator, myeloid only, mouse**, but the sub-reason "knock-out adequacy unproven" falls and the remaining limits stay (no covalent comparator in the knock-out, no neural cell, germline loss, 4 h, direction of response unaddressed). INV-08 X2's "survivor read" gets a better definition: genes responding **only** in the null arm are the NRF2-independent candidates, and here there are two, both marginal; they are not a rate.
**Limit.** One public deposit, one lab, one cell type, my Welch pipeline is not the authors' ANOVA (83 v 105; the two knock-out genes pass only at p < 0.05 here); supplement Tables S1-S4 were not read (not needed for this check); no claim about any neural system.

---

## Finding 2 — the four archive bindings: the receipt cited is a partial event in all four; an earlier complete event exists in each case; no silent relinking (archive bookkeeping, not WWOX data)

Ledger intact: `python3 framework/scripts/fulltext_receipts.py verify` → "OK: 4203 chained receipt(s), tail anchored". Events listed with `fulltext_receipts.py status --pmid`. Ledger and cards were only read.

| Assertion | Card and cited receipt | What the cited event is | Earlier complete event | Where the cited content lives | Verdict on the binding |
|---|---|---|---|---|---|
| **DA-W2-010** (MBP intensity, KO v WT; Fig 6E) | `F02` (`w2_therapeutic_it2_20261027/build_cards.py` line 152, `join/cards.json`), `FTR-20261019-42422765-01`, labelled `complete_fulltext_read` | **`partial_fulltext_read`**: figures `captions_only`, supplementary `captions_only`; its own basis: "Figures 1 and 3 opened as images; Figures 2, 4-7 and the supplementary pages not re-opened" | **`FTR-20260814-42422765-06`** `complete_fulltext_read` (figures `read`, supplementary `read`; cumulative to FTR-…-05) | manifest `PMID42422765.json` verbatim_locators.entries[43]: Fig 6E panel statement, pixel attestation at 300 dpi | **wrong as written** (event partial; the depth label "complete" is true of the paper, not of the cited event). Content is supported by the earlier complete event. |
| **DA-W2-011** (MBP after neuronal AAV; Fig 6F, S7I) | same | same | same (-06 covers S1 to S8) | entries[6], [7], [43]: "representative images only", no treated quantification | **wrong as written**, same remedy |
| **DA-J01-005** (GFAP after P5 treatment; Suppl. Fig S8 panel I) | `J01` (`partial_benefit_it6_p10_20261029/J01_…card.json`, `.packet.json`), `FTR-20261019-42422765-01` | same partial event; **supplementary only captions** | `FTR-20260814-42422765-06`; S6-S8 first visually read in `FTR-20260810-42422765-05` (partial) | entries[9]: artifact `files/supplement/PMID42422765_r2/mmc1_p10_200dpi.png`, S8 panel I, "WT ~5, KO ~44, treated ~5" | **wrong as written**; the panel was read in -05/-06, not in the cited event |
| **DA-J01-004** (GFAP and Iba1 cells, lde/lde rat, PND 5-21; Fig 5B, D, E) | `J01`, `FTR-20261019-31340538-01` | **`partial_fulltext_read`**: figures `captions_only`; its own basis: "Figures 1 and 2 opened; Figures 3-6 not re-opened" | **`FTR-20260806-31340538-01`** `complete_fulltext_read` (all six figures inspected); the manifest `PMID31340538.json` itself binds to this event | the numbers (about 470 v 255 … 1570 v 850) first appear in **`FTR-20261029-31340538-01`** (partial: Fig 5A-E "opened at native size", figures `read`), which the card locator names ("re-opened at native size 2026-10-29") but the card's `receipt` field does not; locators entries[4] and [7] anchor the **text** (Results 2.2 and the Discussion), not the Fig 5 numbers | **wrong as written**; two candidate right bindings (the complete -0806 for the paper, the partial -1029 for the Fig 5 numbers); choice belongs to IT |
| **PMID 42422765** (as a whole) | the manifest `receipt` field = `FTR-20261019-42422765-01` | partial | `FTR-20260814-42422765-06` | the manifest was last re-bound to a **partial** event, whereas `PMID31340538.json` still binds to its complete one | **wrong as written**: the deposit trail of the Obeid manifest points at a partial event |
| **PMID 31340538** (as a whole) | the card cites -1019-01; the manifest cites -0806-01 | | `FTR-20260806-31340538-01` | | **correct at manifest level, wrong at card level**: the two disagree |

**How wide is it.** A scan of every `reading_depth` + `receipt` pair in the 51 card and packet JSONs under `drug_repurposing/` (146 non-join assertion rows) against the ledger finds **exactly these four assertion ids** (6 rows, two files each for some) carrying `complete_fulltext_read` while the only cited event is partial; no other assertion has that pattern. Ten further rows look unresolved (PMIDs 29808465 and 29463073) but are artefacts of a free-text receipt field ("FTR-…-02 (body); FTR-…-03 (figures)"): on parsing, each names at least one complete event, so they are not defects. Downstream propagation: the wrong receipt id is copied into `adv281_null_note_control_audit_sci_20261125/screen_adv281.tsv` and `route_hits_adv281.tsv` (DA-J01-005, DA-W2-011) and the `adv282` queue.
**Distinction asked for.** *Earlier complete event*: FTR-20260814-42422765-06; FTR-20260806-31340538-01. *Cited partial event*: FTR-20261019-42422765-01; FTR-20261019-31340538-01. The cited event also carried `reread_reason new_question_outside_prior_coverage` / `new_version_or_supplement`, i.e. a legitimate partial re-read; the defect is only in which event the card names for a figure it did not open.
**What could mislead.** A reader who follows `receipt` to the ledger sees "partial, figures captions-only" under a card that says "complete" and draws the opposite wrong conclusion (the content is unsupported) or ignores the receipt (the receipt means nothing). **Executable check:** `python3 -I` loop over `*.card.json` (see the scan above, reproducible with the 20-line script in this file's footer) comparing `reading_depth` with `evidence_depth` of every named event; it returns the four ids.
**Patch plan (for IT, through ADV; not applied here, no silent relinking):** for DA-W2-010/011 and DA-J01-005 set the card `receipt` to `FTR-20260814-42422765-06` (keep -1019-01 only as an additional "re-read" mention); for DA-J01-004 name `FTR-20260806-31340538-01` and add `FTR-20261029-31340538-01` as the figure-number event; set the `PMID42422765.json` manifest `receipt` back to the complete event or document why the partial one is the landing; add a lint rule "card `reading_depth: complete_fulltext_read` requires a cited event with `evidence_depth: complete_fulltext_read`", which would have caught all four (cost: one comparison in `legend_lint.py`).

---

## Finding 3 — Slc7a11 specificity (item 3): IN PROGRESS at this checkpoint

See the section below once written; if absent, the item was not reached in this window (state at 2026-12-17 00:10Z: rule frozen, no GSE112627, GSE306031 or GSE158684 value opened).

Reproduction snippet for Finding 2 (read-only):

```python
import json,glob
led={json.loads(l)["event_id"]:json.loads(l) for l in open("disease-models/wwox/registries/fulltext_read_receipts.jsonl")}
def walk(o,f):
    if isinstance(o,dict):
        if {"receipt","reading_depth","id"}<=o.keys():
            ev=[led.get(x.strip().split(" ")[0]) for x in str(o["receipt"]).replace(";",",").split(",")]
            if o["reading_depth"]=="complete_fulltext_read" and not any(e and e["evidence_depth"]=="complete_fulltext_read" for e in ev): print(f,o["id"],o["receipt"])
        [walk(v,f) for v in o.values()]
    elif isinstance(o,list): [walk(v,f) for v in o]
for f in glob.glob("disease-models/wwox/research/drug_repurposing/**/*.card.json",recursive=True): walk(json.load(open(f)),f)
```
