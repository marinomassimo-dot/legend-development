# ADV-696 — did today's corrections reach every copy?

**Window:** IT Orchestrator, 2026-12-19. **Report only: no file edited, no delivered artefact touched.** Held material only. No dose or clinical figure.

## Answer first

**Every correction is in force everywhere I could look, and no superseded value stands uncorrected in any tracked file of the public edition.** In the population below, every surviving mention of the four superseded values sits inside a correction, a quotation of the withdrawn claim, or a description of the defect, each read by hand (13 pattern-file combinations in 7 files). **One item is not a stale number but a residue of the old scale**, in a delivered bundle that should be flagged and left: the follow-up bundle carries the Cochran statistic on **raw peak differences** (Q 5.39, correct tail 0.0675) and not the log-ratio statistic beside it (Q 6.35, p 0.042). Its arithmetic is right, its prose carries the caveat, and its conclusion is not inverted. Details in section 3.

## Step 0 and population

* Duplicate check: no propagation check of today's corrections exists (repository text, and file names under `files/`).
* Population: **1,048 text files (464 distinct contents; .md .json .tsv .txt .py .jsonl .csv .ack) written or changed since 2026-12-19 00:00**, across the root checkout, every worktree under `.claude/worktrees/` and `files/coordination/`; `files/fulltext`, `files/supplement`, `.git`, `_external_repos`, caches and the scan's own ADV-696 files excluded; identical contents counted once. A value corrected today cannot have been written before today, so older files are out of population by construction. **Not scannable:** chat and cross-session messages (not files), PDFs and spreadsheets, and the held third-party workbook, which still prints its own eight (the deposit is not ours to edit).
* Method: `ADV-696_scan.py` (4 superseded-value patterns, 3 corrected-value patterns, line numbers only); output `ADV-696_scan_output.txt`. The first run matched its own source (the ADV-687 lesson: a detector's corpus must not hold the detector), so its own files are excluded and the whole scan was re-run.

## 1 Superseded values and where each still appears

| value | what it should now say | where it still appears (file, lines) | status |
|---|---|---|---|
| **S1 tail "p ≈ 0.25"** (the 4-df formula on a 2-df statistic) | 0.0675 for Q = 5.39 on 2 df | `RADAR-1912-A-ADV.md` 10, 13 (inside the correction block at its head); `RADAR-1912-A-HE.md` 8, 12, 31, 50 (quoted as the withdrawn claim, then "wrong", "withdraw"); `RADAR-1912-A-HE_analysis.py` / `_output.txt` label "the figure ADV quoted (5.39 / 0.25)" beside the correct 0.068 computed on the same line | **corrected beside, every instance** |
| **S2 "indistinguishable from one common effect"** | withdrawn; heterogeneity borderline, unresolved | ADV 11, 46; HE 8, 17, 50; HE_analysis.py 2; `RADAR-1912-A.ack` 43 | **withdrawn in text, every instance** |
| **S3 group size 8 for the two acetyl-SPM conditions** | 6 each (no raw cell supports 8) | ADV 78 (the defect paragraph); IT.md 19, 20; `RADAR-1912-A-IT_output.txt` 13; `RADAR-20261219-FOLLOWUP/audit/chart.py` 20 ("six raw columns despite a summary count of eight") | **each instance states the defect**; the bundle's `reported_peaks.tsv` carries raw_n 6 for both |
| **S4 SEM ± 2.75 for the higher-loading acetyl-SPM peak** | 29.57 ± 3.18 (six cells) | ADV 35 ("corrected from ± 2.75"); IT.md 20, 23; ack 44 | **corrected beside, every instance** |

**Tracked repository (the public edition): 0 hits for S1–S4 outside correction text.** The one repository location that carries the correction is the 2026-11-21 meeting record, line 2,413 in the main-branch copy ("0.0675, not 0.25"), already landed. The follow-up bundle, the radar responses and the receipt live in `files/coordination/` (untracked).

## 2 Wrong versus superseded

* **Wrong:** S1 (a formula error), S3 (a count no cell supports), S4 (a SEM that matched eight, not six).
* **Superseded by a better scale, not wrong arithmetic:** the raw differences. In `RADAR-1912-A-HE_output.txt`: CBZ −10.55, OXC −4.45, LTG −6.57 against baselines 21.1, 19.3, 16.5, and the Q on them (5.39, p 0.068, correct) against the Q on log ratios (6.35, p 0.042). The first is a correct number on the wrong comparison when read across drugs.

## 3 What needs a decision (flag, not edit)

1. **The follow-up bundle ships the raw-difference statistic without the log-ratio one.** `RADAR-20261219-FOLLOWUP/public/heterogeneity.tsv` row AcSpd: fixed mean difference −7.47, Q 5.3909, 2 df, tail 0.0675; `FOLLOWUP.md` line 63: "Q = 5.391 on two degrees of freedom gives an approximate P = 0.0675. Alternative ratio analyses were sensitive to method. The available results establish neither a difference between the drugs nor equivalence." `FOLLOWUP_METHODS.md` line 13: the Q "is a sensitivity calculation on peak differences using estimated variances. It does not account for peak selection or prove common effects."
   * What is right: the tail, the six-cell recomputation, the hedge, and the peak-timing caveat (line 51: "a peak comparison therefore mixes response magnitude with timing").
   * What is missing: the log-ratio Q 6.35 (p 0.042; 0.056 to 0.10 by bootstrap and F) that the harness seat computed at 08:09; the bundle was written at 08:24, so its author could have carried it. The bundle's table of changes at 8 ms (−10.39, −4.58, −6.57) is labelled "in workbook units", with baselines in the same table, and no between-drug comparison is drawn from it.
   * Effect on the conclusion: none; both scales give a borderline result and the page says so. A reader who stops at the table of the TSV sees only the raw-scale Q.
   * Status: **delivered artefact**; `public/SHA256SUMS` matches both files today and the v2 zip holds identical copies (67 of 67 compared members), so an edit would break the sums. **Flag, leave.** If the bundle is re-issued, add the log-ratio row beside it; I did not do that.
2. **IT's own recommended one-line note (Fig 3D 1 mM acetyl-SPM error bars not to be reused) was not placed anywhere beyond the radar responses and the bundle's review correction.** `araki/REPORT.md` has no Fig 3D statement to correct, so nothing misleads today; the note would protect a later reader. My own item from the 08:08 report; not done.
3. **Receipt:** `RADAR-1912-A.ack` records `response_sha256` 1ea63187…; `sha256sum` of `RADAR-1912-A-ADV.md` today gives the same value, so the receipt is intact and covers the **corrected** file. The first version of the response, as first delivered, is not among the files scanned (I looked nowhere else); it survives only as quotations in `RADAR-1912-A-HE.md` line 8. The correction is recorded at the head of the file and in the ack, not in a separate record.

## 4 Limits

Pattern-based: a stale value written in a form the four patterns miss (a spelled-out number, an image, a table cell split across lines) would pass. The values checked are the four named in the brief; the corrected values in ADV's body were also matched against the harness seat's own output (bootstrap 0.056 and 0.071, F(2,46) 2.41 p 0.10, random-effects 0.618 with 0.469 to 0.813, leave-one-out maximum 14.34 all appear there), but I did not recompute them from the workbook. The messages in which the wrong numbers were first relayed are not files. A hit count in a correction block is not evidence the correction is right, only that it is there.

## Files

`ADV-696_scan.py`, `ADV-696_scan_output.txt`. No commit candidate; no edit to any radar file.
