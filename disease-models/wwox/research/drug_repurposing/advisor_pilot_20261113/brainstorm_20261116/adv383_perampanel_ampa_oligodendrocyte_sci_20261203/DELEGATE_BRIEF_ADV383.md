# Delegate brief, ADV-383 (producer; model sonnet, effort medium; one delegate, one dispatch)

Hypothesis-level literature evidence map. Not medical advice. Reference genotype class only; no individual-level detail anywhere. NO drug dose, regimen, mg/kg, concentration or exposure figure in anything you write (omit them even if the paper prints them). No lists of search strings in your output: name the topic of a search in one phrase at most. If a tool refuses or a page is a challenge page, record that as the result, do not work around it. Open material only (PubMed tools, PMC full text, Europe PMC, open pages); no spending.

## Question
Which published reports bear on whether blocking AMPA receptors (perampanel or other AMPA-receptor negative modulators or antagonists) helps, hurts or does nothing to oligodendrocyte-lineage cells and myelin? Output one table of at most 30 candidate records, each with a PMID (resolve PMID, DOI and PMC id; never report a DOI alone).

Already held, do NOT spend effort re-reading but DO list them in the table with tag HELD: PMID 26985043 (preterm rabbit haemorrhage, perampanel and NBQX), PMID 31340538 (Wwox-null rat histology), eLife 2017 genetic deletion of AMPA subunits in the oligodendrocyte lineage (find its PMID), the 2026 Glia paper on activity reduction in P4 cortical slices (DOI 10.1002/glia.70157; find its PMID).

## Blocks to cover (aim for coverage of each; say explicitly if a block returns nothing)
A. AMPAR expression and function on OPCs and oligodendrocytes across development: neuron-to-OPC synapses, GluA2 calcium permeability, effect of block or genetic loss on OPC proliferation, differentiation, survival, myelination, in vitro and in vivo.
B. Perampanel specifically in any demyelination, remyelination, hypomyelination, white-matter injury or developmental myelination model (include autoimmune demyelination and toxin demyelination models, and perampanel arms of seizure models that report a myelin readout).
C. Other AMPAR antagonists/negative modulators (NBQX, talampanel, GYKI-type compounds, topiramate-class where AMPA action is the stated mechanism, selective Ca2+-permeable AMPAR blockers) in the same model classes.
D. Reports where AMPAR block or activity reduction during early postnatal development (rodent P0 to P21) changes OPC number or stage or myelin.

## For every record give (one row)
PMID | first author, year | species, strain if given | age at manipulation and age at readout | model | what exactly was blocked or deleted (drug class or gene; no dose) | readout (what was counted/measured, which marker) | unit n (animals, litters, cells, slices: say which) | direction for AMPAR block: FAVOURABLE / NEUTRAL / UNFAVOURABLE / MIXED for myelination or the OPC/oligodendrocyte readout, with one-sentence reason | DEPTH READ: BODY (you read results text and figure legends of the full text), ABSTRACT, or SECOND-HAND (quoted by another paper) | locator for the key claim (figure/panel/table or paragraph) when BODY.

## Rules
- Read the full text in PMC where open; depth label must be what you really did. Never promote an abstract to BODY.
- Direction is about the AMPAR-block arm. A genetic deletion of AMPAR subunits counts as block with a note "genetic, constitutive/conditional".
- State the comparator in each row (vehicle, wild type, littermate, contralateral...).
- If a report finds no effect, include it as NEUTRAL; negatives matter.
- A report whose abstract claims an effect but whose figures you could not open: say ABSTRACT.
- Also list, under the table, up to 8 further candidate PMIDs you did not have time to place, one line each.
- Finish with a section "Searches run": for each search state corpus (PubMed/PMC/Europe PMC), date, and number of hits, in a phrase each (no verbatim lists).

Write the result to: ./DELEGATE_TABLE_ADV383_AS_DELIVERED.md (in the folder you are told). Do not edit any other file. Return a short summary (under 200 words) and the file path.
