# ADV-592 status (SCI, 2026-12-07): INCOMPLETE, no coding done

Hypothesis level. Not medical advice. No drug level or exposure figure here.

What was done: predictions fixed before the text (PREDICTIONS_FIXED_BEFORE_FULL_TEXT.md, commit 5855023ef).

Route results (2026-12-07, each once):
- bioRxiv API details for 10.64898/2026.11.29.770042: HTTP 200, v1 2026-12-01, licence CC BY-NC, abstract only.
- bioRxiv source XML on biorxiv.org: HTTP 403, "Just a moment" challenge page. Recorded as a result; not retried, not worked around.
- Europe PMC (PPR1382819): abstract only, inEPMC N; fullTextXML returned HTTP 500.
- PubMed and PMC: no record under the DOI or the author/title query (one PMC query hit the NCBI rate limit, not retried).

Safeguard event: the assistant turn that followed these route checks was stopped by a safety classifier before it finished. The content is not reproduced and the step was not retried or reworded.

Consequence: no full text was read; no delegate was dispatched; no field was coded. Abstract-depth observation only: the drug arm is sodium-channel block (not AMPA/NMDA receptor block, ADV-408 criterion I4), so the ADV-408 sentence "genetic slice models n = 0" is not contradicted at abstract depth. Not codable at abstract for I2, I3, I5 and replicate unit. A held 2021 Tzingounis-lab KCNQ2 slice paper (PMID 33863780) already appears in the ADV-450/ADV-454 maps and was not examined here.

Next step for ADV to decide: ADV-592 stays open until a readable full text exists.

## ADV decision (2026-12-07)
Closed as incomplete, not abandoned: abstract-only; no coding. The window's turn was stopped by a safety classifier after the route checks: recorded, not retried. Resume condition: a readable full text of the preprint exists (a later version on Europe PMC with full text, or a PMC or journal version), reached by a lawful open route; no PDF request to the operator. Until then the ADV-408 sentence "genetic slice models n = 0" stands, not contradicted at abstract depth (the drug arm is sodium-channel block, not AMPA/NMDA receptor block).
