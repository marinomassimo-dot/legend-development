# ADV-397 route log (2026-12-03, one try per route; clock shown by the server date headers where kept)

Target: Repudi et al., Brain 2021;144:3061-3077; PMID 33914858; DOI 10.1093/brain/awab174; PMC id: none. Client: plain HTTPS with a generic client name; no e-mail, no account, no credential, no spend. The server endpoints named below are public APIs.

| # | Route | Result | File |
|---|---|---|---|
| R1 | Europe PMC search record for the PMID | 200. `pmcid` absent; `isOpenAccess` N; `inEPMC` N; `inPMC` N; `hasSuppl` N. Full-text list names one "Free" Unpaywall link (publisher PDF) and the DOI link ("Subscription required"). 41 citing papers counted. | routes/r1_europepmc_search_core.json |
| R2 | The publisher open-access PDF link listed in R1 | **403, Cloudflare challenge page ("Just a moment…", header `cf-mitigated: challenge`).** Recorded as a result; the route is stopped (not retried, not worked around). | routes/r2_oup_advance_pdf.headers, .body |
| R3 | PMID to PMC id conversion and licence (the PubMed tools of this harness: `convert_article_ids`, `get_copyright_status`) | No PMC id; licence "All rights reserved", `is_open_access` false. | (tool output, stated here) |
| R4 | Europe PMC title search over all sources (journal records and preprints) | 2 hits for the phrase "Neuronal deletion of Wwox": the primary (no PMC id) and an unrelated in vitro Wwox paper. No preprint of the same title. | routes/r3_europepmc_title_search_incl_preprints.json |
| R5 | Europe PMC preprint-only search, "Wwox" and "Synapsin" | First call returned 503 (server error, not a refusal); one retry after 5 s gave 200: 2 hits, both gene-therapy preprints (one 2021, one 2026), none of the Brain paper. | routes/r9_europepmc_preprint_restricted_503_body.txt (503 body), routes/r9b_...json |
| R6 | Europe PMC citing-paper list of the PMID | 38 listed (record count said 41). 5 of 38 are from the same laboratory; open-access status looked up for six candidates (file r5). | routes/r4_europepmc_citations.json, r5_citing_open_status.txt |
| R7 | Europe PMC full-text XML of three open citing papers | 000 (timeout) for one, 503 for two: server errors, not refusals. Not retried on that endpoint. | routes/r6_fulltext_*.xml (error pages) |
| R8 | NCBI efetch (db=pmc) of the same three open citing papers | 200 for all three (PMC13343157, PMC8649866, PMC8623516). This is a different host and route, not a retry of R7. | routes/r7_efetch_*.xml |
| R9 | NCBI efetch of two earlier open papers of the same consortium: the floxed-allele paper (PMC3943428) and the in vitro electrophysiology paper that used the neuron-targeted line (PMC8609180) | 200 for both. | routes/r8_efetch_*.xml |

Not tried, and why: the Unpaywall API (it asks for a contact e-mail address, and the operator's address must not be sent to any service); the authors (no outside contact); the publisher HTML page of the article (the 2026-09-11 held note and R2 already show the same challenge on the publisher domain, so a second request to the same domain would repeat R2); any PDF request to the operator (standing rule).

Result of the routes, in one line: **no open copy of the Methods of PMID 33914858 exists on the routes tried; the line identity can be taken, at a lower rung, from open papers of the same consortium; the event definitions and the P17 to P18 counts cannot.**

## Raw files kept outside git

The raw full-text XML of the five open papers and the challenge page body were NOT committed (third-party full text; the electrophysiology paper's Methods also carry drug concentrations, which the programme keeps out of every repo file). They sit in the job's private temporary folder with permissions 700 and 600; sha-256 values (file name, then hash):

```
r2_oup_advance_pdf.body        7c80115f0e908a8eb3801d2c56a99f482fbb7b89af75722be0d22bc9af72449c   (challenge page)
r6_fulltext_PMC8623516.xml     b429e25e7813a9e2b90dcec11d9cb5287751246128dd6c76a7349774829c5554   (503 error page)
r6_fulltext_PMC8649866.xml     b429e25e7813a9e2b90dcec11d9cb5287751246128dd6c76a7349774829c5554   (503 error page)
r7_efetch_PMC13343157.xml      7bea83346b708e541d2c432e5da4029f69673e1abc3c6fe70926ad0e3ec2eef2
r7_efetch_PMC8623516.xml       940744b4fe351146d802bcedccfbb08acc1061be9362a33095b53bb5e7bffdea
r7_efetch_PMC8649866.xml       c430d5d2771bb0cc9cced8e27c095cab1947f1299e71ddd7bba156fd47689b46
r8_efetch_PMC3943428.xml       09901452ce8502433405fe5196db131ecf2f941a50b8efbb9cf01a1fc39c735e
r8_efetch_PMC8609180.xml       b01bfa4f6a9cb9cc1d39c167b9953e679639913d56ef74b19b4d59cc05399e02
```

`extract_passages.py` and `grep_paragraphs.py` read them from `routes/` and will not run from a fresh clone unless the XML is fetched again (NCBI efetch, db=pmc, the PMC ids above, retmode=xml). The verbatim passages the result rests on are committed in `delegate_input/`. The error-page files in the table of routes (R7 rows) are described there, not kept.
