# ADV-552 predictions (written after the selection and before any card text, register cell, dossier or result was opened)

Selection state when this file was written: six slugs chosen from counts only (`LOG_rank_all.txt`, `LOG_exclusion_scan.txt`): ribitol, lamotrigine, acetylcysteine, ambroxol, cenobamate, acetazolamide. Only the compound names and the card word counts were known; no sentence of any card had been read.

## Two explanations for a fault on an unread card, observable, counterexample

| | Explanation | Predicted observable | Counterexample that would refute it |
|---|---|---|---|
| E1 | Register-level: the "found" sentence is the programme's own calculation or re-analysis clipped from a dossier paragraph, with subject, species, unit or identifier lost (ADV-548 pattern) | Sentences that mix a number with an undefined term ("planning scenario", "assigned pools"); no PMID inside the sentence; the sentence is right against the dossier but unreadable to an outsider | Every found-sentence carries an identifier and names its species and comparator |
| E2 | Source-level: a literature claim stated more generally than its paper (another tissue, model, species or timepoint) | A claim that is right for one preparation in the cited paper and opposite or absent in another preparation of the same paper | The cited passages support the card's wording at the stated scope |

Expected shares: E1 on at least 3 of 6 cards; E2 on 1 to 2 of 6; 0 or 1 HOLD.

## Per card, what I expect to be wrong (compound name and word count only)

| Card | Prediction | Why |
|---|---|---|
| ribitol | Identity or subject confusion with ribose or with a glycosylation-precursor strand; a claim about alpha-dystroglycan (matriglycan) glycosylation stated for a muscle model and carried to brain | ribitol rescue is a dystroglycanopathy literature, whereas the programme question is WWOX |
| lamotrigine | A sodium-channel claim stated without species or preparation; unit-bearing figures (concentration type) in the visible text; one sentence on a WWOX-mouse sodium-current argument that is the dossier's own calculation | 4 unit-bearing sentences were counted on this card in ADV-476 |
| acetylcysteine | A claim about glutathione or redox taken from a cell model and stated as generic; a clinical-trial outcome in a different syndrome stated without comparator | acetylcysteine has many trials in other disorders |
| ambroxol | Chaperone/GCase claim that comes from a Gaucher or Parkinson model; a "brain exposure" or lysosome statement with no identifier | ambroxol literature is lysosomal, not epileptic |
| cenobamate | Clinical (adult focal epilepsy) evidence generalised to a developmental epileptic encephalopathy; a sodium-channel (persistent current) sentence with no species | the registered evidence is adult trial data |
| acetazolamide | Carbonic-anhydrase / pH claim stated for the wrong tissue; an episodic-ataxia trial result carried as seizure evidence | the card's decisive source had no PMID/PMC from the ID converter in ADV-473 |

## Generic predictions (scored in the result)

1. At least one card has an undefined comparator in "What the analysis found". (hit if at least one)
2. No fused link label and no internal working-log text on any of the six (both generator causes repaired and deployed). (hit if none)
3. 1 to 3 of six carry a factually unsupported or overstated clause; 0 or 1 HOLD.
4. At least four of six cite no PMID, DOI or dataset identifier in the first block.
5. The found paragraph is above the ADV-531 median (262.5 characters) on at least four of six.
6. None of the six has a Decision box (only deferred-decision cards do), except cards tagged "Follow-up deferred": those I expect to carry one.
