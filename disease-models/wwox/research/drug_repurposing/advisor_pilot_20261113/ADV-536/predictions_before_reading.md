# ADV-536 predictions, fixed before any card text, dossier, register cell or ADV result was opened

Date 2026-12-05. What I had seen when these were written: the 242 rendered cards' tag, word count and number of distinct PMIDs
(`LOG_extract_cards_pmid_counts.txt`), and the pool table (`LOG_pool_table.txt`: tag, length, count of numeric tokens). Not the card texts.

## Selection (rule applied, and where it degenerates)

1. The rule "most distinct PMIDs cited on the card" selects among cards not read blind or repaired. Only 20 of the 242 cards print any PMID
   (`LOG_extract_cards_pmid_counts.txt`), and all 20 appear in earlier blind readings or repairs (diranersen, creatine, pridopidine, tiagabine,
   baricitinib, lithium, tideglusib, fenfluramine, lacosamide, rufinamide, calcitriol, amlexanox, btx_a51, ganaxolone, radiprodil, carisbamate,
   bexicaserin, felbamate, soticlestat, perampanel: slug found in a blind-reading, rendered-card or prediction file of ADV-4xx/5xx).
   So the PMID count is 0 for every card still eligible and the rule gives a 44-way tie.
2. Duplicate check by content (`LOG_exclusion_scan.txt`): 198 cards have their slug or displayed title in at least one ADV-4xx/5xx file; 44 appear in none
   (pool A). The 30 with only incidental hits (a list, a mass disposition-sentence edit in ADV-515/520, a round-versus-card comparison) are
   kept out of the pool to stay on the literal side of the rule; they are a reserve, not the sample.
3. Tie-break (mine, stated because the assignment's rule does not decide): the word count of the first block (`ca-facts`), because the rule's reason is
   "more claims to be wrong". Chosen: carbenoxolone (778 words), nicotinamide_riboside (135), hydroxocobalamin (108), d_mannose (86).
   Runner-ups in order: magnesium_chloride (72), fosmetpantotenate (71), d_pantothenate (71), ketamine (65).

## Predictions per card (what I expect to be wrong)

- **carbenoxolone** (tag "Analysis pending", first block 778 words, the longest by far; 4 numeric tokens): P1 the card is overloaded and will carry
  several species/assay mixes in one paragraph, with at least one number lacking replicate unit or species; P2 a target statement (gap junction/hemichannel
  block) will be written as if selective, although the compound is non-selective; P3 at least one sentence will have no referent a reader outside the
  field can open (no PMID on the card, as for all four).
- **nicotinamide_riboside** (deferred, one numeric token): P4 an NAD+ rise will be reported for blood or a peripheral tissue and read as relevant to brain
  without the compartment being named, or the species (human/mouse) will be missing.
- **hydroxocobalamin** (deferred): P5 a statement about a biochemical effect (a cyanide, nitric-oxide or homocysteine route) will carry no species or
  system, and the card's reason for interest will rest on a mechanism not shown in the disease context.
- **d_mannose** (deferred): P6 a sugar-metabolism claim that holds for one glycosylation disorder or one cell type will be generalised, or the card will
  conflate a disease context with the WWOX context.
- Across the four: P7 none of the four will print a PMID, so every sentence will have "no referent on the card"; I expect this to be the dominant fault by
  count, and factual errors against the source to be fewer than in the earlier blind readings (the earlier faults sat on longer, more specific cards).
- Length: P8 carbenoxolone is far above the 262.5-word median of the detail block; the other three are below it, so the length action applies only to carbenoxolone.
- Counterexample that would refute P7: a card whose sentences each match their source exactly and whose only fault is the missing PMID.
