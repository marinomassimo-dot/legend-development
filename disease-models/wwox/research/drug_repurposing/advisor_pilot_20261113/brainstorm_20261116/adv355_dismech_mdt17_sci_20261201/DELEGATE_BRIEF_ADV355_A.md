# Delegate brief A (ADV-355): eleven primary papers on radiprodil, GluN2B, PP1/calcineurin/Akt/GSK-3beta, interneurons, oligodendroglial NMDA receptors and 25-hydroxycholesterol (hypothesis level; not medical advice)

Model: sonnet. Effort: high (the Agent tool has no effort parameter; this states it). One bounded task, no spend, no contact with anyone, read-only toward the repository. Write ONE file: /home/desktop/.claude/jobs/bbe8566f/tmp/delegate_a_out.md . Reply with that path and at most 120 words.

Your tools: PubMed MCP (search, metadata, ID conversion, full text for open-access articles) and WebFetch for open-access pages (Europe PMC, PMC). Plain requests only, generic client name, never any personal detail. A 403, 401, 429 or challenge page is a RESULT: write it down once and do not retry or look for another route to the same page. If a safety or classifier stop interrupts you, say so in the output file and stop that item; do not reword and retry.

Repository root for reading (do NOT cd elsewhere): /home/desktop/legend-development/.claude/worktrees/sci-adv355-mdt17-20261201 . Never search files/ recursively; do not open anything under files/adv174* or files/adv175*; do not open PMID 42422765; never open or quote anything about a named individual.

DOSE RULE (binding): do not copy any dose, regimen, schedule, mg-per-kg figure, plasma or brain concentration, occupancy-to-dose mapping or exposure figure of any drug into your output, and do not derive any. Where a source passage is a dosing or exposure sentence write "dose/exposure text present, not copied". In-vitro bath concentrations of tool compounds and receptor IC50 or potency values ARE allowed (they are pharmacology of the receptor, not a dose); label each with preparation and unit.

## The papers (resolve each by PMID with the ID converter first; give PMID, DOI, PMCID, title, first author and year; if a PMID does not match the topic below, say so and stop on that item)
1. 32106360 radiprodil in juvenile rat seizure models and infantile spasms
2. 32822519 paediatric pharmacokinetic and receptor-occupancy modelling of radiprodil (say what is MODELLED versus OBSERVED; no doses)
3. 38529699 Grin2a gain-of-function mouse and radiprodil
4. 16155008 NR2B NMDA receptors, PP1 and GSK-3beta (a positive feedback loop)
5. 30176218 GluN2B, calcineurin, Akt and GSK-3beta in immature hippocampal neurons
6. 16300633 resolve first: the report cites it for the GluN2B, PP1, calcineurin, Akt, GSK-3beta arm; say what it actually is
7. 40931040 GluN2A inhibition, parvalbumin interneurons and prefrontal cortex
8. 22238099 GluN1 deletion in oligodendroglial lineage cells and experimental autoimmune encephalomyelitis / development
9. 26482736 neonatal NMDA-receptor blockade and developmental neuroapoptosis (resolve what it is; if it is not on that topic say so)
10. 19250336 25-hydroxycholesterol and oligodendrocyte (158N) apoptosis
11. 35001412 plasma 24S-hydroxycholesterol lowering by soticlestat in healthy adults (report ONLY compartment, population, n, and the range of percentage reduction, and what is NOT measured; no regimen)

## What to extract per paper (one block per paper)
- Read depth: full text (name the route and the sections you actually read), or abstract only, or not accessible (say which access step failed). An abstract is not a read: if you only saw the abstract, say so in the first line of the block.
- Preparation: species and strain, sex if stated, AGE, tissue or culture type (acute slice, dissociated culture, in vivo, recombinant cells), brain region, cell type.
- Replicate unit and n for each headline number (cells, slices, animals, patients, independent cultures) and the species beside it.
- Which receptor subunit or combination (GluN1/2A, 1/2B, 1/2A/2B, 1/2C, 1/2D...) and which compound; for readouts say what is measured (current, phosphorylation at a named residue, kinase activity, seizure score, myelin marker, cell death) and flag when a phosphorylation is used as if it were activity.
- The main result in your own words (not copied), then: what it does NOT show.
- Two short verbatim locator quotes (each at most 25 words, with section or figure) from the full text that support the preparation and the headline result, so that I can record a receipt. Do not quote dose text.
- For item 1 and 3: separate preclinical from clinical, give patient numbers for the clinical part, state whether controls exist and who judged response.
- For item 8: say which cells carried the deletion, which age, which outcomes (maturation, myelination, EAE susceptibility), and say plainly that this tests oligodendroglial receptors and not a drug acting on neuronal receptors.
- For item 9: what age, what agent class, what readout (apoptosis, behaviour), and which evidence there is that a GluN2B-selective agent does or does not reproduce it. Do not infer any exposure.
- For item 10: which cells, which concentration range, which readout, and whether the paper compares that range with any concentration that antagonises 24S-hydroxycholesterol potentiation (it probably does not: say what it says).

## Output form
One block per paper in the order above, then a final section "What I could not access or resolve" listing identifiers, routes tried and HTTP results. Label every number by figure or table, panel and row, with unit and species. Recompute any ratio or percentage you print from the source numbers and show the two inputs. No file outside the output path may be written. No scoring, ranking or recommendations: extraction only.
