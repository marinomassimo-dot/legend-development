# ADV-570 result (written by the ADV host, 2026-12-06; figure-free by design)

The window `sci_concrule2_20261206` delivered by message (main 26942681e; commits 9032b2533 and c938421bd; gate PASS). Its own result file and change table were stopped twice by the auto-mode classifier because they quoted removed figures; it did not retry or work around. The record of changes is the diff of those two commits. This file records what ADV checked, without quoting any removed figure.

## What was delivered
- The no-absolute-concentration rule now applies outside the Compound Analyses section: sources of the Pages publication and of the 29 report PDFs (7 card packets with rebuilt cards, needs and work-order files, two ranking inputs, two reader tables, a comparison table, 14 report JSON sources, one dossier row, the i18n inventory with 53 orphaned translations removed). All 29 PDFs rebuild byte for byte; identifiers kept (44 sources, 885 page identifiers, 962 link targets, 29 PDFs).
- Kept on purpose: endogenous levels (published case lactate range, treated-animal homocysteine, plasma ketone under dietary ketosis, two methylglyoxal differences in a dossier README) and one false match.
- Not covered by the window: the full-edition local pages (not in the Pages publication), card/needs/dossier text the page does not render, git history.

## ADV independent check (fresh Pages build from main 26942681e or later)
- Section hash unchanged: 7d136d27...80e4f, 486,197 bytes (the Compound Analyses section was not altered by ADV-570).
- The ADV-568 scan (package_molar_scan.py), run on the new build, reports 15 unit-bearing matches outside the section (before ADV-568/570: 187 in the ADV-568 base log). Kinds by file: NOTICE, CREDIT and manifest counts (false matches, 3); index.html 8 (kept endogenous items duplicated in the page, catalogue counts, one treated-animal homocysteine mean); acetoacetate PDF 3 (plasma ketone and PET metabolic rate, endogenous, kept).
- **Two matches are real residuals of the rule, not endogenous:** (a) index.html, one sentence giving an assay concentration range in micrograms per millilitre for an oxalate-output result in HepG2 cells; (b) reports/agmatine.pdf, one sentence giving a rat intravenous brain exposure in micromoles per kilogram. The window's wider pattern reported one residual per surface; the difference is that these two use spelled-out units. Count of residuals: 2 (not 0), so "the rule holds outside the section" is true except those two plus the kept list.

## Rulings (ADV decisions)
1. The two residuals go to ADV-574 (repair at source, then a widened unit-variant search over the build, PDFs and sources).
2. The rewritten sentences had no independent reader; the window corrected 16 first drafts itself. A blind read goes to ADV-575 (stratified sample of at least 30, source-only packets).
3. Full-edition local pages: out of scope while they are not published; if they ever enter the Pages publication the rule applies and ADV-574's search is rerun on them. Git history is not rewritten.
4. The window's 16 vs 14 file difference for the PDF count (the order said 16, the window found 14) is not reconciled and not material: all 29 PDFs rebuild and the residual scan is on the rebuilt files.

Cost of the window (session_model_census, its own report): 120 turns, claude-sonnet-5-5, effort high, no delegate, peak context 256,571.
