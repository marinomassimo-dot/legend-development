# Delegate brief, ADV-386 package S (producer), sonnet, effort medium (SCI, 2026-12-03)

Hypothesis-level literature search. Not medical advice. Public sources only (Europe PMC REST API, PubMed through the tool). No spend, no outside contact, no login. A challenge page, HTTP 403 or 5xx is a RESULT: record it, do not retry in a loop, do not work around it. Never put an e-mail address or any personal detail in a request. No dose, regimen, mg/kg, concentration or exposure figure of any drug anywhere in your output (if a source prints one, write "figure omitted").

## Question

Which records on the oligodendrocyte lineage (precursor cells, differentiating cells, myelin, survival) after block or loss of AMPA-type glutamate receptor signalling exist that the list below does NOT already hold? Interest is in age, in vivo versus ex vivo, readout, unit n, direction, with priority on: (a) developmental age (rodent P0 to P21, or slice or culture equivalent), (b) a pharmacological block in vivo, (c) absolute counts of precursor or differentiating cells.

## Run these query classes in Europe PMC (title, abstract and full-text fields where the API allows; record each exact query string, date, corpus field and hit count)

1. AMPA receptor antagonists as a class with oligodendrocyte or OPC or myelin terms (use synonym variants: AMPA, AMPAR, non-NMDA, quisqualate; NBQX, CNQX, GYKI 52466 and related 2,3-benzodiazepines, talampanel, topiramate, perampanel, irampanel, selurampanel, tezampanel).
2. GluA1, GluA2, GluA3, GluA4, Gria2, Gria3 knockout, knockdown or conditional deletion with OPC, NG2, Pdgfra, oligodendrocyte or myelin terms.
3. OPC or NG2-cell synapse, neuron-OPC synapse, vesicular glutamate release onto OPCs, activity-dependent myelination, with an AMPA/kainate block arm.
4. Calcium-permeable AMPA receptor, philanthotoxin, naspm, IEM-1460, with OPC or oligodendrocyte.
5. Neonatal or perinatal white-matter injury, periventricular leukomalacia, hypoxia-ischaemia, with AMPA/kainate antagonists or topiramate, readout oligodendrocyte or myelin.
6. MeSH variants: "Receptors, AMPA/antagonists and inhibitors", "Oligodendroglia", "Oligodendrocyte Precursor Cells", "Myelin Sheath", "Excitatory Amino Acid Antagonists", "Receptors, AMPA/genetics", combined by AND.
7. Perampanel (and its synonyms E2007, Fycompa) with any of: oligodendrocyte, OPC, myelin, white matter, glia, development, neonatal.

Screen by title, then read the abstract (and the full text when Europe PMC marks it open: use the fullTextXML endpoint) of every plausible hit. Page through hits; do not stop at the first page when a query returns 100 or fewer.

## Already held, DO NOT re-report (PMIDs)

28608780, 42334020, 26985043, 31340538, 27796063, 25739948, 11125001, 10613826, 10613825, 15130951, 11205156, 38064562, 40498853, 41766232, 43033961, 41781676, 17342781, 37428632. Seen but not placed (you may include them only if you read more than the abstract): 29175488, 21880926, 25821912, 25130621, 18579741, 42865667, 14556941, 35782016.

## Output (write ONE file, `DELEGATE_TABLE_ADV386_SEARCH.md`, in the folder named in the dispatch)

1. Searches run: query string, field, date, hit count, number screened, number kept.
2. Table of NEW records only: PMID | DOI | PMC id if any | first author, year | species and strain | age at manipulation and at readout | in vivo or ex vivo | what was blocked or deleted (class, not amount) | readout (marker) | comparator | unit n (animals, slices or cultures, stated) | direction for the AMPAR-block arm (FAVOURABLE, UNFAVOURABLE, NEUTRAL, MIXED, NOT TESTED) with the reason | depth (ABSTRACT, BODY with the section or figure read) | locator.
3. For each BODY row, quote verbatim the sentence that carries the direction and the sentence that carries the unit n.
4. A short list of records you could not open (access result stated).
5. Do not state a fact you did not read. Where a field was not read write "not read". Do not infer an age from a title.
