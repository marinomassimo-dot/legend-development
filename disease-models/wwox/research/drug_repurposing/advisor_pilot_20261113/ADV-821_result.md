# ADV-821 result — absence-claim audit of the four current files, dash-folded

Seat: science, 2026-12-22. Read only: no current file, registry, card, manifest or portfolio edited; no retrieval, no receipt.
The Orchestrator applies the NARROWS rows as one BATCH_COMMIT. Line numbers are of `main` at `04c77151`.

**Files searched (all four, whole file):** `disease-models/wwox/registries/working_model_current.md` (WM), `claim_registry_current.md` (CL),
`paper_registry_current.md` (PA), `literature_tracking_log_current.md` (LT). Fold: U+2010/2011/2013/2212 to `-`, lowercase.

## Verdict in one line

Result: **27 phrase hits reproduce exactly (nobody 11, not reported 13, no study 2, no published 1), on 26 lines.**
Of those, **14 lines are not search negatives at all** (a paper's own "not reported"). Of the **12 that are**, **9 HOLD
(3 of them already carry their own dated correction), 3 lines NARROW = 2 claims (CL:671; CL:761+773), none is WITHDRAWN.**
**No row turned on a hyphenated term, and none was overturned by a dash-hidden record.** Both narrowings come from other causes: a
later registration that the Summary line did not absorb (CL:671), and an unscoped "nobody" (CL:761/773).

## The unit

27 is a count of phrases, not of claims. 27 phrases = 26 lines = **14 within-paper statements + 12 corpus/artefact negatives**;
the 12 are **8 distinct claims**: CLAIM 032 family (WM:210, CL:671, CL:681), the Wwox^flox "nobody" (CL:761, CL:773), CLAIM 005 epileptogenesis (CL:126),
CLAIM 011 no tumour surveillance (CL:274), PAPER 005 drivers (PA:146), PAPER 114 preprint status (PA:7899), the 42397075 bytes (CL:63, PA:55), and the audiogenic retirement (CL:787).

## Table A — the 12 search-based negatives

| Line | Claim | Folded re-search (path) | Verdict |
|---|---|---|---|
| CL:761 | "the conditional allele Wwox^flox … that **nobody has used in this direction**" (CLAIM 036: separating cell-autonomous neuronal loss from the P18 metabolic confounder) | Held Repudi 2021 *Brain*, PMID 33914858 (`evidence_presence.py --pmid 33914858`: 12/12 present; `files/fulltext/PMID33914858_Repudi2021_Brain_operator_supplied.txt`): **Wwox^flox/flox crossed to Nes-Cre, Syn1-Cre, Olig2-Cre and GFAP-Cre**; flox allele cited to Abdeen et al. (its ref 22). PA:146 (PMID 34747138, receipt `FTR-20261019-34747138-01`): neuron-restricted re-expression normalised glucose, growth, survival. Same text, `glucose|glycaem|hypoglyc`: 4 hits, **all slice or sucrose buffer recipes** — the conditional-deletion mice have no blood glucose in the paper. | **NARROWS.** The absolute is false for conditional neuron-restricted deletion. Surviving, narrower gap: no conditional-deletion study held reports blood glucose or chemistry. Not determined: whether Abdeen's flox is the same allele as the Ludes-Meyers 2009 one (CL:762 says "shared floxed allele" only between EIIA-Cre and BK5-Cre). |
| CL:773 | quotes CL:761 ("nobody has used it in this direction") | same as CL:761 | **NARROWS** with CL:761 (one wording change, two lines) |
| CL:671 | CLAIM 032 Summary: "Cognition, EEG and network excitability are not systematically assessed (`PREMISE: NOBODY_LOOKED`)" | `claim_registry_current.md` L680, same claim (CC-20261003-B-HET-ENDPOINT-01): PAPER 138, PMID 36498839, Wwox+/- at 10–11 months worse than WT on novel-object recognition and Morris water maze, n = 5, unblinded; L680 says the trigger "has fired". Search of PA for heterozygote/carrier + EEG/cognition/behaviour: PAPER 138 and 139 only (139 = PMID 29067327, rejected in DIS-030). | **NARROWS.** Cognition has one unblinded n = 5 endpoint; **EEG and network excitability remain unassessed**. The Summary tag was not updated when L680 fired. |
| CL:681 | "no new carrier has a cognitive, EEG or excitability endpoint" (four human carrier observations) | Scope is the four new carriers; PAPER 138 is a mouse. No folded hit contradicts it. | HOLDS (wording note: say "human carriers" so L680's mouse result is not read as breaking it) |
| WM:210 | CLAIM 032 row: one copy "does not define a CNS therapeutic threshold" (`NOBODY_LOOKED`) | Threshold, not cognition: PAPER 138 defines no threshold. Same search as CL:671. | HOLDS (an unblinded n = 5 result is not a threshold) |
| CL:126 | "No canonical statement may assert EPILEPTOGENESIS … because **no study has measured that process**" | CL, PA, WM, LT, folded: `latent period` 1 (this line), `epileptogenesis` CL:126/790, PA 10 lines — PAPER 057 (PA:6893) "not measured here in any form", the rest are non-WWOX ("WWOX is absent"). `kindl`: CL:778/783/790 = rat lde "kindling-like" latency shortening, which is not conversion to spontaneous seizures. | HOLDS. Flag only: CL:783 says the rat kindling-like boundary rests on a changelog row, not on a source, so CL:790's "no source measures in any model" and CL:778's "documented in the rat" are not independently anchored. |
| CL:274 | "this article contains no tumour surveillance — `neoplas` 0, `carcinog` 0, `histopatholog` 0, `necropsy` 0, 16 tumor/tumour" (CLAIM 011, Obeid 2026, PMID 42422765) | `files/fulltext/PMID42422765_Obeid2026_PMC_2026-09-27.xml` (`evidence_presence.py --pmid 42422765`: 24/24 present), dash-folded: neoplas 0, carcinog 0, histopatholog 0, necropsy 0, tumor 15 + tumour 1 = **16**. Supplement `files/fulltext/PMID42422765_Obeid2026_assets/mmc1.pdf` (pdftotext, folded): all six terms **0**. | HOLDS, and it now extends to the supplement. The 16 are a count; I did not re-check that all sit in the introduction and bibliography. |
| PA:146 | PAPER 005: "**no study dissects seizure, feeding or growth as drivers**" of the null hypoglycaemia | PA, folded, `hypoglyc` with feeding, insulin, ketogenic, caloric, glucose supplement or seizure-driven: three papers (PAPER 268, 342, 410), all non-WWOX (Salvati 2022 fasting/insulin and spike-wave seizures; ketogenic reviews that say "WWOX absent"). | HOLDS. Scope: the basis is a `partial_fulltext_read` of one paper plus this registry search; "in the held corpus" would be accurate. |
| PA:7899 | PAPER 114 (PMID 39868255): "preprint … **no published version**" | `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv446_lab_map_public_record_sci_20261204/receipts/pubmed_records_batch1_20261204.tsv` L4: still `bioRxiv`, PMC11761808, dated 2026-12-04; `evidence_presence.py --pmid 39868255`: 17/17 present. Repo search for the title: dossier, queue, candidate, analysis files, none names a journal. | HOLDS **as of 2026-12-04**. A live PubMed or journal check is outside this perimeter (no retrieval) and was not done. |
| CL:63 | "no artefact of PMID 42397075 or PMID 42128308 exists in this checkout … bytes that nobody can open" | `evidence_presence.py --pmid 42397075` (root): PARTIAL 14/27 present; **`files/fulltext/PMID42397075_Steinberg2026_OUP-AM.pdf` and `_fitz.txt` are held** (acquired 2026-10-04); 13 supplement artefacts absent. `--pmid 42128308`: PARTIAL 1/7, review text absent (also ADV-815). | HOLDS — the line already carries its own 2026-10-04 correction ("half of that condition has been met"). |
| PA:55 | same sentence for PAPER 001/094 | same | HOLDS — carries "true on 2026-09-27, half-corrected on 2026-10-04". |
| CL:787 | "no Wwox mouse … ever audiogenically provoked" | already printed as "RETIRED 2026-09-27, falsified". | HOLDS as a retirement (nothing to apply). |

## Table B — 14 lines that are not search negatives (a paper's own "not reported"; not scoped to a search)

CL:352 (significance not reported, a table), CL:748 (strain/age/n of one IP), CL:875 (co-medication in retrieved passages), CL:942 (n = 1 measurements),
PA:117 (gliosis/EEG in the astrocyte deletion — the paper's own scope), PA:201 (enrichment direction per gene), PA:341 (absence of a movement
description "is not reported, not a reported absence"), PA:742 (donor glucose), PA:3102 (a blot lane "nobody can see"), PA:6869 (a candidate
absence already marked false in the line), PA:8327, PA:9662, PA:9999, LT:14294 (survivor DRG histology, stated against the source).
Checked: none is worded as a corpus-wide negative. **Not re-searched** — there is no claim to re-search.

## The broader set (capped)

I took the three phrases most likely to carry a literature negative — `never reported` (2), `no paper` (4), `no report` (5) — **11 lines: zero search-based
negatives** (preprints "no PAPER landing by design", a paper's own missing result, "no reported adverse effect"). I did **not** open `no record` (35), `no data` (13),
`no evidence` (14), `no source` (9): capped on context, not on judgement, and the Orchestrator's warning holds — they are probably not search negatives.

## For the Orchestrator's BATCH_COMMIT (NARROWS rows only)

1. **CL:761 and CL:773:** replace "nobody has used it in this direction" with: neuron-restricted Wwox deletions exist (Nes-Cre, Syn1-Cre; PMID 33914858) and neuron-restricted re-expression
   normalised glucose, growth and survival (PMID 34747138); **no conditional-deletion study held reports blood glucose or chemistry**, so the P18 confounder was not measured there.
   Verify the allele identity (Abdeen vs Ludes-Meyers) before keeping "the same allele".
2. **CL:671:** replace "Cognition, EEG and network excitability are not systematically assessed (`NOBODY_LOOKED`)" with: cognition has one unblinded n = 5 endpoint in Wwox+/- (PMID 36498839,
   L680); EEG and network excitability are not assessed (`NOBODY_LOOKED`).

## Paste line for RP-015

`ADV-821 (2026-12-22): the 27 phrases are 26 lines, 14 of them a paper's own "not reported"; the 12 corpus negatives are 8 claims. 9 HOLD lines (3 already self-corrected), 3 lines NARROW = 2 claims (CL:761/773 Wwox^flox "nobody has used" — Repudi 2021 Nes/Syn1-Cre exist, no blood glucose in them; CL:671 cognition — PMID 36498839, n=5), 0 WITHDRAWN. No row turned on a hyphen. Broader set capped: 11 of 82 lines opened, none a search negative.`

## Limits

PA:7899 not re-checked live. Whether Abdeen's and Ludes-Meyers' flox are the same allele is not determined. Not read: the 71 broader-set lines beyond the three phrases.
