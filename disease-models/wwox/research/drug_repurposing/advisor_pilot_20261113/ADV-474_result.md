# ADV-474 result · blind check of the rendered perampanel card (Pages build, section hash d9e5913c…)

Date 2026-12-04. Window: SCI, own worktree `worktree-sci-adv474`, merged to `main` b88ded5f2. No mandate bound. No delegate. No outside contact beyond the PubMed tool.
Files: this note; `ADV-474/blind_reading_before_sources.md` (written before any source was opened); `ADV-474/perampanel_card_text.txt` (the card text as extracted); `ADV-474/card_text_extract.py`.

| Header | |
|---|---|
| Outcome | checked: the rendered card against ADV-467 out/ tables, the delta and five PubMed records; confirmed: every number the card prints; changed: five wording repairs, none numerical |
| Build | `repurposing_view.py package --pages-out <empty dir>` exit 0, 42 files; section `<section id="compound-analyses">` 241 cards, 443,977 bytes, SHA-256 `d9e5913cd20549379dc8d901ec20d7736ff69c5622f15bfe93e5f15d3f1eb322` = the hash in ADV-468, full 64 hex. |
| Blindness | Partial, stated: to find the hash and the build command I read the table of `ADV-468_result.md`, which outlines the edit (band and exclusions, contrast signs, three limits, partner rule, Neto). I opened no delta, register row, ADV-467 file or PubMed record before the blind reading was written. |

## Languages and surfaces

The Pages package ships ONE language, English (`<html lang="en">`, no switch). The new passage is present in that section and nowhere else: the embedded exploration data (`<script id="data">`) holds no Grik/GluK/Neto/13.8/40.6/143/3.6 string from it, and the tracked local views (`view/index*.html`, `index_shareable*.html`) hold no compound-analyses section (no `analysis-perampanel` hit in any tracked html). No raw data enum and no untranslated passage in the card. Side observation: the standalone-download templates in the page JS wrap English text in `<html lang="it">`; the package README says both "the page is in Italian" and "the English dashboard".

## Blind answers (from the rendered text only; full text in the blind file)

- **(a)** A visitor learns: Grik5 mRNA is about 14 to 41 times Grik1 mRNA in two mouse preparations (also the control baseline); an organoid (143-fold on few reads) and adult cerebellum (3.6-fold) lie outside; mRNA is not a receptor hierarchy; adult mouse protein has GluK2 and GluK3 major, GluK5 additional, GluK4 very low, GluK1 undetectable; a WWOX–Neto link is a hypothesis. He cannot learn what Neto is, what PPxY is, which datasets the numbers come from, or what "four series" counts.
- **(b)** One sentence reads as a receptor-assembly claim: "GluK4 and GluK5 each need a GluK1 to GluK3 partner" (no species, preparation or source on the card). No sentence reads as a therapeutic-availability claim, an efficacy claim (two sentences deny it) or a treatment recommendation. "What would move it forward" is an experimental design; "Highest priority for testing…" in the details block is older text and an experimental priority.
- **(d)** No clip applies. The compound-analyses section prints the register text whole (the "What is still uncertain" block is 1,429 characters, not cut); the 360-character clip (`PHARM_CLIP_SHAREABLE`) belongs to the exploration cards, which carry none of the new facts. Cost of that: a visitor who stays in the card view meets neither the numbers nor their limits; no number appears without its limit.

## (c) Numbers against primary records (sheet, row, unit, species beside each)

Source for rows: `ADV-467 out/group_means_and_ratios.tsv` (GEO processed files; replicate unit = animal except organoid = organoid), contrasts from `out/stouffer_check.tsv`, `out/ppxy_scan.tsv`, `out/long_values.tsv`.

| Card prints | Primary value | Verdict |
|---|---|---|
| "about 14 to 41" Grik5 over Grik1 mRNA, mouse P17 | Mutant arms, ratio of group means: cortex Syn-Cre 39.94 (TPM, n 3 v 4), hippocampus Syn-Cre 32.85 (3 v 2), Nestin-Cre 40.55 (2 v 2), germline KO 13.84 (2 v 3) = 13.8 to 40.6 | REPRODUCED; rounding 13.84 to 14 and 40.55 to 41 |
| same band includes adult P47T forebrain | CPM, n 5 v 5, same ten animals in three regions: prefrontal 32.55, parietal 25.86, hippocampus 20.39 = 20.4 to 32.6 | REPRODUCED, inside the band |
| "also the baseline of the control arms" | Control arms: P17 16.93, 24.33, 25.49, 40.38; P47T WT 24.04, 26.83, 27.22; all inside 13.8 to 40.6 (organoid WT 760 is outside, and the organoid is excluded in the sentence) | REPRODUCED |
| "143-fold on a few dozen reads" | Organoid KO 143.3 (CPM, 4 organoids, one parental line); GRIK1 raw reads 68, 25, 82, 50 per library | REPRODUCED; "a few dozen" covers 25 to 82 loosely |
| "P47T cerebellum (3.6-fold)" | 3.553 (CPM, n 3 v 4; fourth region of the series) | REPRODUCED (3.55 to 3.6) |
| "four series, 2 to 4 animals per arm" | Four contrasts, but from TWO GEO series (GSE158682 cortex; GSE158681 hippocampus, three models); n per arm 2 to 4 | animals REPRODUCED; "series" is the wrong noun (REPAIR 1) |
| "5 against 5 animals", "the three P47T regions are the same animals" | n 5 v 5 each; delta and ADV-467: the same ten animals in three columns | REPRODUCED |
| "one pool per arm" (single nucleus) | ADV-467 snRNA files, one aggregated pool per arm | REPRODUCED by the delta; not recomputed here |
| Contrast signs | The card prints none; the delta's signs match `stouffer_check.tsv` (Grik5 +0.22, 3 of 4 positive; Grik3 −0.55, 4 of 4; Grik2 −0.38, 4 of 4; Grik4 −0.29, 4 of 4; Neto2 −0.39, 4 of 4; P47T Grik2 −0.26, Grik3 −0.22, Neto2 −0.13, 3 of 3; correlated-animals z −3.9 to −2.2) | nothing to check on the card; delta REPRODUCED |
| Protein hierarchy | PMID 26448475 abstract: P2 and PSD fractions, adult mouse hippocampus and cerebellum, GluK2 and GluK3 major, GluK5 additional, GluK4 very low, GluK1 below detection | REPRODUCED |
| Partner rule | 26448475 abstract (background statement: GluK4 and GluK5 "require co-assembly with GluK1-3 for functional expression"); 1373632 (rat clones: KA-2 homomers give no agonist-sensitive channel, currents with GluR5 or GluR6); 22509486 (Xenopus oocytes, GluK2/GluK5 2:2) | REPRODUCED, with qualifiers the card drops (REPAIR 3) |
| "no PPxY in GRIK1 to GRIK5, PPHY in NETO1 and NETO2" | UniProt scan: GRIK1 to GRIK5 none (918 to 980 residues); NETO1 PPHY 390, NETO2 PPHY 395 | REPRODUCED. PPHY is itself a PPxY instance (x = H); the card does not say so (REPAIR 2) |
| "no WWOX–NETO record" | PubMed `WWOX AND (NETO1 OR NETO2)`, no date limit, rerun 2026-12-04: 0 records (the tool maps to all fields, a little wider than the delta's title/abstract wording; same 0). STRING and IntAct 2026-11-19 per ADV-467 (not rerun) | REPRODUCED; the card prints the negative without query, corpus or date (REPAIR 2) |
| Breton intercepts +6, −31, −36 mV; "17.0 percentage points" (older text) | delta section 1 (Fig. 3, Fig. S3, mouse cortical slices); `perampanel_kainate_20261123/README.md` row neuronal deletion hippocampus 38.0 to 55.1 (+17.0, n 2 v 3) | match |
| Primary 35654603 | abstract: action needs GluK5 as channel constituent; Neto1/Neto2 sensitise GluK2-containing receptors; neuronal mossy fibre to CA3 inhibition | card's "depends on subunit and preparation" REPRODUCED |
| 28235805 | GluK2 and Neto2 KCC2 record, no WWOX; the card does not use it | consistent (not used) |

First-check habits: PMID, DOI and PMC id re-resolved by the PubMed metadata call (26448475 = 10.1111/jnc.13384; 22509486 = PMC3324185; 1373632 = 10.1016/0896-6273(92)90098-x; 28235805 = PMC5391750; 35654603 = PMC9295835). Comparator defined: ratio of group means, mutant arm, within series. Two explanations before the build, predicted observable and a counterexample: the build hash equals d9e5913c… (observed) versus a section changed by other landed lines (counterexample would have been a different hash; not seen).

## REPAIR items (no edit made; the card owner is the ADV-468 line, ADV decides)

None is a wrong number. All are missing qualifiers the delta carries and the card drops.

1. **"four series" and the unlabelled ratio.** Exact sentence: "in bulk mouse cortex and hippocampus at P17 (four series, 2 to 4 animals per arm) and adult P47T forebrain (5 against 5 animals), Grik5 mRNA is about 14 to 41 times Grik1 mRNA". Fix: "(four knockout or deletion contrasts from two GEO series, 2 to 4 animals per arm; whether they share animals is not stated) … the ratio of group means of Grik5 to Grik1 mRNA is about 14 to 41". Why: "series" means GEO series (two), the P17 animal overlap is a limit the delta states (limit 3) and the card omits, and per-animal ratios range wider (12.5 to 46.7) than the printed band.
2. **Neto, PPHY and the negative.** Exact sentence: "A link between WWOX and Neto is a hypothesis only: no PPxY motif in GRIK1 to GRIK5, a PPHY motif in NETO1 and NETO2, no WWOX–NETO record, and the motif argument excludes only the canonical route." Fix: "A link between WWOX and Neto (auxiliary subunits of kainate receptors) is a hypothesis only: no PPxY motif in GRIK1 to GRIK5; NETO1 and NETO2 each carry one PPHY, a PPxY-type candidate motif, not a demonstrated binding; no WWOX–NETO record in PubMed (query WWOX AND (NETO1 OR NETO2), 0 records, 2026-12-04) or in STRING and IntAct (2026-11-19); the absence of the canonical motif removes one direct route to the pore-forming subunits and no other." Why: the card as written does not say what Neto is, that PPHY is a PPxY instance, or what "canonical route" is, and a negative must carry date, query and corpus.
3. **Partner rule, the one assembly sentence.** Exact sentence: "GluK4 and GluK5 each need a GluK1 to GluK3 partner." Fix: "In recombinant and adult-mouse protein work (abstract-level records), GluK4 and GluK5 need a GluK1 to GluK3 partner for functional expression." Why: bare and unsourced it reads as a general assembly law; the delta marks it recombinant or adult wild-type mouse at abstract level.
4. **Organoid reads.** "143-fold on a few dozen reads" → "143-fold on 25 to 82 Grik1 reads per library" (precise, same length).
5. **Optional, control phrase.** "which is also the baseline of the control arms" → "control arms show the same range (about 17 to 40 at P17, 24 to 27 in P47T forebrain)".

Adding 1 to 5 grows the 1,429-character block by about 450 characters; the section is not clipped, so no limit sentence is cut. One shipped limit remains absent from the card: no protein, surface or current was measured in these series is covered by "mRNA only"; acceptable.

## Side findings outside this card (reported, not repaired; ADV decides)

- **Dose figure on the public package.** The compound-analyses card `ov329` (OV329, "Targeted comparison") carries a milligram-per-kilogram dose figure for a mouse poster in two places (summary and details), and the embedded exploration data carry a second milligram-per-kilogram figure for another compound. The numerals are deliberately not copied here. If the dose-line rule covers the public page, this should be decided before the deploy; whether the page already carried it before ADV-468 is not checked here (no live fetch).
- **Concentration-type potency figures** appear widely on the page (count of strings micromolar 72, µM 55, nanomolar 43), including one in the perampanel exploration candidate F01 (a potency range quoted from a source paper). ADV decides whether the dose-line rule includes quoted potencies.
- Standalone-download `lang="it"` wrapper on English text; README Italian/English contradiction.

## Cost

Measured with `session_model_census.py --json --dir /home/desktop/.claude/projects/-home-desktop-legend-development--claude-worktrees-sci-adv474` at the end of the window: 46 turns, model claude-sonnet-5-5 only (no delegate, no change mid-run), effort high; birth context 32,413, peak context 109,484; cache creation 98,778, cache read 2,985,772, output 35,780 tokens (census taken before this line was written, so the last few turns are not in it).

## Validation rule (research decision)

- **Decision named:** whether the perampanel card can go to deploy as built, and whether the rendered blind check applies to the other changed cards.
- **Minimum useful result:** a rendered-text reading, a number-by-number reproduction and exact repairs. Met: every printed number reproduces; five qualifier repairs with exact sentences.
- **GO action:** the card may deploy as built (no wrong number, no efficacy, availability or recommendation sentence); items 1 to 3 are best folded into one small edit of the register cell by the ADV-468 line, before or after the deploy, since they are qualifiers. The `ov329` dose figure needs an ADV decision first because it is on the same package.
- **NO-GO consequence:** if ADV treats the partner sentence (3) or the "four series" noun (1) as a public wording defect, repair first, rebuild with `package --pages-out`, and expect a new section hash (record it).
- **Inconclusive use:** a different section hash after other landed lines does not invalidate this reading of the card text; recompare the perampanel article only (`ADV-474/card_text_extract.py`).
- **Other six changed cards:** the same extraction (card HTML to text, then the numbers against the register row's source) costs about this window's blind half per card; apply it first to any card carrying a numeral next to a drug name (the `ov329` finding came from one scan for mg/kg over the rendered page, which is cheap and worth repeating on every deploy candidate).
