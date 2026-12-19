# ADV-742 result — the ten built view pages under the tolerant layout

Seat: HE (`plan`). Date: 2026-12-19. Measurement only; nothing in the pages or their sources was changed. No figure was opened. No dose figure written.

**Verdict: the published surface is clean on this family. The re-check reproduces ADV-728's finding and does not extend it.** The ten pages carry the measured Figure 3B values and no trace of the old reading or of the withdrawn Figure 2 statement.

**What was searched.** The ten built pages: `index.html`, `index.{en,de,es,fr}.html`, `index_shareable.html`, `index_shareable.{de,es,fr}.html` and `shareable_package/index.html`. Each file was decoded before searching, which is what the tolerant layout means here: the data sits as escaped JSON inside the HTML, so the text was un-escaped (`\uXXXX`, `\"`, `\n`, entities), stripped of tags and bold/code markers, non-breaking and thin spaces folded, and whitespace collapsed to one line. That removes every layout that hides a phrase from a line-by-line search: table cells, bullets, card blobs and strings split across JSON keys. The patterns were then run over the whole normalised text, in English and in the four interface languages' number forms:

- the old Figure 3B reading: «~90 d», «90 days», «day 90», «P90», «ninety» and its de/es/fr forms; «~80 %», «80 percent», «75–80 %», «eighty»;
- the withdrawn Figure 2 statement: «no treated arm survives», «not rescued (at all)», «four doses», «no rescue», «death at ~17–25 d», «day 17 / day 20», «WPRE-free arm», «P40», the two low dose strings and their `×10¹⁰` forms;
- the threshold shape: «threshold», «continuum», «step not a gradient», «steep gradient», «four doses», in all four languages;
- every sentence within a window of any mention of PMID 42422765 that uses survival vocabulary (plateau, treated arm, Kaplan, lethal, dead by, death at).

**What was found.**
- **Old Figure 3B reading: zero hits** for «90 d/days/day 90/P90/ninety» in any page (the single «ninety» is «ninety-fold» about a binding ratio), and zero for the 80 percent reading of this panel. Every «80 percent» on the pages belongs to other papers (a KCNQ2 cohort, a GRIN variant screen, a Csnk2b survival figure), not to this one.
- **Withdrawn Figure 2 statement: zero hits.** The only matches are a hex code in a compound id («4E10»), generic «no benefit» of other families, and a sentence about the myelin panel («no treated arm»), which is a different figure and a correct statement.
- **What the pages say about this paper's survival**, in every copy: the high-dose arm reaches a plateau of about 76–77 percent to day 300 against the wild-type control's 71–72 percent; the low-dose arm falls to 0 percent by about day 77, and is nonetheless better than untreated knockout; «two doses cannot distinguish a threshold from a steep gradient (manifest entry 40)»; the source «refuses "a step and not a gradient"»; no intermediate dose was run. The threshold appears as a limit, never as a finding. These are the measured values and the hedged threshold of ADV-729.
- **Languages and copies.** The counts are the same in the de/es/fr pages (the cards are English strings inside localised pages), and `index.html` is byte-identical to `index.en.html` and `shareable_package/index.html` to `index_shareable.html`: ten files, eight distinct documents.

**One observation, not a defect.** The pages give «about day 77» for the low-dose extinction and do not state the manifest's own 77-versus-79 spread. That is the measured value and not the old reading, so it is not a correction; if ADV wants the spread on the pages it belongs to the next regeneration, not to this finding.

**Limits.** This is a text search of the ten built files. It does not read the images under `view/preview/` or the PDFs, and it does not cover the other published files in the folder (`research_reports/`, `assets/curated.html`, the JSON sources the pages are built from), which the brief did not ask for. By ADV-740's and ADV-741's own lesson, absence under these patterns is a lower bound: the patterns are many, but the conclusion also rests on the positive side, that every sentence about this paper's survival that the pages contain was read and is the measured one.

**What it licenses.** «The published surface is clean on this family» stays sayable, with the scope «the ten built view pages, by text». No regeneration is owed.
