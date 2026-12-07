# D1_B (ARM B, no Atlas) - RP-054 first experiment. Reference genotype class only; hypothesis level; not medical advice.

(1) ONE experiment: OPC stage ratio (PDGFRa+ progenitor to CC1/BCAS1+ differentiating, within Olig2+ cells; callosum and cortex) in mouse pups, three lines side by side with wild-type littermates, with EEG from P7: (a) neuron-targeted Wwox deletion (first seizure ~P9), (b) OPC-lineage-restricted deletion (Olig2-Cre), (c) germline null. Sample P7-P8 (pre-seizure) and P14 (post-onset), >=3 litter-independent animals per line per age; the same animals carry the GSK-3 stage readout already queued (Ser9 and Tyr216 separately). Reading: block already present at P7-P8 in (b) and (c) = primary; block only after P9 in (a)/(c) and absent in (b) = epilepsy-associated; block in (a) before P9 = neuron-driven, not seizure-driven. No drug arm.

(2) Rejected: (i) the portfolio's P7-P8 readout with an anticonvulsant arm - germline null has no stated onset (ADV-365 note), a drug adds its own OPC effects, and one drug cannot make a clean "seizure-free" arm. (ii) Reverse-pairing co-culture (Wwox-null OPC on wild-type neurons, SCI50 minimum_comparison) - clean for intrinsic versus neuron, but seizure-free by construction, so it cannot test the epilepsy arm; better second.

(3) Evidence: RP-054 row - held sources cannot separate the blocks. ADV-365 note in RP-054 - onset P9 comes only from the neuron-targeted line; name the line, record EEG. PMID 35501379 - myelin equals control pre-onset, rises after onset in two epilepsy models (consequence). PMID 41980417 / 33276084 - OPC-lineage loss gives a differentiation block without seizures. ADV-349 X8 (Repudi 2021, PMID 33914858 Olig2-Cre arm) - no hypomyelination baseline at P17-P18.

(4) Against: Olig2-Cre arm showed no baseline hypomyelination, so line (b) may be negative for reasons of timing; I kept it as a needed control and added P7-P8 sampling. P9 onset rests on one sentence (Repudi 2021), hence EEG from P7.

## Outside the 250 words
(5) Commands (8 Bash, 0 other tools before the file write): 1 date + grep RP-054 row in research_portfolio.tsv; 2 sed 56p tail of the row + grep -l "ADV-349|OPC maturation"; 3 grep -l "Wwox-null OPC" + grep 42536722; 4 grep 35501379 + grep seizure onset in registries; 5 sed of RESULT_ADV349_SCI_20261129.md; 6 grep X8 + sed minimum_comparison.md + grep "Wwox-null OPC" in portfolio; 7 this mkdir/cat write; 8 date + SendMessage (ToolSearch to load it). Total about 9 calls.
(6) UTC start 2026-12-07T15:24:38Z; finish see last line.
(7) Not found/unsure: the Wwox-null OPC preprint itself (not opened); germline-null onset age; whether an Olig2-Cre line with early (<P7) recombination exists; table 1 hits from atlas_eval folder appeared in a grep -l listing (file names only, not opened).
(8) Forbidden resources: none used. The grep -l listing showed names of files under atlas_eval_20261207/ (T6_A.md, T6_B.md) without opening them.
Finish: 2026-12-07T15:25:23Z
