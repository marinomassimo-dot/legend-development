# ADV-544 predictions, written before any of the six cards, dossiers, register cells, deltas or ADV result texts were read

Written 2026-12-05 after the selection step (only counts and slugs were printed: distinct link targets in the register cell, rendered links, card words, tier of the slug scan). No card text had been opened. Research use only. Not medical advice.

## Selection as applied (details and logs in this folder)

- Build: `repurposing_view.py package --pages-out` on this worktree (main 9f808f3eb); `extract_cards.py` gave 242 cards; section sha256 `b35970c7...` (differs from the ccadac40 of deploy #381 because ADV-542 repaired four cards after it).
- Rule (a), applied by content, not by name only: a slug is excluded when an ADV-4xx/5xx result or folder shows its rendered card was COLD-READ (blind) or its card text was REPAIRED/CHANGED by an assignment (ADV-466 seven reviewed-delta cards, ADV-526 four, ADV-495/499/510 pridopidine and fenfluramine, ADV-500 fingolimod/stiripentol/relutrigine, ADV-529 tiagabine/lacosamide/rufinamide, ADV-537 ten, ADV-541/542 four). Kept (not a read of the card as rendered): a mention in a list, scan row, census, runner-up line, or a passing citation; a round-claim content read that edited nothing (ADV-473, ADV-486, ADV-494: "nothing promoted or integrated"); mass generator/wording changes (ADV-515, ADV-520, ADV-539), which are not a reading of one card. This is a judgement; the literal slug grep leaves only 18 never-mentioned cards (LOG_exclusion_scan_nolog.txt, tier A 22 with LOG/script files ignored; 18 with them) and the ranking among those has at most one distinct source per cell.
- Rank by distinct link targets in the register cell (rank_all.py, LOG_rank_all_nolog.txt); tie-break declared now: more rendered links, then more card words.
- Selected six: **brivaracetam (4 targets), l_leucine (3), l_ergothioneine (3), sodium_dichloroacetate (3), topiramate (3), dimethyl_fumarate (2, tie-break words 133).**
- Excluded at the top of the ranking and why: riboflavin, citicoline, levocarnitine, tocopheryl_acetate (ADV-541/542); creatine and ganaxolone (changed by ADV-466); pridopidine, fenfluramine (integrated, ADV-495/499/510); soticlestat (changed by ADV-526); tiagabine, lacosamide, rufinamide (ADV-529); stiripentol (ADV-505).
- Runner-ups in order: sapropterin (128 words), metformin (123), anakinra (120), rt001 (119), sultiame (118), then d_bhb, docosahexaenoic_acid, d_galactose (named only as ADV-541 runner-ups).

## Predictions per card (what I expect to be wrong)

All six are "Follow-up deferred" or "Targeted comparison" cards fed by one register line; cards of this kind had faults in about one of four earlier readings.

1. **brivaracetam**: the card will state the levetiracetam-binding-site selectivity as a reason for a pediatric-WWOX priority; I expect one overstatement of how a SV2A ligand relates to the WWOX phenotype, and a "deferred" phrase that leaves the reopen condition implicit. Likeliest fault: an unreferenced comparative statement (versus levetiracetam).
2. **l_leucine**: I expect the card to misdescribe its subject as a metabolic substrate whose "delivery" is measured (the ADV-538 quote about acetate or L-leucine suggests a shared research-question template); likeliest fault: question text copied from a sibling card (acetate/lactate transport) so the research question fits the pair but not the single compound; a possible no-referent sentence.
3. **l_ergothioneine**: likeliest fault is the raw file-style name or an internal label in the visible text (ADV-499 found "l_ergothioneine note" as a raw slug in another card), and an exposure claim (plasma/tissue) stated without species or compartment.
4. **sodium_dichloroacetate**: a "Targeted comparison" card; I expect a unit or species slip in a mechanism sentence (PDK inhibition, lactate) and one claim of absent clinical evidence in WWOX stated as "no" without a search record.
5. **topiramate**: "deferred card with the strongest clinical negatives" (ADV-473); I expect the strongest negative to be stated without population or comparator, and one sentence that reads as a treatment statement.
6. **dimethyl_fumarate**: the fewest sources (2); I expect the weakest card: an Nrf2 mechanism sentence resting on a review or on no PMID, and a verdict phrase ("parked") whose basis is unclear to a reader outside the programme.

Structural expectation (carried from ADV-536/538): zero fused link labels now (repaired); every card carries a Decision box (64 deferred cards got one); I expect at most one card to misdescribe its subject (l_leucine is my candidate) and at most two to carry a factually unsupported phrase. Expected generator-level cause, if any: the template question or "move-forward" text common to a family of cards.

## Two explanations for any fault found, a predicted observable and a counterexample (fixed before the reading)

- **E1 generator-level:** faults come from how the card is assembled from the register line (template text, label construction, link choice). Observable: the same wording or structure appears in at least two of the six cards. Counterexample: faults are all card-specific and no phrase repeats across cards.
- **E2 register-level:** faults come from the hand-written register line (or a dossier) that the card prints. Observable: the faulty sentence is present in the register cell verbatim. Counterexample: the faulty sentence is not in the cell or the dossier, i.e. the generator or the card itself produced it.
- Pattern verdict will name which of E1/E2 each fault supports, or "neither" with the reason.

## Unit and comparators fixed now

- Length unit: WORDS (card, first block, "What the analysis found" paragraph, detail block) with the ADV-531 characters median 262.5 also reported for the found paragraph; the single least-loss claim to move is named per card only where the first block exceeds 65 words.
- Per number: replicate unit, species and comparator are written beside it; a negative carries date, query and corpus; PMID, DOI and PMC id are resolved before "not held" is written.
