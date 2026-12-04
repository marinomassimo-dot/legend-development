# ADV-476 predictions, written before the first build and before any scan (2026-12-04)

Two explanations for where dosing statements could enter the rendered package, with predicted observables and a counterexample, fixed before looking.

- **E1, the older register.** Dosing text entered through the older compound register (continuous_compounds/README.md and per-slug README, written when the dose-line rule was applied only to the private edition). Predicted observable: hits cluster in cards that existed before the reviewed-delta path (older slugs), in "details" or "summary" fields copied from a poster or abstract; the hit set is small (a handful of cards).
- **E2, the reviewed deltas.** Dosing text enters through reviewed_delta notes that summarise a cited animal study (the delta authors read the source and copied the regimen). Predicted observable: hits concentrate in cards created in the last weeks by reviewed deltas.
- **Counterexample to both:** a hit that sits in neither a compound card nor the embedded exploration data (for example in a static page section or a translation file), or a card whose source sentence carries no figure at all but whose rendering does (a rendering-time injection).

Predictions on counts (point guesses, to be scored afterwards):
1. Dosing hits of kind "dose given in a cited animal study": 3 to 8 sentences in total, in 2 to 5 cards (the two known places in the ov329 card, one in the embedded exploration data for another compound, and a few I expect to find with a wider pattern set than the single one ADV-474 used).
2. Hits of kind "dose in a clinical sentence": 0 to 3.
3. More of the hits sit in cards produced by a reviewed delta than in the older register (E2 more likely than E1, about 60/40), because the delta notes quote cited-study methods more closely.
4. After removal and rebuild: 241 cards, changed cards equal exactly the cards with a removed sentence (the perampanel card unedited by me), re-scan finds zero hits with the same pattern set.
5. Concentration-type potency strings: several hundred in total (ADV-474 counted 72 + 55 + 43 string occurrences for the three spellings); most are in-vitro potency of a source paper; a minority are exposure or target-level figures (plasma, brain, free fraction), perhaps under 10 per cent.

Hit definition (fixed now): a figure plus a unit that states how much of a drug was given: mg/kg and variants (mg per kg, mg/kg/day, microgram per kg, ug/kg), mg per day, mg/day, mg per dose, a unit-per-kg figure, "dose of N mg", "N mg" next to a drug name plus an administration verb (given, administered, injected, dosed, intraperitoneal, oral, daily, twice daily, once daily, per day, bid, qd), a named schedule with an amount. Concentration-type figures (uM, nM, mM, IC50, EC50, Ki, Kd) are inventoried, not removed.
