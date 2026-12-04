# ADV-483 · predictions fixed BEFORE any source is opened

Written 2026-12-04, SCI window (no mandate bound), own worktree. Opened so far: the assignment, the five review records (ADV-469, ADV-471, ADV-472, ADV-479 result and records) to build the list of negatives. No cited paper, publisher page, PMC record or registry has been opened by this window. ADV-470 has no folder on `main` (not landed): its records are out of scope and stated so.

## What counts as a "negative" here (comparator defined before comparing)

A verdict or sentence in the review records that rests on something NOT being in a text: a string not found, a figure/legend/table "not located", a statement "not in the text", a source "has no text body / not checkable", an abstract "gives no X". Four classes: **A** zero-hit or "not located" string search on a full text; **B** route-limited ("no body", scanned, 403): not checkable; **C** "the abstract gives no X" (full text not open); **D** corpus or repository absence (PubMed query, `main` file search). The retrieval defect found in ADV-479 belongs to A; B is its sibling (the text was never read); C and D are listed because the assignment asks for every negative, but a body-less XML cannot cause them.

## Predictions

- **Share of the negatives overturned (sentence found / verdict changed):** about 25% of all listed negatives, but concentrated: the six lonafarnib negatives already re-read by ADV-479 account for most of it (6 of 6 changed). **Outside lonafarnib, 0 to 2 of the re-readable class A and B items overturned (about 10%).** Verdict-changing among them (FAILS or NOT CHECKABLE to REPRODUCES): at most 1.
- **Cause of an overturn, if any:** (i) the text read had no body (PDF-only or scanned PMC record), (ii) the text read was a different version of the paper (author manuscript against the final text), (iii) the string was in a legend/table/section the search skipped. I expect all overturns to fall in (i) and (ii), none in (iii).
- **Items most likely to change:** class B rows where the review fell back to an abstract because the PMC XML had no body (Klatte; Tanaka; Warren and Jones; Shin), IF an open body route exists; class A rows on bodied records (Beesley blinding sentence, Wang reagent species) are expected to hold as negatives.
- **Class C and D** (abstract gives no X; PubMed zero-record queries; `main` has no folder): expected unchanged (>= 90%).

## Two explanations and observables

- **H1, route-specific defect:** the 13/25 case came from one reviewer route (PMC `efetch` of a record without `<body>`) and is confined to records for which the body-presence flag is zero. Observable: every overturned negative sits on a source whose efetch record had no body (or whose text read was another version); no overturn on a bodied record read in full. Counterexample to H1: an overturned negative on a record with a body, read in the final version.
- **H2, general unreliability of search negatives:** negatives fail also when the body is present (strings too narrow, synonyms, text in legends). Observable: at least one overturned negative on a bodied record. Counterexample to H2: all bodied-record negatives reproduce under a wider synonym search.
- Prior: H1 (about 75%).

## Method fixed in advance

For each source object: resolve PMID, DOI and PMC id first; record per PMC record whether the efetch XML has `<body>` (count of the tag) BEFORE searching; if no body, use a route that has one (PMC HTML page; publisher open page; open PDF text; Europe PMC when it responds); a 403 or challenge is recorded and that route stopped, never retried or worked around; search with synonyms and variants, not only the original strings; write "not found after: strings, corpus, date" for confirmed negatives; new dated verdicts only (old records not edited). No dose, regimen, concentration or exposure figure of any drug is written; no individual-level detail; no outside contact; SCI_CODEX not contacted; its branches are not opened (only the review records and public sources are used; the dossiers themselves are not re-read, so a claim that needs the dossier's own wording is taken from the review record's quotation).
