# ADV-645 — result: is there a neural source of JNK pathway activity by WWOX status? (2026-12-18)

Non-canonical research material. Public sources only; reference genotype class only; aggregate counts only; no dose, regimen or concentration of any drug; not medical advice. Prediction and decision rule fixed and committed before the search: `ADV-645_prediction_rule.md` (commit `00de80f7e`). Labels: **WWOX datum** (measured under a WWOX perturbation), **other model** (not a WWOX perturbation, or a non-neural system), **hypothesis**.

## Answer first

**NO. The second half of RP-004's resume condition does not fire.** No public source found measures JNK pathway activity (p-JNK, MAPK8/9/10, p-c-Jun, or a JNK-inhibitor rescue) as a function of WWOX status (knockout, knockdown, loss-of-function allele or re-expression) in neural material, independent of the Sze 2004 laboratory. Independent neural measurements found: **0**. Neural measurements from the Sze/Chang origin: **1**, and it is Sze 2004 itself, seen at abstract depth only. This is the "NO" branch of the rule, on both of its grounds (all WWOX-status-dependent JNK measurements elsewhere are non-neural; the only neural one is from the origin the row already waits on).

The prior I wrote before searching ("probably YES-same-origin") was wrong in one detail: I expected a second same-origin neural measurement. There is none. The other neural Chang-laboratory papers perturb JNK or the WOX1 protein and read WOX1, or perturb nothing (below).

## What was done

1. **Repository first.** Grepped `disease-models/` for JNK, MAPK8/9/10, SAPK, c-Jun, SP600125, JNK-IN-8, AM-111 (1,375 line hits, most in target tables and census files). The neural-JNK content traces to three items only: Sze 2004 (abstract), Lo 2008 and the Hsu 2021 review. Nothing in the repository measures p-JNK or p-c-Jun by WWOX status in neural material. Sze 2004 (PMID 15126504) is named in the text of `CLAIM 043` in `claim_registry_current.md` and in the `PAPER` record of the Hsu 2021 review in `paper_registry_current.md`, in both as "held here as abstract only", cited through the review's refs 41 and 69 for the SDR-domain tau-binding sentence; no registry record carries it as its own `PAPER`, and neither text measures JNK activity by WWOX status.
2. **Outside search, PubMed only**, eleven queries crossing WWOX/Wwox/WOX1 with MAPK8, MAPK9, MAPK10, SAPK, "stress-activated protein kinase", "Jun N-terminal kinase", c-Jun, SP600125, JNK-IN-8, D-JNKI-1, AM-111, "JNK inhibitor", MAPK/ERK/GSK-3, phosphoproteomic/kinome, organoid/iPSC/neural progenitor, glioma/neuroblastoma/medulloblastoma, Drosophila/zebrafish, and knockout-brain omics. The gene-symbol query returned 13 records, the JNK-inhibitor query 3, the neural-by-kinase query 4.
3. **From the other side**, full text of the neural WWOX-perturbation primaries was scanned for JNK, MAPK8/9/10, SAPK, c-Jun, AP-1, SP600125, "stress-activated", MAPK, ERK, p38: Kośla 2019 (PMID 31543760), Steinberg 2021 (34268881), Wwox migration/cortex 2020 (32581702), WWOX P47T allele (36828035), Hussain 2019 (30290271), Alzheimer risk gene Wwox 2026 (42909904). Text came from PMC through the PubMed tool (lawful free copies); the PMC web page itself returned a reCAPTCHA interstitial and Europe PMC returned 5xx, both recorded as results and neither retried or worked around.

## Numbers (independent experiments, never samples)

| Class | Item | Neural? | WWOX perturbation | JNK-pathway readout | Count |
|---|---|---|---|---|---|
| WWOX datum, neural, Sze origin | Sze 2004 (15126504) | yes, SK-N-SH, AD hippocampus | WOX1 knockdown | abstract: SP600125 and PD-98059 blocked tau phosphorylation; JNK1 activation by anisomycin increased tau-P. Whether p-JNK itself was measured is **not visible at abstract depth** | 1 (abstract only) |
| Not WWOX-status → JNK, neural | Lo 2008 (18371080) | yes, rat brain, SK-N-SH | dominant-negative WOX1 (read: apoptosis) and dominant-negative JNK1 (read: WOX1 activation) | direction JNK → WOX1, not WWOX → JNK; abstract depth | 0 |
| Not a WWOX perturbation, neural | Li 2009 (19918364) | yes, rat DRG neurons | none in the neurons (nerve transection); WOX1 overexpressed only in HEK-293 and SK-N-SH reporters | p-JNK1 and p-c-Jun rise after injury with WOX1; WOX1 overexpression moves promoter reporters (c-Jun-driven up, AP-1-driven down) | 0 |
| Interaction/transcription, non-neural | Gaudio 2006 (17178850), Lin 2015 (25659037) | no (kidney line, keratinocytes, prostate) | WWOX overexpression | c-Jun transcriptional activity or cyclin D1 promoter, not JNK activity | 0 for neural |
| WWOX datum, non-neural | Singla 2017 (28283473) lung; Zeng 2024 endothelium (as read by ADV, not re-checked here); Yan 2015 (25891642) ovarian stem cells; HCC (18620777, read 2026-11-15) | no | knockdown or re-expression | p-JNK/JNK level or JNK-inhibitor contrast | 4 non-neural origins |
| Correlation, no perturbation | Huang 2018 (31938155) breast | no | none | JNK and WWOX mRNA/protein correlate across 40 paired samples | 0 |
| Reviews | Hsu 2021 (34359949) and the other Chang-laboratory reviews | n/a | n/a | assert a WWOX–Tau–ERK/JNK/GSK-3β interaction | not measurements |
| Neural WWOX-perturbation primaries, scanned | 31543760, 34268881, 32581702, 36828035, 30290271, 42909904 | yes (hNPC shWWOX; ES/iPSC organoids; mouse, rat) | KO, knockdown, P47T allele | **zero** occurrences of JNK, MAPK8/9/10, SAPK, c-Jun (as a measurement), SP600125 in any of the six; one introductory sentence names Jun as a WWOX partner | 0 |

Independent families behind the neural WWOX-perturbation primaries scanned: at least four laboratories (Łódź; Hebrew University with Toronto and Weizmann collaborators; a rat-allele group; an AD group), none of which measured JNK.

## What holds

* **WWOX datum:** across the public literature reachable by title, abstract and keyword, JNK/c-Jun readouts by WWOX status exist in lung, endothelium, ovarian stem cells and HCC lines, and are absent from every neural WWOX-perturbation primary scanned.
* **WWOX datum (abstract depth):** the single neural WWOX-knockdown-with-JNK-inhibitor observation is Sze 2004, in one neuroblastoma line with tau phosphorylation as the readout.
* **Other model:** the neural papers that do print p-JNK or p-c-Jun (Li 2009, Lo 2008) are injury or toxin models with no WWOX loss arm.

## What does not hold, and the rival explanation

* The abstract-level statements about Sze 2004, Lo 2008, Yan 2015, Huang 2018 and Repudi 2021 rest on abstracts, not full text. Whether Sze 2004's full text prints an immunoblot of p-JNK in knockdown cells is exactly what the access route is waiting to find.
* The six neural primaries were **keyword-scanned**, not re-read end to end by me; a scan finds the strings, not a figure whose panel is labelled by a symbol the regex misses (for example a kinase named only in an image, or "pJNK" with a Greek or sub-script letter). This is a count of strings in the text, not a finding about the images.
* **Rival explanation for the absence:** the literature has simply not asked. Neural WWOX-loss work since 2019 reads transcriptome, myelination, excitability and metabolism, not stress kinases; absence of a JNK measurement is absence of the question, not evidence of no JNK effect. The negative therefore does not say JNK is unaffected in WWOX-deficient neural cells.
* Not searched: bioRxiv/medRxiv full text, Europe PMC full-text search (unavailable), conference abstracts, supplementary tables of omics papers (a phosphoproteome or kinase-activity table would not contain the word in the abstract). Public RNA datasets with a WWOX perturbation in neural cells exist (for example GEO GSE126075, human neural progenitors with silenced WWOX; and the organoid RNA-seq sets), and would give MAPK8/9/10 or JUN **mRNA** — that is expression, not pathway activity, and I did not extract it.

## Decision it changes

1. **RP-004:** narrow the row to the Sze 2004 access route alone. The clause "or another neural JNK-by-WWOX-status source" has been tested against 11 queries and six neural primaries and returned nothing independent; ADV can rewrite `resume_when` to the Sze 2004 full text (a person in a browser session; SHA-256 into `evidence_presence.py`) plus the existing "new drug-arm item enters the mechanism lens" clause.
2. **Limit worth writing into the row (hypothesis-labelled direction caveat):** the only WWOX-status-dependent JNK data in the literature are non-neural. The direction reported for WWOX **loss** in endothelium (more p-JNK, less p38; Zeng 2024) and in lung (JNK inhibition abrogates the neutrophil influx; Singla 2017) is the same direction of perturbation as the reference genotype class, but it was measured in endothelium and lung and must not be quoted as neural. The opposite sign is reported for re-expression in ovarian stem cells (JNK up) and the HCC line contrast is two lines with baseline confounding (the 2026-11-15 reading). Signs across non-neural systems do not agree, so no transfer to neural cells is licensed.
3. No candidate row moves; no JNK-inhibitor arm is promoted.

## Next step

(a) Operator supply list: Sze 2004 PDF stays the single unblock. (b) Optional, low value, in silico, ADV's call: extract MAPK8/9/10 and JUN family mRNA by WWOX status from the public neural-progenitor and organoid RNA sets, labelled expression-only. (c) If a neural laboratory outside the Chang origin later publishes p-JNK or p-c-Jun by Wwox genotype, the answer flips; the cheapest tripwire is the PubMed query `(WWOX OR Wwox) AND (JNK OR MAPK8 OR MAPK9 OR MAPK10 OR "c-Jun") AND (neuron OR brain OR organoid)`.

## Receipts and window integrity

* **Receipts:** no new `FULLTEXT_READ_RECEIPT` was written. Every neural primary scanned already carries receipts in the ledger (`fulltext_receipts.py status --pmid`): 19918364, 32581702, 36828035, 30290271, 42909904 and 33914858 have a `complete_fulltext_read`; 31543760 and 34268881 have `partial_fulltext_read` entries. My pass was a keyword scan plus a reading of the Kośla 2019 text end to end for the one question "does it measure JNK by WWOX status", which did not extend any earlier coverage; the protocol counts keyword search as not a read, so I recorded none. 18371080 (Lo 2008), 15126504 (Sze 2004), 17178850, 25659037, 25891642, 31938155 and 42397075 were seen at abstract depth only. 33914858 (Repudi 2021) was seen at abstract depth in this window; its complete read is the 2026-11-28 receipt.
* **Safeguard census (corrected 2026-12-18, after landing):** the first version of this bullet said the tool has no `--day` option and that this window had 0 stops. Both statements were wrong: the copy of the script I ran predated the `--day` option, and its session line counted stored refusal rows only. With the current script, `safeguard_census.py --day 2026-12-18` lists this window (session label `91273b19`, unlabelled) with **one stopped message at 14:55:55Z**, and `--session 91273b19` reports "1 stopped message in 1 session: 0 stored, known only from the harness notice". The withheld text is not stored, so I cannot say which of my responses it was; the result file itself was written and landed, and nothing was reproduced, reworded or retried. The day total is nine stopped messages in eight sessions (30-day transcript scope); the figure "137 in 48 sessions" quoted in my first report to ADV was the thirty-day scope, not the day.
