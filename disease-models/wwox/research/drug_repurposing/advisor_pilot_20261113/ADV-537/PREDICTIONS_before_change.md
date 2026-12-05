# ADV-537 predictions, fixed before any generator or register edit

Written 2026-12-05 by the SCI window. State of knowledge: ADV-536 result read in full; `repurposing_compound_analyses.py` read in full; the
baseline build (`repurposing_view.py package --pages-out` on merged main bf718bfa5) reproduces the section hash 1cecad0c... with 242 cards; the rendered
text of the 7 fused cards and of the 4 pending cards read. No source paper opened yet.

## Generator 1 (fused label)

Two explanations for the fused label.
- A (cut position): `re.split(r"\s+\[", body)` needs whitespace before "[", and the body of these lines begins with the link itself. Predicted observable:
  all 7 lines begin with `[`; a cut that accepts a link at position 0 yields an empty lead for every line whose link is followed only by separators.
- B (intended heading): the leading link is a deliberate section heading the author meant to display. Predicted observable: a register convention or a test asserting
  the label is shown. Counterexample that rejects B: no test or document asks for it, and five of the seven print only a label list.

Predictions of the fix. A plain "cut at the first link" empties the lead on ALL 7, including hydroxocobalamin and nicotinamide riboside whose first link is
followed by nine and ten sentences: that would delete their content, not only the label. Predicted: the label must be dropped but the text after it kept when
it holds a sentence, and dropped when it is only separators or "and". Predicted card changes of (A) alone: ascorbic acid, oxcarbazepine, squalene, valproate and
taurine lose their first box (label-only text); hydroxocobalamin and nicotinamide riboside lose only the label words. Group, strand, role and link targets
unchanged because the group is read from the label and the lead's words, and no group regex matches a label word. Counterexample: any of the 7 changing group.

## Generator 2 (pending cards)

Two explanations for the 745-word card.
- A (omission): the pending card was written for rows whose next_test is one short sentence (ifenprodil 29 words, NBQX 26) and nobody tested a long row.
  Predicted observable: only V10 exceeds 200 words (ADV-536 measured next-largest 198) and the card text is exactly next_test.
- B (design): next_test was chosen on purpose as the only field that is research-actionable. Counterexample that rejects B: the existing test asserts only that
  "Check target engagement." appears, not that other fields are excluded.

Predictions: ADV-536 and the assignment name three cards; I predict FOUR change, because the pending group has four cards (carbenoxolone, ifenprodil, NBQX and
traxoprodil, row V08 whose next_test is one sentence) and the generator path is shared; traxoprodil changes by construction and I report it. The full 745-word
row is already on the page in the compound view (`id="cv-V10"`, closed details), so the moved text stays reachable without a new note: predicted observable,
the built index.html holds the full next_test text of V10 outside the Compound Analyses section. If so, no dated section in a note is needed.
The first sentence of V10's next_test is predicted to be cut correctly by a sentence splitter despite "Ba2+-" and "E_K" notation; a risk is a split inside "e.g." or
"vs." in other rows (checked on all rows).
Predicted counts: the other 238 cards are byte-identical; the card count stays 242.

## Wording (C)

Predicted verification outcome of the fixes ADV-536 proposes: the fixes that rest on papers it opened (N-3, N-4/N-5 species and model, H-3, H-5) hold when I
re-open them; the fixes that rest on dossiers only (Forny fold-changes, Ichikawa 25 to 30% and 80%, the spectroscopy paper "six of six, four of six",
Repudi callosal, the atlas) are the likeliest to fail or to need a narrower wording. Expected dropped clauses: at least one of the six dossier-only papers.
Expected hardest PMID: the fetal glycoproteomic atlas (PubMed zero hits in ADV-536), so no PMID for it, and the clause stays without a PMID.

## (F)

222 of 242 cards print no PMID (ADV-536). Predicted under the rule "at least one PMID per source-bearing card": about 220 fail; under "per source-bearing sentence" all
242 fail except those printing a PMID in each sentence (about 0 to 3).
