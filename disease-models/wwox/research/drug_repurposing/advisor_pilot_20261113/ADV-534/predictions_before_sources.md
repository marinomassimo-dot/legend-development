# ADV-534 predictions, written after the cold read of the four rendered cards and BEFORE any source was opened

Date: 2026-12-05. Reader: one SCI window, no mandate. Material seen so far: only the four cards as the
Pages build renders them (build from `main` 178b311e9 plus the merged `development/main`, `package --pages-out`).
Not opened before this file existed: ADV-528 result, any reviewed_delta note, the register cell, the ADV-530 folder.

## Cold read, per card (what a clinician-scientist outside the field takes away)

- **Bexicaserin.** "The verified control library had no qualifying edit-cassette or splice-junction reads" has no
  referent: which library, from what, why it matters. The first block names no source at all.
- **Soticlestat.** "Mouse enzyme occupancy is near complete at one hour while brain 24S-HC has yet to fall" carries
  no PMID, species, dose route or comparator; "the source figure and supplement" names no source. The 26-37% range
  has a unit-free comparator ("than control") and no replicate unit in the first block.
- **Carisbamate.** The first block carries no PMID. "The neonatal phenytoin control" has no referent (which study,
  which species, which age). The cross-system scale sentence prints no number, so the reader cannot check it, and
  "the rat neuron and synaptic assays" and "the recombinant CaV3.1 current" name no paper.
- **Felbamate.** The first block now names two PMIDs and withholds the bath level ("kept in the dossier"). A reader
  cannot tell whether "weak-drive facilitation, late NMDA suppression" belong to one assay or both.

## Predictions (fixed before verification)

P1. Carisbamate C-2 (synaptic versus CaV3.1 range): the sentence will be directionally TRUE but under-referenced;
    the concentration ranges of the recombinant CaV3.1 paper and of the rat neuron/synaptic papers will be
    separated by roughly an order of magnitude, with the human plasma range between them closer to the lower. Risk:
    "the bath levels used in the rat neuron and synaptic assays" lumps assays whose levels differ, and the human
    free level is an estimate, so "closer" depends on which assay and which level.
    Counterexample that would falsify the sentence: a rat assay in the paper that used a bath level above the
    CaV3.1 IC50 range, or a CaV3.1 effect reported at a level within the human plasma range.
P2. Felbamate F-2: PMID 14742679 is a rat hippocampal NMDA-current study; PMID 17980555 is a rat entorhinal cortex
    slice study. Expected: the card's "weak-drive facilitation, late NMDA suppression or lower spontaneous
    excitatory event frequency" is true as a list, but the assignment of facilitation and suppression to one
    assay (rather than to the two together) may be unclear, and "the sign depends on assay and recruitment history"
    may over-read what is, in the two papers, a within-assay concentration dependence.
    Counterexample: either paper tested only one level, or reports the opposite sign for event frequency.
P3. Felbamate block 1 cut (1391 to 531 characters): the cut will have dropped the printed bath concentrations and
    most likely the numbers that let a reader see the weak-versus-strong sign flip; that loss matters little for
    the disposition but the sentence "the sign depends on ..." then lacks its evidence on the face of the card.
P4. Soticlestat: the 26-37% range and the one-hour occupancy are reproducible from the cited paper (PMID 34510432
    or its sibling) but the "uninjured adult" and "repeated exposure" qualifiers may be mixed across figure and
    supplement; at least one of the sentences will fail "number, unit, comparator, species beside it".
P5. Bexicaserin: the sentence about the control library is a methods sentence of this project, not a claim from a
    source; the source check will find no source behind it in the primary papers (verdict: no referent) and the
    card will be unclear, not wrong.
P6. Across the four cards, at least one of the "Source-reviewed additions" sentences will carry a number that does
    not match the source (the pattern of every prior blind reading), most likely in soticlestat (the Dravet-model
    counts) or bexicaserin (the GAD2 counts).

## What each outcome favours

Two explanations for any mismatch found: (a) the repair introduced the error (reworded without reopening the
primary paper); (b) the error pre-dates the repair and the producer check missed it. The date of first appearance
in the 27 Nov notes can discriminate, but only after the table is written (the notes are closed to me until then).
A sentence confirmed against the open paper by its own table or text counts as confirmed; a sentence confirmed
only at abstract depth is marked as such.

## Length proposal (item 4) basis

Median 262.5 words per card, set by the assignment; counted here on the rendered detail block.
