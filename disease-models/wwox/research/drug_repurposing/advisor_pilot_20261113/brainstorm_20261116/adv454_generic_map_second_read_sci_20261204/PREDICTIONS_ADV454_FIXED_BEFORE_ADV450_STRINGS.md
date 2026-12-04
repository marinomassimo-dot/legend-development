# ADV-454 predictions and my own string set (fixed 2026-12-04, before opening any ADV-450 search string)

Status when written: I had NOT opened the ADV-450 map, result, predictions, receipts or blind-reader files. I had only listed folder names and grepped file names and the word "ADV-450" across the pilot folder (duplicate check by content: only the ADV-445 operator page and the ADV-446 map cite ADV-450; no file reads it a second time).

## Two explanations for the 0-of-49 negative ("systemic AMPAR block in healthy P8 pups with oligodendrocyte stage counts: not found")
- A. True gap: the literature on developing-rodent AMPAR antagonists in the oligodendrocyte lineage is injury-model (hypoxia, hypoxia-ischaemia, excitotoxic white-matter injury), in vitro or slice physiology; a healthy-pup systemic block with stage counts was not done.
- B. Vocabulary miss: such a study exists under words the first strings did not use (white matter, myelin basic protein, PLP, Olig2, NG2, PDGFRA, CC1, topiramate, perampanel, GYKI 52466, NBQX, CNQX, talampanel, IEM-1460, CP-465,022, GluK, GluA2, Gria), or sits in a record whose body is in PMC but whose abstract does not name the drug.
- Predicted observable: A predicts my strings return neonatal injury-model and in-vitro hits (I expect at least one injury-model hit that ADV-450 did not list) and zero healthy-pup systemic-block studies with stage counts. B predicts at least one record with a systemic antagonist in non-injured P5-P12 rodents plus an OPC or oligodendrocyte stage readout.
- Counterexample that would break the negative: a record giving NBQX, GYKI, perampanel, talampanel or topiramate by systemic route to uninjured neonatal rodent pups AND counting OPC / pre-myelinating / myelinating oligodendrocytes (or myelin proteins by stage).
- Prior: A holds, about 0.7; probability that I find at least one adjacent hit ADV-450 did not list, about 0.8.

## Other predictions
- P2 (three slice-with-AMPAR-arm groups): printed age, preparation and antagonist match the cited sentence for at least 2 of 3; at least one carries a wording defect (age range printed as a single age, acute vs organotypic slice, NBQX vs GYKI, "network activity" vs "single-cell current"). Counterexample: all three exact.
- P3 (Steinberg 2021, PMID 34268881): the paper reports patient-variant human neural cells with cell-attached recordings, as printed; the part likely to be over-read is what the recordings show (spiking, not network synchrony).
- P4 (counts and offer for decision 3): at least one count or denominator in the repaired map is not reproducible from the cited records, because the repaired map was never re-read; at least one sentence of the offer can be misread as "no laboratory can do X" instead of "not found after these strings".
- P5 (decision): the map is offered after repairs, not held; the optional third laboratory type survives.

## My string set (built before ADV-450's; run on PubMed title/abstract and Europe PMC open-access full text)
- Receptor or drug block (any of): AMPA receptor antagonist; AMPA antagonist; kainate receptor antagonist; GluA2 or GluA1 knockout; NBQX; CNQX; GYKI 52466; GYKI 53655; perampanel; talampanel; topiramate; IEM-1460; CP-465,022; philanthotoxin; selurampanel.
- Lineage (any of): oligodendrocyte precursor; OPC; NG2; PDGFRA; Olig2; oligodendrocyte lineage; myelination; premyelinating; myelin basic protein; white matter; CC1; O4.
- Age and species (any of): neonatal; newborn; postnatal day 7; P7; P8; P9; P10; pup; developing brain; immature; rat; mouse.
- Route (any of): intraperitoneal; subcutaneous; systemic; in vivo; injected; administered.
- Healthy-pup rule: a record counts for the negative only if no injury or disease model is the experimental condition; injury models are listed as adjacent hits.
