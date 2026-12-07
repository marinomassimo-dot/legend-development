# ADV-588: predictions, fixed before the sources of items 4 to 9 were read (2026-12-07)

Honest timing note: items 1 to 3 were read (held full text, figures, the ChEMBL rows) before this file was
written, so for them the entries below are the explanations as they stood when ADV-575 flagged them and are not
predictions. Items 4 to 9 were written before any source of theirs was opened. A tenth task, the primary read of
the chlorzoxazone report sentence, is listed as "item 10" (the order names nine items plus this repair).

Comparator for every item: the sentence as it stands on main 85720c7ca against the cited primary or register
source only; a clause is SUPPORTED only if the source text (or a figure panel I open myself) carries it.

## Two explanations for the whole population
- **E1 (inherited slip).** Each flagged clause was a transcription or compression slip made when the sentence
  was first written (a dropped direction, a collapsed range, a word like "alike"). Observable: the source holds
  the finding, and a figure-free rewording that restores the direction or the range is SUPPORTED. At least
  six items end as "needs rewording" and none ends as "drop the clause".
- **E2 (unsourced clause).** Some clauses were never in the cited sources (written from memory of another
  paper or from an adjacent source). Observable: after reading the named sources and a topic-word grep, the
  clause is not found anywhere in the held corpus and has to be dropped or marked UNVERIFIABLE. Predicted for
  item 4 (perampanel and intracellular Ca2+ in needs-039) and item 6 (the ASIC1a clause of ranking-061).
- **Counterexample to E1:** an item whose clause the source carries exactly as written (SUPPORTED, no edit).
  **Counterexample to E2:** the clause found in a held source the packet did not name (then the repair is a
  source pointer, not a deletion).

## Item-level predicted observables
- Item 4 (needs-039 absence sentence, dated search): predicted to hold for WWOX systems after a grep of
  `analysis/`, `research/`, `continuous_compounds/` by memantine, perampanel and WWOX synonyms. A hit would be a
  WWOX slice or model study of either drug.
- Item 5 (ranking-059/060 "TASK-1 not reached"): superseded by the it44 K2P primary README; predicted to read
  "measured, only above the working window".
- Item 7 (reader_table-027 "alike"): predicted that TREK/TRAAK-type channels are only weakly blocked and
  astroglial Kir4.1 is weak in situ, so "alike" must go.
- Item 8 (dossier-024, Codex lane): predicted that the source reports both Glu and GABA reduced and Glu more
  than GABA at the lower condition; I write the proposed sentence and do not edit.
- Item 9 (etifoxine.json:7): predicted that the comparison with the rat fast-current assay level is carried by
  the source rows; the risk is the word "nominal".
- Item 10 (chlorzoxazone.json:25 primary read): predicted unreachable (publisher refusal seen in ADV-575). If
  reached, the direction (lower in the obese group) is checked against the paper's own table.

## Rule applied to every rewrite
No absolute concentration, no removed figure quoted, no dose, regimen or exposure figure; a clause that rests
only on a figure image is marked UNVERIFIABLE and dropped or softened to what the text carries, unless I open
the figure panel myself and say so.
