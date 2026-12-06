# ADV-574 result (SCI, 2026-12-06; figure-free by design)

Base main da95da170. One window, no delegate, no mandate bound. Rule applied as ADV-567/568 set it: no absolute drug
concentration, dose or exposure figure in public text; endogenous levels stay; KIND A restate qualitatively. No removed figure is
quoted here or in the logs (digits and number words are masked by the scripts).

## Headline

1. **Dashboard publication (index.html, report PDFs, other package files):** the two residuals ADV named are repaired, three
   more were found and repaired. After the rebuild the widened scan leaves only the kept items listed below.
2. **The rule does NOT hold on the whole Pages publication.** The same workflow publishes `atlante/`
   (`.github/workflows/publish-shareable-view.yml`, step "Build the audited Pages publication"). I found no atlas scan for this
   rule: `grep -il "atlas\|atlante"` on 2026-12-06 over assignments ADV-54x, 55x, 566 to 570 and the ADV-568 and ADV-570 folders
   returned only assignments/ADV-567.md, which concerns card repairs. The atlas carries drug doses, regimens, concentrations and
   exposures, clinical ones included. Not repaired here: it needs a ruling and a generator change, not sentence edits.

## Changes (source, then rebuilt)

| Source (all under `drug_repurposing/`) | Field | Found by | New statement |
|---|---|---|---|
| `cards/E02_ldh_inhibition.packet.json` | `p4_card.next_measurement` | ADV (a) | a range of nominal concentrations, direction kept |
| `view/research_reports/agmatine.json` | `evidence[1]` | ADV (b) | measurable amount in total brain after intravenous administration in rats |
| `cards/D02_wnt_tankyrase.packet.json` | `p4_card.pharmacology` (three clauses; the page clips this field, the other two sat past the clip) | number written as a word | order-of-magnitude words |
| `cards/F01_glutamate_receptor_node.packet.json` | `not_known[6]` | number written as a word | submicromolar to low-micromolar |
| `cards/H02_gabaat_inactivator_myelin_exposure.packet.json` | the cohort-versus-subgroup sentence | **bare dose with no unit**, dose-word net | the mismatch is stated, values left in the paper (exposure durations removed with the dose) |

Rebuilt: four cards (bridge), join, coverage, ranking (card digests only), question dossier, i18n inventory (unchanged), full and
shareable views in four languages, agmatine PDF (the other report PDFs rebuild without a difference), shareable package.
The new sentences were checked by me against the replaced ones only; no independent reader. ADV-575 could add them to its sample.

## Remaining matches on the dashboard publication (all KEEP)

`variant_scan.py` after the rebuild: 12 occurrences, 10 distinct (`LOG_package_after.txt`).

| Surface | Passage | Why kept |
|---|---|---|
| index.html (3 copies) | blood lactate range of a published case | endogenous (ADV-570) |
| index.html | plasma methylglyoxal difference, adults | endogenous (ADV-570) |
| index.html | spinal methylglyoxal difference, mouse | endogenous (ADV-570) |
| index.html | homocysteine mean before and after, treated animals | endogenous (ADV-570) |
| index.html | a potency stated as a multiple of the memantine value in the same recombinant assay | ratio, same preparation |
| index.html | body mass range of the mice of a brain-level study | animal weight |
| index.html | a male/female count | false match |
| reports/acetoacetate.pdf (3 matches, 1 sentence) | plasma ketone and PET metabolic rate under dietary ketosis | endogenous (ADV-570) |

ADV-568's own scan on the same build: 13 (was 15); the difference is the two named residuals.
Ratio-sentence net (`--ratios`): 1 candidate, a transcript fold change; kept.

**Kept classes that no ruling covers yet (ADV may overrule; `LOG_bare_nets_after.txt`):** treatment durations, counts of
administrations and arm counts that describe a study design (for example a count of daily administrations in an animal study, a
course length in a clinical report or its title); a fold statement between a working concentration and a potency from another
in-vitro preparation (read here as the "same-type in-vitro" ruling of ADV-568); qualitative orderings of a nominal bath
concentration against a measured plasma value, with no ratio.

## Sources that the publication does not render

`source_hits.tsv`: 438 matches over cards, needs, report JSON, i18n, ranking, join and coverage files; 13 sit in published
passages (all in the kept table) and 425 in text the page does not print (mostly `ranking.json` deepened cases and
`join/cards.json`). **Decision: not changed** (same boundary as ADV-570). They are drug figures in files of the repository; if
the rule is meant for the repository and not only for the publication, that is a separate order. Dossiers, registries and git
history were not searched.

## The atlas (`atlante/`, local build of the same commit; the live site was not fetched)

5,817 matches, 1,680 distinct text windows (`LOG_atlas_sections.txt`; one sentence recurs in several atlas representations, so
windows overcount sentences). Fixed-seed sample of 60 windows, read by hand with digits masked
(`atlas_sample.py <atlas> 60`):

| Class | Windows of 60 |
|---|---|
| drug or test-compound dose, regimen, concentration or exposure | 29 |
| assay-medium composition | 4 |
| reagent, loading or plasmid amount | 4 |
| endogenous level, physiology, body weight | 22 |
| false match | 1 |

About half of the matches are rule items (95 % interval roughly 36 to 61 %). Most of the text read in the sample is source-locator
text taken from `deepdive_manifests/`: verbatim evidence, which should not be edited to satisfy a publication rule.

**Decision ADV (or the operator) has to take:** (1) the rule applies to the atlas, then change the generator
(`framework/graph_curator/`) so that published pages omit or redact amounts, sources untouched; or (2) the atlas is exempt as a
record of what the sources report, stated in writing. My recommendation is (1): the atlas prints clinical dosing statements on a
public page, which is what the rule exists to prevent. Cost of (1): a redaction by unit cannot tell a drug from an endogenous
level, so it either hides both or needs a per-record rule. Fallback while undecided: the dashboard result above stands and the
atlas is reported as open; nothing else waits.

## Checks and what was not run

Merged with main af91fe598 (ADV-573 card lines) and regenerated: the widened scan gives the same 12 matches; view, package and
join checks current; `check_cards.py` 0 problems. `test_repurposing_compound_analyses` (14) and `test_repurposing_view_i18n` (31)
passed on the pre-merge tree. **Not completed:** the full `test_repurposing_view` run and the join, coverage, self-eval, ranking,
investigations and IT39 question suites were stopped by the harness for low system memory and were not started again by hand;
the partial view run had shown two failures, not identified (ADV-568 records failures of that suite that reproduce on its base).
Landing relies on the suites `safe_push` selects and on CI.

## Limits of the search

A figure with no unit and no dose or potency word beside it cannot be listed by pattern; the one found here was caught by a wider
net, which is read by hand. Text inside vector drawings is covered only as far as `pdftotext` extracts it.

## Scripts

`variant_scan.py <build> --skip-dir atlante [--show N | --ratios]`, `bare_nets.py <build without atlante>`,
`source_rows.py <build> <source dirs>`, `atlas_sample.py <atlas> [n]`. Build:
`repurposing_view.py package --pages-out <dir>` then `framework/graph_curator/pages.py <dir>/atlante`.

## ADV ruling, 2026-12-07 (host)
1. Public Atlas: the no-absolute-concentration rule applies there too. Redact in the Atlas generator (figure rendered as a withheld marker; locator path and PMID kept; study-design durations and administration counts kept; endogenous levels kept); sources untouched. Owner: Codex (Strategy Lead), asked through the English-transition channel.
2. Red release-gate tests on the base (view test_pages, join view-label, the Italian-edition failures of test_repurposing_view): owner Codex; the IT39 dossier break is expected cleared by this landing.
3. Kept as stated by the window: study-design durations and administration counts; endogenous levels; one same-assay ratio.
