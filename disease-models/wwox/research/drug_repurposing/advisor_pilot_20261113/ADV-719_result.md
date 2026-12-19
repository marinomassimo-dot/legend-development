# ADV-719 — the held copies of the F237L paper read; the receipt recorded

Orchestrator, 2026-12-19. Perimeter kept: allele- and method-level facts only; no person-level clinical detail, no age, kin term, sex or place on any line that names the allele, no dose; **no PAPER record and no claim registered**. Full reading notes: `research/fulltext_dossiers/PMID43135548.md`; locators: `research/deepdive_manifests/PMID43135548.json`; receipt `FTR-20261219-43135548-01`.

## One-line depth statement
**partial_fulltext_read: body text, all tables and the whole supplement read from held bytes; figures 1, 3 and 4A inspected; the clinical photographs (Figure 2) deliberately not opened and one other-gene map (4B) not inspected; reference list enumerated (36), not opened.**

## The three questions
1. **Supplement and C3: the supplement is a 19-gene list (OMIM, location, disease, inheritance); no variant, no criteria. C3 survives.** The authors give four ACMG codes (PM2, PP1, PP3, PP4) and **no strength level for any**; the strengths in ADV-560 C3 are the published scheme's defaults, not the paper's statement. New text facts: classification by an automated ACMG-based tool plus clinician association; a 5% frequency filter with rule BA1; **no gnomAD value is stated for this variant while one is stated for a variant of another gene in the same paper**.
2. **Panels: the alignment (3B) and the ClinVar map (4A) yield values; the chromatograms (3A) and pedigree (1) yield structure and pixels only; none yields a function.** 3B: ten rows, **F under the marked position in all ten**, one row differs in the adjacent column, residue number reconstructed as 237 from the printed end index; the species names are in the page text layer only and pair with rows by order. 4A: key counts 23 + 12 + 9 + 1 = 45 against the Discussion's 44 (the in-frame deletion); the variant is drawn under the green band, and green as SDR is an inference (colour key not in the text layer). **"The panels do not yield function" closes the question open since November: the value-bearing panels describe context, not effect.**
3. **Receipt: warrantable at partial depth, recorded.** The cap on figures is a perimeter choice (clinical photographs), not an availability limit. **A PAPER record is warrantable at `partial_fulltext_read`, as the repository's precedent (PMID 31353122) shows; its role would be a single-family VUS-level report; ADV rules, I registered nothing.**

## What the read corrects in ADV-560
Species of the alignment: in the figure's text layer, not absent. Conservation: now read, F in ten of ten rows. Supplement: opened. Figures: three inspected. Confirmed: no gnomAD value for the variant; the text does not place the residue in a domain; the table calls the variant novel next to a ClinVar accession.

## Verification and labels
**Producer: my own non-blind reading. Verifier: one blind `legend-delegate` (sonnet, effort high) on a self-contained packet of copies (two text layers, the supplement text, three figure images, a written rule to open nothing outside):** nine questions answered without any conclusion and eleven statements checked; **no disagreement of substance**; one PARTLY (the supplement's own title wording differs from the paper's list entry). It did its own count for the residue number (237) and its own column judgement for the adjacent difference in one row, and flagged that row 4 ends one residue early and that the species-to-row pairing is by order only; I carry both flags. **Not covered by the verifier:** the four in-silico scores and the coverage figures (my reading only).

## Copies and the earlier mistake
The three held files were copied unchanged under `files/fulltext/` with the repository's naming convention (SHA-256 equal to the originals; the XML equals ADV-560's recorded digest) and a text layer derived with `pdftotext -raw -nopgbrk`. They are gitignored; the manifest names them and the verification ran against the shared checkout (`--artifact-workspace`).

## Declared gaps
Dependency-integrity screening not run (the retraction snapshot file is absent here; fetching it was not done and nothing was spent); no group-level query; the six gene-direct references (numbers 4, 13, 14, 33, 34, 35) recorded as unresolved debt, their authors present in the registries by name only; the manifest passes STRICT with one declared gap.

## Not done
No PAPER record, no claim, no change to any scientific current file, no contact, no fetch. Labels were corrected **by** the receipt in the same landing (section below).

## Labels corrected by the receipt (same landing)
- **Census** update of 2026-12-19: depth line, copies line and decision bullet updated by the receipt; **the trigger "a completed read of the held figures and supplement" fired and changed nothing, so the decision stands**; that trigger is removed for that reason. **The paper is still NOT named by identifier in the census, and this corrects a premise of the brief and of my own first note: the unread-premise ratchet clears a cited PMID only on a complete_fulltext_read receipt, a registry record declaring the full text reviewed, or a full-text-queue entry (`session_self_eval.unread_premises`). A partial receipt clears nothing.** So the receipt fixes the depth label and the persistence fact, but does not by itself let the reasoning layer cite the paper. A complete receipt would need the clinical photographs and the other-gene map opened (the photographs I deliberately left shut); a queue entry would declare debt I do not intend to pay; a registry record declaring full text reviewed would be false at this depth. ADV rules which, if any. (The file name of the manifest also contains the PMID and also matches the ratchet's pattern: I referred to it in words.)
- **ADV-619 row P08** `read_depth`: `partial_fulltext_read (receipt …)`; `count_status` untouched.
- **ADV-666** row: "fully consumed" stays corrected, now saying a receipt at partial depth exists since today and no PAPER record yet.
- **RP-008** sentence updated through the portfolio upsert (only RP-008 changed).
- **Derived surfaces moved by the receipt:** the ledger length it stamps moved `ranking.json` and `selections.tsv` (37 `evaluated_on` stamps 2026-12-13 to 2026-12-19; order digest `ff38fcaa61295a5a` unchanged, ranking test 74 OK), and the view pages carry that date, so the ten view pages, `DEPLOY.md` and the shareable package were regenerated (first run of the view tests: 3 failures, all this date; after regeneration `check` reports current for full and shareable).
