# ADV-385 source receipts and query log (2026-12-03)

Third-party raw files are kept outside git (job temp folder, read-only copies); only identifiers, hashes and counts are recorded here. No outside contact: public documents and public APIs only; no e-mail address sent anywhere.

## Documents read
| Id | Document | Version as printed or listed | sha256 of the file read | Depth |
|---|---|---|---|---|
| US-1 | DailyMed structured label, Fycompa, Eisai Inc. (setid prefix 71cf3309) | effectiveTime 2022-12-28, SPL version 60; DailyMed listing date 2026-01-28 | a7e80b2288a9...bab719db (full: a7e80b2288a97ca41707613a1e14b1077705e5127773375ee0a097c8bab719db) | SCI: all sections searched; sections 1, 5.1, 7, 8.4, 12.3 read; delegate: whole text, 219 of 219 lines |
| US-2 | same product, Catalyst Pharmaceuticals (setid prefix ec812ea3) | effectiveTime 2024-01-05, version 4 | 3c73d2757a30ab6fabb1f2fd1c7ed71e0f13069efa5039b25a331bc800287fe8 | SCI: string search (clobazam, cannabidiol, Epidiolex) plus the clobazam sentences read |
| US-3 | generic perampanel, Teva (bc8f7cf2) | effectiveTime 2024-09-01, version 4 | b35cd175a93d2dfa18bd49236291b288bbea93665c1b7af0d7aa4734dc287b71 | same as US-2 |
| US-4 | generic perampanel, Aurobindo (5fc14d5a) | effectiveTime 2026-10-06, version 1 | 385b9cbd7aaf5ba179e38edb51cfe4d0a479f3658a42285634e89ac674503e2a | same as US-2 |
| EU-1 | EMA EPAR product information PDF, Fycompa, English, Annex I (tablets, then oral suspension copy) | EMA page: product information last updated 26/05/2026; PDF creation 2026-04-14; section 10 date is the placeholder "{MM/YYYY}"; first authorisation 23 July 2012, latest renewal 6 April 2017 | b5542bbc20a489b9730fd4bf2ab7b210c2adb03b3f707d2db6edd804a3f94228 (752,831 bytes, equals the 735.19 KB the EMA page lists) | SCI: sections 4.1, 4.2 paediatric paragraph, 4.4, 4.5, 4.8 paediatric paragraph read; whole tablet SmPC text (1250 lines) read by the delegate; oral-suspension copy only searched (same clobazam sentences) |

Listing of all DailyMed records for the name (2026-12-03): 8 records (Eisai, Catalyst, six generics); two generics not fetched.

## Queries (2026-12-03). Counts are database counts; "returned" is what was screened.
| Label | Database | Query (abridged only by dropping field tags) | Hits | Returned |
|---|---|---|---|---|
| EA | Europe PMC | perampanel AND (behavioural OR behavioral OR psychiatric) AND (children OR paediatric OR pediatric OR adolescents) | 1124 | 100 |
| EB | Europe PMC | perampanel AND "intellectual disability" | 556 | 100 |
| EC | Europe PMC | perampanel AND (developmental and epileptic encephalopathy variants OR "epileptic encephalopathy") | 668 | 100 |
| ED | Europe PMC | perampanel AND (children OR paediatric OR pediatric) AND (regulatory OR "summary of product characteristics" OR "prescribing information" OR EMA OR PMDA) | 578 | 100 |
| EE | Europe PMC | perampanel AND (children OR paediatric OR pediatric) AND (irritability OR somnolence OR "adverse events") | 864 | 100 |
| Q5a | Europe PMC | title/abstract: (spindle burst(s) OR early network oscillations OR giant depolarizing potentials) AND (NBQX OR CNQX OR "AMPA receptor antagonist" OR GYKI) AND (cortex OR cortical OR neocortex) | 0 | 0 (a first attempt returned HTTP 503 twice before the sort parameter was removed; recorded, not worked around beyond that) |
| Q5b | Europe PMC | title/abstract: (spindle bursts OR early network oscillation(s) OR cortical early network) AND (glutamate OR AMPA OR NMDA) | 8 | 8 |
| Q5c | Europe PMC | title/abstract: (up state(s) OR recurrent network activity OR network bursts) AND (AMPA OR NBQX OR CNQX OR GYKI) AND (NMDA OR APV) AND (neocortex OR neocortical OR cortical) AND (postnatal OR juvenile OR developing OR immature) | 1 | 1 |
| Q5d | Europe PMC | title/abstract: (NBQX OR CNQX OR GYKI OR "AMPA receptor") AND ("NMDA receptor-dependent" OR "NMDAR-dependent") AND (burst(s)) AND (slice(s)) AND (neocortex OR neocortical OR cortex) | 0 | 0 |
| P1 | PubMed (tool) | neonatal cortex slice spontaneous bursts NBQX APV | 0 | 0 (the tool ANDs every term; too narrow) |
| P2 | PubMed (tool) | spindle bursts neonatal cortex AMPA receptor antagonist in vivo | 2 | 2 (17093125, 18663251) |
| P3 | PubMed (tool) | Up states neocortical slices NMDA receptor AMPA receptor antagonist postnatal | 0 | 0 |
| P4 | PubMed (tool) | early network oscillations immature neocortex glutamate receptor antagonists | 1 | 1 (15056708 = Demarque 2004, PMC6730015, DOI 10.1523/jneurosci.5338-03.2004; abstract read through Europe PMC) |
| P5 | PubMed (tool) | hypoxia-induced seizures neonatal rat NBQX AMPA antagonist | 3 | 3 |
| P6 | PubMed (tool) | immature cortical slices epileptiform bursts AMPA NMDA antagonist developmental | 0 | 0 |
| P7 | PubMed (tool) | perampanel neonatal rat seizures | 4 | 4 |

## Access results
- Europe PMC `search` endpoint: HTTP 503 on two attempts of Q5a with a sort parameter; worked after removing the parameter (one change, not a workaround of a refusal).
- PMC efetch XML for PMC6671804 (Allene 2008): the file returned only the front matter with the note that the publisher does not allow downloading full text in XML form. The PMC article page returned a reCAPTCHA challenge page (HTTP 200, 21,435 bytes, no article text). Both are results; no further attempt.
- No classifier or safeguard refusal occurred.
