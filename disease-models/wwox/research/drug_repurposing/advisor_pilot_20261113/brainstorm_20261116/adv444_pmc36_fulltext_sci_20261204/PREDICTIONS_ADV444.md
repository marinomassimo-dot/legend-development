# ADV-444 predictions (written 2026-12-04T15:05Z, BEFORE any route was tried)

Question: of the 36 PMC-deposited, abstract-depth sources of ADV-437 (34 left to try: Dohare 2016 was read in ADV-437 and
Piller 2021 was upgraded by ADV-433), how many reach full text by the lawful routes (PMC article page, then Europe PMC render,
then the PMC open-access bucket), before the first challenge, 403 or refusal stops the whole PMC route; and how many of those
change a held claim, matrix cell or brief sentence?

- P1 Reach full text: 14 of 34 (range 5 to 25). Reason: ADV-437 got the PMC page for 1 of 1 deposited source and was stopped
  by a challenge only after about 170 requests, but ADV-383 (2026-12-03) met a challenge on the PMC page for the same Dohare id
  and the route is described as intermittent; the stop rule here ends the PMC route at the first challenge, so the count is bounded
  by where that falls, not by deposit status. Probability that the first challenge falls before the 34th source: 55 percent.
- P2 Claim change: 1 upgraded source changes a held claim, cell or brief sentence (range 0 to 3), at scope or panel level
  (a number, species or replicate unit), not a reversal. ADV-437 found 0 changes of a held claim among 1 upgrade and one
  second-hand partial.
- P3 Route ranking: PMC article page works most often; Europe PMC `fullTextXML` fails or returns a short body for a share of the
  same ids (HTTP 500 seen twice in ADV-433/437); the bucket route is only needed for supplements and for ids whose page is not served.
- Two explanations for abstract depth in a PMC-deposited source: (E1) a stale label or a single failed route (Europe PMC XML 500)
  was taken for closure. Predicts: PMC page success for a majority of those reached before any challenge. (E2) the deposit exists
  but automated clients are not served it (embargo stub, author-manuscript without body, or challenge page). Predicts: most
  tries end in a stub, a challenge or a 403 within the first dozen requests.
  Observable: share of sources reached before the stop that return a full body (at least three of Methods, Results, Discussion,
  or equivalent headed sections). E1 if at least 70 percent of those reached; E2 if at most 30 percent; mixed between.
- Counterexample to E1: at least three of the first ten return HTTP 200 with a stub, no body or a challenge marker.
- Ordering: by the number of assignments that cite each PMID on a line carrying a depth label (same label strings as
  `CENSUS_ADV437.md`, corpus: tracked .md and .tsv under `disease-models/wwox/` committed since 2026-11-20, `assignments/`,
  session evaluations and raw receipts excluded; 4,274 files), ties broken by the number of assignments that name the PMID at all.
  The ADV-437 list carries no counts of its own, so these were recomputed by content; the two excluded sources are listed in the result.
