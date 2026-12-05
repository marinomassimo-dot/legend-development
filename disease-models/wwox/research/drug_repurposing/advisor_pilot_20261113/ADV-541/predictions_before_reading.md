# ADV-541 predictions, fixed before any card text was read

Date 2026-12-05. Seen so far: the 242 cards' tags, word counts, number of link targets and PMIDs (`LOG_rank_pool.txt`), the target file NAMES of the detail links of the first six ranked cards
(file names only), the ADV-541 assignment, the standing-method bullets, and the headline of the ADV-536/538 patterns (fused label, pending cards with working-log text, invisible
deferred-card decision). No card text, dossier, register cell content, delta or ADV result about these cards was opened. None of the four cards is in any ADV-4xx/5xx result or folder.

## Selection (rule applied)

1. Build: `repurposing_view.py package --pages-out` on this worktree = main 6b0829225 merged; Compound Analyses section sha256 `ccadac4061db...` (482,868 bytes, 242 cards): the live hash named by ADV.
2. Exclusion (a), `exclusion_scan.py`: slug or displayed title in any ADV-4xx/5xx result file or folder; ignored as self-referential pool lists: ADV-536 and ADV-538 LOG/predictions/notes/scripts, and the ADV-539 `LOG_*`
   (a mechanical old/new comparison over the 64 cards given a Decision box: no card was read from it). Strict literal run, counting ADV-539 logs as hits: only 5 cards left in pool A (`LOG_exclusion_scan_strict.txt`),
   which cannot yield four after (b) and contradicts the assignment's "about 30 never-mentioned cards remain unread"; the 29 of the adapted run fit that number. ADV-520/changes.tsv (146 cards), ADV-520_result.md and ADV-486_result.md are mass lists (>= 25 cards): tier B, excluded as in ADV-538.
   Pool A = 29 cards.
3. Exclusion (b): ADV-536's four, ADV-537's twelve changed cards, ADV-538's four, taurine: none is in pool A (all named in ADV-536/537/538 files). Pool stays 29 (`LOG_rank_pool.txt`).
4. Rank by distinct link targets in the register cell (checkpoint line of `continuous_compounds/README.md`; counts only were printed): riboflavin 4, citicoline 3, then FIVE tied at 2
   (d_bhb, docosahexaenoic_acid, levocarnitine, tocopheryl_acetate, d_galactose). Tie-break declared now, before reading: (i) rendered links in the detail block (d_galactose drops out at 2; four stay tied at 3),
   (ii) more words in the card (more claims to audit): tocopheryl_acetate 102, levocarnitine 93, d_bhb 83, docosahexaenoic_acid 47.
   **Selected: riboflavin, citicoline, tocopheryl_acetate, levocarnitine. Runner-ups in order: d_bhb, docosahexaenoic_acid, d_galactose, then the 1-target cards (calcium_alpha_ketoglutarate, d_pantothenate ...).**
   No card of the 29 has a registered source row (comparison or cycle table row): every cell is a checkpoint line, so "prefer registered source row" does not discriminate. The link targets are the card's own
   dossier files, not papers: "distinct sources" in the cell are dossier pages; the primary papers sit one level down.

## Two explanations and a predicted observable, per card (before reading)

General: all four are "Follow-up deferred" cards of the same generator path as the ADV-536 cards, built from a checkpoint line (a one-sentence "lead" + links). E1 = the lead sentence was written from the dossier
and is a faithful compression; E2 = the lead sentence compresses a dossier finding past what its primary source supports (species or system dropped, direction softened, an in-vitro result told as a rescue).
Observable that separates them: the species / system / comparator named beside each claim in the card versus in the primary paper. Counterexample that would break the generator-pattern guess: a card with a clean claim, species given, comparator given.

| card | what I expect to be wrong | observable |
|---|---|---|
| riboflavin | **Subject drift** between riboflavin, FAD/FMN and flavin-related transporters (the detail links are named "flavins", "medium", "exposure", "neurons": a culture-medium confound is likely the point). I expect the card to say "riboflavin" where the source measures a flavin cofactor or a medium component, and the Decision box to read as a generic "parked" line without the reason. | species/system beside each claim; whether "medium" refers to culture medium |
| citicoline | **Counted-as-evidence slip**: a tracer result (links: tracer, myelin, human) told as if it showed uptake into brain/myelin lipids of the WWOX-relevant cell; human exposure sentence likely a plasma-versus-brain gap told in one clause. | tracer system (cell vs animal) and what was labelled |
| tocopheryl_acetate | **Prodrug/form confusion**: the card is titled with the ester but the evidence (epilepsy, exposure links) is about vitamin E / alpha-tocopherol or tocotrienol; an "epilepsy" clinical result likely stated without the comparator or with an add-on design unmentioned. | form of vitamin E in the cited trial; add-on versus monotherapy; endpoint |
| levocarnitine | **Compartment word** ("compartments" link): a plasma/brain/mitochondrial level told as if a brain level; acylcarnitine versus free carnitine mix; the "decision" dossier likely reduces a parked decision to a clause. | which compartment, which species, which carnitine form |

Pattern guesses (to be tested against the four, not assumed): P1 the lead sentence carries no PMID and no species, so a reader cannot find its source (fits ADV-536's "card cites no PMID"); P2 the Decision box repeats the
tag ("Parked ...") and adds no reason; P3 the "What would move it forward" box is the dossier's generic reopen line, not specific to the card's own limit. I expect the cards to cite NO PMID (the pool had 0 PMIDs in every row).
Length: I expect the "What the analysis found" paragraph to sit below the 262.5-character median (found paragraphs in this tag are 21-46 words in ADV-538's pool).
