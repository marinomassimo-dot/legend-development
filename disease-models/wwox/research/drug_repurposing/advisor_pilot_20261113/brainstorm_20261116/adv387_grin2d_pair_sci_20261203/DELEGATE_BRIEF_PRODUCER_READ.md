# Producer brief (ADV-387): read one open-access mouse paper at body depth and fill a neutral extraction table

Dispatch settings: model sonnet, effort medium (stated, not inherited). Do not start agents. Output folder: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv387_grin2d_pair_sci_20261203/delegate_read/` (create it). Write `RESULT_READ.md` there. Do not edit any other file.

## Source

Paper: PMID 40200555, DOI 10.1093/brain/awaf125, PMC12588716 (Brain 2025, GRIN2D V664I knock-in mouse). Reach the body with the web fetch tool at `https://pmc.ncbi.nlm.nih.gov/articles/PMC12588716/` (HTML). The XML route is closed by the publisher; do not try other routes or services. If the page returns a challenge, an error or a block, write the status and the first lines verbatim under `ACCESS RESULT`, then stop: a refusal is a result and is never worked around or retried. If a classifier or safeguard refuses a call, record it and stop.

Read in the page, in this order: Methods (animals, Cre lines, conditional design, ages, n, statistics), Results (every figure legend and the text that cites it), Discussion (limitations), any supplementary figure legend visible on the page, and any notice of correction that appears on the page. If figure images are unreachable, use the legends; say which figures you could and could not see.

## What to extract (neutral: the brief states no expected answer)

Write one row per item with columns: ID, item, value exactly as printed (quote in quotation marks), locator (section or figure and panel), unit of replication (animal, cell, slice, or not stated), species and strain, age of the animals, n as printed.

1. The alleles and lines: name of the variant line, how the variant is made conditional (the design in words, as printed), every Cre driver used (name as printed, source if given), the cell class each is said to target, and every statement or panel that checks where recombination occurred (reporter cross, staining, sequencing), with the cells counted and the n.
2. Every genotype group compared in each experiment (global heterozygote, each conditional arm, each control, including Cre-only or wild-type controls if present).
3. For each readout, one row per figure panel: seizure (incidence, age of onset, survival), EEG or ECoG or SWD (age, group, quantity), behaviour, local field potential, patch-clamp (which cell type was recorded, how it was identified, the age, the quantity, cells and animals), synaptic imaging or electron microscopy, anything else. Give the statistic test named and the p value as printed.
4. The conditional arms specifically: for the interneuron-directed arm and for the excitatory-forebrain arm, the onset age, survival, SWD, seizure and every comparison to the global heterozygote, as printed. Say whether any arm separates parvalbumin, somatostatin or another interneuron class, and whether any pyramidal-cell recording exists in the conditional arms.
5. Ages: the postnatal day of each assay that is stated, and any assay done only in adults.
6. The therapeutic-intervention sentence in the summary: what class of intervention, what readout, what n. Do not transcribe any amount, concentration or dose: if one is printed write `[amount omitted]`.
7. What the Discussion says about how an interneuron-restricted variant could produce the phenotype (mechanism offered, alternative explanations, limitations named by the authors), quoted.
8. Any text on the page that marks a correction, erratum, or a changed figure or number.

## Rules

- Quote; do not paraphrase numbers. Label every number by figure and panel and row.
- Mark each item READ (you saw it), LEGEND ONLY (figure image not seen) or NOT FOUND (after the strings you searched). Do not fill a gap from memory or from the abstract.
- No dose, regimen, concentration or exposure figure anywhere in your output.
- End with a list of the sentences of the paper that you could not reach, and the exact access result of the page.
