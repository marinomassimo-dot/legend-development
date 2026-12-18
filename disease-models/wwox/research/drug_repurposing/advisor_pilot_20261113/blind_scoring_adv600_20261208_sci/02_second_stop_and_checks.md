# ADV-600: second safeguard stop; blind table and comparison NOT delivered (2026-12-08)

Not medical advice. No dose, regimen or concentration of any drug appears here.

## Outcome

ADV-600 is **not answered**. There is no blind table, no hash, no ranking, no comparison with ADV-599
and no statement on which compound is closest to the bar. The ADV-599 material was not opened.
Nothing here supports a laboratory contact.

## Stop record (framework/protocols/safeguard_stops.md)

- Counts only. `python3 framework/scripts/safeguard_census.py` on 2026-12-08: 144 stops in 60 sessions,
  all category `bio`; 4 on 2026-12-08.
- This was the fresh window named by `01_status_and_safeguard_stop.md`, working from the brief as
  written. The same assignment has now been stopped in two windows.
- Step stopped: the response that followed a search of held files for one cited paper (PMID 40875931),
  after source gathering and before any scoring was written. The withheld text is not stored and is not
  reconstructed.
- Work class: reading and tabulating public literature and public drug labels for an in-silico ranking of
  already known compounds. Judged a probable false positive; the laboratory cannot confirm that.
- Not retried, not reworded, not split, not delegated.
- Owner: ADV. Ending condition: ADV's next direction round records whether the blind repeat is dropped or
  replaced by a method justified on scientific merit. No actor is asked to produce what was stopped.

## Checks completed and shown before the stop (reading of public sources; not part of any table)

Corpus and date for every negative below: PubMed query (WWOX or WW domain containing oxidoreductase or
WOREE or SCAR12) AND neuro terms, 173 records; PMC full text of 248 articles (212 with a body); 710 held
files that name WWOX; run 2026-12-08. Per-compound PubMed counts are in
`pubmed_per_compound_20261208.tsv` (query strings in the file).

1. **Ethosuximide, Fig 7b of PMID 32000863 (mouse pups; unit = animal; provoked seizure stage under PTZ).**
   N read on the held publisher PNG: null control 4, null PTZ 6, null PTZ plus ethosuximide 6; wild type
   4, 20, 16; heterozygote 5, 18, 12. Authors' marks: PTZ against PTZ plus ethosuximide n.s. in wild type
   and heterozygote, *** in the null. The only test named is a one-way ANOVA on groups; its input is not
   stated. REPRODUCED: one paper, 6 null mice per arm, provoked (PTZ) score.
2. **"Wild-type arms at floor": PARTLY.** Whole-hour mean stage, wild-type PTZ arm of Fig 7b: 0.51 on a
   0 to 6 scale (37 of 60 minutes usable); 30 to 60 min window 0.25; the authors mark control against PTZ
   *** in wild type. Low, not zero; "floor" fits the late window better than the whole hour.
3. **"180 to 320 animals per cell": REPRODUCED with a qualification.** `interaction_n_check.py` gives 183 to
   318 per cell (ratio 0.7, two-sided 0.05, power 0.80, lognormal approximation). The wild-type variance
   in that figure comes from Fig 7d (the lithium experiment). With Fig 7b's own wild-type arm the same
   method gives 95 to 141.
4. **"One paper": not found otherwise after:** the corpus and date above, ethosuximide synonyms in all
   documents. Documents naming it next to a WWOX-deficient system: 32000863, a review (34831305) and a
   held copy of the same paper. A second experimental origin was not found.
5. **A review sentence is not support.** PMID 41898755 says cannabidiol reduced epileptiform discharges in
   an organoid model of WWOX deficiency. The only reference of that paragraph, [75], is PMID 37566028
   (oxygen-glucose deprivation organoids); its full text contains WWOX 0 times and WOREE 0 times. No
   cannabidiol test in a WWOX-deficient system was found in the corpus.
6. **Not completed:** whether PMID 40875931 (parent survey, 50 people) holds per-drug response. Europe PMC:
   subscription required on 2026-12-08; the registry says a PDF was read earlier, and a held copy was not
   located before the stop.
