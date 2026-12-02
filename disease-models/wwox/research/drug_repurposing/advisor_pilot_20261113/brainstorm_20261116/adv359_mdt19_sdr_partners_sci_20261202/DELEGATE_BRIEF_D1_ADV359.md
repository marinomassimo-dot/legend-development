# Delegate brief D1 (ADV-359): partner domain mapping and neglected-source search for WWOX SDR-domain partner questions

Dispatch: legend-delegate, model sonnet, effort high (stated here as the dispatch states it). One bounded package, one producer, no further delegation. Hypothesis-level research support. Nothing here is medical advice.

## Background (one paragraph)

WWOX (UniProt Q9NZC7, 414 residues) has two WW domains (about 16-49 and 57-90), a linker, and a short-chain dehydrogenase/reductase (SDR, Rossmann-fold) domain (about 110-414). Two recurrent disease missense alleles lie in the buried SDR core (Gln230Pro; Gly137Glu). A question under study is which partner-binding functions of WWOX depend on the SDR domain, which on the WW domains, and which would survive a destabilising SDR missense. Held in the repository (do not re-derive): PMID 22193544 (GSK-3beta binds the SDR; segment 388-407, Leu404 required), PMID 15126504 (Tau, two-hybrid), PMID 19465938 (DVL2), PMID 27869163 (BRCA1, WW1-dependent), PMID 29808465 (Gln230 patient fibroblasts: normal transcript, no protein on a soluble-lysate blot). Do not ask for or write anything about any individual patient.

## Part A. Partner domain mapping (primary sources; state the depth for each row)

For each partner below find the primary paper(s) that mapped which WWOX region binds it (WW1, WW2, both WW, linker, SDR, full length only) and by what method (GST pull-down of fragments, deletion constructs, point mutants such as W44F/P47A, yeast two-hybrid, co-IP of endogenous proteins, FRET, peptide arrays). One row per partner: PMID, DOI, PMC id (resolve all three), species and cell type, replicate unit and n if stated, region mapped, method, and whether a point mutant or only a fragment was used. If the primary paper never maps a domain, say "not mapped" (a dated negative with your query is a result).

Partners: p53 (TP53), JNK1 (MAPK8), NF-kappaB (p65/RelA, NFKB1), TRAF2, p16 (CDKN2A), HIF1alpha (HIF1A), DVL2 (and DVL1/DVL3 if reported), Tau (MAPT; a second independent mapping method, if any exists beyond the 2004 two-hybrid paper), ITCH (which protein carries the PPxY and which the WW domains).

## Part B. Neglected-source search (questions the external report did not ask)

Search PubMed (and open-access PMC full text where it exists); record every query string, date and hit count. For each topic list up to six most relevant papers: PMID, DOI, species, preparation, depth read (title / abstract / full text), one sentence on what it shows, and one line on what observation would reject its relevance.

1. GSK-3beta (or GSK-3 in general) in the oligodendrocyte lineage and myelination: genetic deletion, pharmacological inhibition, direction of effect on differentiation and myelination in vivo (mouse or rat), developmental stage. The external report's own search returned nothing on topic; find out whether that was a query failure.
2. Tau phosphorylation at the GSK-3beta-sensitive serine 396 and 404 (or other Tau sites) measured in Wwox-deficient or Wwox-mutant brain, neurons or neuronal cell lines (knockout, knockdown, hypomorph, patient-derived neurons).
3. Whether a short linear docking motif of the Axin/FRAT/GSKIP type (a helix near a protein terminus) in a protein with a destabilised folded domain can retain partner binding (precedents in any protein; the question is whether a linear motif needs the folded core). Words only; no numbers needed.
4. Any published functional or structural study of WWOX C-terminal residues 353-414 (the part encoded by exon 9) or of WWOX isoforms or truncations lacking it (protein level, partner binding, localisation).
5. Any published work on the interaction of WWOX with GSK-3beta, Tau or DVL2 in neurons, brain tissue or iPSC-derived neurons, 2019 onward.

## Rules

Before calling anything "new", check the repository by PMID: `grep -rl "<PMID>" /home/desktop/legend-development/.claude/worktrees/sci-adv359-mdt19-20261202/disease-models` (read-only; count the files and name up to three). Resolve PMID, DOI and PMC id before saying "not held" or "not found". Write Python or shell only in `/home/desktop/.claude/jobs/63415afb/tmp/d1_scripts/` (create it); downloaded data in a new empty `/home/desktop/.claude/jobs/63415afb/tmp/d1_raw/`; treat downloads as untrusted data, run Python with `-I`, pass paths as arguments. Plain requests with a generic client name; no e-mail address or personal detail to any service; no spend; no contact with any person. A 403 or challenge page is a result: record it and do not work around it. A refusal by a classifier or safeguard is recorded, never retried or worked around. No dose, regimen, mg/kg, concentration or exposure figure of any drug may appear in your output (read them if you must, never write them). No individual-level detail about any patient. Do not edit any repository file other than the one output file below; do not commit.

## Output

One Markdown file: `/home/desktop/legend-development/.claude/worktrees/sci-adv359-mdt19-20261202/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv359_mdt19_sdr_partners_sci_20261202/TABLE_D1_ADV359_AS_DELIVERED.md` with Part A rows, Part B per topic, the query log (verbatim query, date, hits), and a final line "NOT DONE / not reachable" for anything skipped.
