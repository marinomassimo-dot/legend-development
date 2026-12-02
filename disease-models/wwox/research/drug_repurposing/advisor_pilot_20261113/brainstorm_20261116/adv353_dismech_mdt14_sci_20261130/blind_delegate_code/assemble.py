D='/home/desktop/.claude/jobs/0de3676c/tmp/blind353/'
bulk=[l for l in open(D+'bulk_out.txt') if l.startswith('| ')]
nuc=[l for l in open(D+'nuc_out.txt') if l.startswith('| ')]
out=f"""# BLIND_REPORT (independent recompute; no repository analysis files read)

Code: scripts/bulk.py, scripts/nuc.py (numpy only; raw outputs bulk_out.txt, nuc_out.txt).

## Task A: bulk, KO minus control, mean log2(x+1)

Method: mouse transcript TPM summed to gene via `gene_symbol:` in the Ensembl r92 cdna FASTA header (exact versioned-ID match for all 111,083 rows, 0 unmapped, every column sums to 1e6). Organoid: counts to CPM (column total over all 35,337 genes), human upper-case symbols, no duplicate names. Permutation: exhaustive enumeration of all C(n,k) label reassignments within each contrast (observed arrangement included); count of those with |diff| >= |observed|, shown as count/total. Floors: 1 for unequal arms, 2 for 2 vs 2 (mirror pairs). Arms from headers: cortex CRTX_S_Ctrl_1-4 vs CRTX_S_KO_1-3 (GSE158682); hippocampus (GSE158681) model S = S_Ctrl_1-2 vs S_KO_1-3, model N = N_Ctrl_1-2 vs N_KO_1-2, model KO/WT = WT_1-3 vs KO_1-2; organoid (GSE156243, human) cwt1-2 vs cko1-4. Mean columns are arithmetic means of raw TPM/CPM (control, KO).

| contrast | gene | n ctrl/KO | mean ctrl | mean KO | diff log2 | perms >= observed |
|---|---|---|---|---|---|---|
{''.join(bulk)}
## Task B: nuclei (GSE158684, one pool per arm, descriptive only)

### Class rule (declared before the numbers; none of the nine genes is a marker)
Per nucleus, log1p(count/total*1e4). Marker sets: glutamatergic Slc17a7 Slc17a6 Neurod6 Satb2 Prox1; inhibitory Gad1 Gad2 Slc32a1; astrocyte Aqp4 Gja1 Aldh1l1 Agt Slc4a4; OPC Pdgfra Cspg4 Vcan; committed/newly formed OL (COP/NFOL) Bcas1 Enpp6 Bmp4 Tcf7l2; mature OL Mog Mobp Mag Opalin Mbp Plp1; microglia C1qa Csf1r Cx3cr1 P2ry12 Hexb. A set is eligible if at least 2 of its markers have count>0; the nucleus takes the eligible set with the highest fraction of its markers detected; ties (ctrl 91, KO 76 nuclei) go to the higher mean log1p of the set. A glutamatergic winner is dentate granule if Prox1 count>0, else excitatory. No eligible set = unassigned. No clustering, doublet or ambient-RNA removal.

Cells: detection fraction / mean log1p(CP10k). Gene order: Cyp46a1, Nr1h2, Nr1h3, Apoe, Abca1, Abcg1, Ldlr, Srebf2, Myrf. Extra: median UMI; fraction of nuclei eligible for more than one class; fraction with Wwox detected.

| class | arm | n nuclei | Cyp46a1 | Nr1h2 | Nr1h3 | Apoe | Abca1 | Abcg1 | Ldlr | Srebf2 | Myrf | extra |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
{''.join(nuc)}
## Did not map / looked wrong
- Mouse: nothing failed to map (0 of 111,083 transcripts unmapped; all nine genes found with 2-18 transcripts each). The hippocampus table holds three models; "KO/WT" is the third, unprefixed one.
- Hippo S: S_KO_2 is low for several genes (Cyp46a1 28, Nr1h2 31, Srebf2 48 TPM); S_KO_3 high for Abca1 (13.6). With 2 vs 3 animals the permutation floor is 1/10.
- Hippo N: 2 vs 2, so counts cannot go below 2/6.
- Cortex Wwox TPM only modestly lower in KO (control 8-27, KO 4-9); hippocampal Wwox clearly lower in all KO arms (0.06-0.75 vs 3.3-4.3). Sanity check only.
- Organoid WWOX CPM is not lower in KO (KO 11.9-16.5, control 9.6-10.1). Library sizes 30.0M-41.2M. Apoe values low and variable (23-122 CPM).
- Nuclei: arm composition differs strongly (mature OL 695 ctrl vs 140 KO; OPC 127 vs 241; unassigned 696 vs 955); Wwox detected in 32% of ctrl vs 5% of KO nuclei. Many nuclei are eligible for more than one class (ctrl 31%, KO 16%), consistent with ambient RNA; Apoe is detected in 55-72% of all nuclei and in every class. Small classes (COP/NFOL KO 59) give coarse fractions. Both arms share an identical 31,053-gene feature list; each symbol occurs once.
"""
open(D+'BLIND_REPORT.md','w').write(out)
print(len(bulk),len(nuc))
