# Second coder notes (15 PMIDs, 35 rows in TABLE_SECOND_CODER.tsv)

Rows per PMID and confidence in the coding (H high, M medium, L low). Rows include candidate cells I would not count.

| PMID | Rows | Confidence | Note |
|---|---|---|---|
| 38214769 | 3 | L | Abstract only (PMC returned no text). Direction of the endocannabinoid and CB1 changes not stated; 1-2 month window vs "after 2 months" onset. |
| 39374769 | 1 | L | No PMC id; abstract only. Age and spontaneous-seizure status of the animals not in the abstract. |
| 41841337 | 2 | H | Presymptomatic = before PN20, examined at PN19 (Methods 2.1). Branching, connexin and hemichannel values for the presymptomatic stage not found. |
| 34877936 | 1 | M | Onset given as day 8 in Results and as 10 +/- 2 days elsewhere; readout is bulk RNA, class nominal. |
| 32033960 | 4 | M | No numeric onset in the text I read; the apoptosis wave is said to coincide with spasm onset. All four rows coded N. |
| 30593850 | 1 | M | Abstract only; the pre-onset age of each subunit reduction not stated. |
| 26961412 | 3 | M | Gad67 stated as decreased in the abstract, P = 0.2817 in Results. Neuronal row is a tie (mixed). |
| 42424614 | 2 | H | Synapse number normal at P13-P17; first-seizure age not numeric. |
| 34826216 | 3 | H | GFAP pre-onset none; GS/Kir4.1 reported only in seizing mice. |
| 38348743 | 4 | M | Pathway directions taken from the abstract; sexes differ; onset about 3 months. |
| 21962519 | 2 | M | Measurement age not given numerically; own label "before the onset of seizures". |
| 41053028 | 4 | M | Onset age conflicts inside the paper (see below). |
| 42615842 | 2 | M | KCC2 row is a tie across regions; age of the pS6 panel not confirmed. |
| 26003087 | 1 | M | Cytokine mRNA from whole brain; class assignment ambiguous. |
| 35501379 | 2 | M | Mouse row coded Y (P2, measured at onset age); rat row coded N because the control is a Wistar strain. |

## Ambiguities in the rules and how I read them

1. **Readout class for cytokine, chemokine and pathway RNA (41053028, 26003087, 32033960, 38348743).** None of the six classes names them. I used `signalling` as the closest and flagged it in `uncertainty`. In 38348743 I also used `metabolic` (oxidative phosphorylation) and `astro` (gliosis) for pathway-level RNA statements.
2. **Bulk transcriptome (34877936).** Coded `neuronal`, altered-other, because the paper stresses ion-channel genes in hippocampal neurons; the readout is not a cell-type marker.
3. **Measurement at the onset age (35501379 mouse, P21 vs onset about P21).** Tier P1 needs measurement strictly earlier; I used P2 (the paper's own "before seizure onset" label) and recorded gap 0.
4. **Control type (35501379 rat).** I5 lists a wild-type littermate or a Cre-negative or floxed control. Wistar is a related strain, not a littermate; coded N.
5. **I1 through the spontaneous-spike-wave clause (Wag/Rij).** No named gene; I took the second I1 clause as satisfied.
6. **Pre-onset age when the paper gives a range (38214769 1-2 months; 26961412 6-8 weeks in the abstract).** I used the age the text names as nearest before onset where I could (6 weeks in 26961412) and left the gap blank where I could not (38214769).
7. **Apoptosis direction (32033960).** The direction rule defines deficit for cell number and survival. Apoptosis is an increase in a death marker; I coded altered-other and noted the alternative.
8. **Tie in the neuronal class (26961412, 42615842).** Coded `mixed` as the rules prescribe; the two components are named in the row.
9. **Conflicting onset inside one paper (41053028).** The Discussion says seizures are first detected more than two weeks after P14; Results say about 75% died before one week with generalized seizures before death. I coded the P7 NeuN cell with onset "about P28 or later" and gap 21 (lower bound) and flagged the conflict.
10. **Autonomy.** A where the readout cell type carries the deletion or the gene's primary expression per the paper; X where it is another cell type; U for bulk tissue.
11. **Verbatim sentences.** Quotes are copied from the text as returned by the PubMed Central connector, with superscript markup removed; two rows are marked as paraphrase or cut at an ellipsis.

## Routes used

- PubMed connector, article metadata for all 15 PMIDs (abstracts).
- PubMed Central full text for 13 papers (PMC ids resolved by the connector). **38214769**: the connector returned no full text ("PMC sent no full text"). **39374769** and **30593850**: no PMC id, coded at abstract depth.
- No WebFetch route and no PDF route were used. No route returned a challenge page or refusal; no `route-failed` rows were needed.
- I read the full-text results by keyword search inside the saved connector output, not paper end to end; the rows marked `body` rest on the Results, Methods or legend sentences I located this way. 38348743 pathway rows rest on the abstract.
