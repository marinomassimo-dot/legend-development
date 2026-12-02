# D2 brief (legend-delegate, sonnet, effort medium): blind recomputation of two sentences

You are a blind reader. Two sentences follow, each with the sources it cites. Do NOT open any other file of the LEGEND
repository than the single input file named in D2-S10, and do not search the repository for the notebook's own results,
scripts or outputs (they are the conclusions you must re-derive without seeing). Public data only by plain request with a
generic client name (no e-mail, no account). Python with numpy only if you need code (check what is installed; Biopython
is not installed; write small parsers yourself). Keep scripts in your own working directory
`$CLAUDE_JOB_DIR/tmp/d2work/` (create it), run them with `python3 -I script.py args`, and copy the scripts you used into
the output folder named at the end. Not medical advice; no dose or exposure figure. A 403 or challenge page is a result:
record it and do not work around it. Label each part REPRODUCED / DIFFERENT NUMBER / NOT REPRODUCED / NOT TESTABLE with
read depth, species and replicate unit beside each number.

## D2-S1 (structure)
"In the WWOX structural model, the helix carrying Gln230 packs the GSK-3beta-docking helix (WWOX residues 388-407, in exon 9),
with contacts from Phe229, Leu234 and Phe237; Gly137 does not contact it."
Sources: UniProt Q9NZC7 (human WWOX, 414 aa; sequence and the AlphaFold link), the AlphaFold DB model for Q9NZC7 (use the
current file by plain request from alphafold.ebi.ac.uk and record the file name and model version), Ensembl REST or NCBI for
exon structure of the canonical (MANE Select) transcript.
Do: (a) from the transcript, say which exon encodes residues 388-407 and give the exon boundary residues (the amino acid
at which each exon begins and ends), with the transcript id; (b) in the AlphaFold model, report the mean pLDDT of 388-407
and of 225-240; (c) compute, for heavy atoms, the minimum distance between each residue 225-240 and the segment 388-407 (side-chain
atoms and all atoms, separately), list every pair with a distance <= 4.5 A and <= 5.0 A (residue names and numbers),
and state whether Phe229, Leu234 and Phe237 are in contact at each cutoff; (d) the same for Gly137 (all atoms; Gly has no side chain)
and for residues 130-140; (e) say, before labelling, which residues of 225-240 are NOT in contact at 4.5 A. Label the
sentence's clauses separately (packs; the three named residues; Gly137 does not; exon 9). State clearly that a predicted
model is not an experimental structure and what the pLDDT implies for confidence.

## D2-S10 (recomputation)
"For the held WWOX-deficiency signature S1 (list of genes up and genes down in 4 knockout versus 2 wild-type human hESC-derived
cerebral organoid libraries, GSE156243, bulk RNA-seq), the statistic T on the shared mean-shift vector of the CellGemma
HepG2 decoder is +0.036 and on the Tahoe decoder is +0.005, and every one of the four primary decoders (hepg2, k562, tahoe, l1000)
gives |T| < 0.10."
Definition of T (given, do not change): for a decoder with a vector of mean shifts per gene symbol, take the universe U =
genes with a numeric, exactly non-zero value; rank them (ascending value, midrank for ties) and divide each rank by |U|, giving a percentile;
T = (mean percentile of the S1 up-genes in U) minus (mean percentile of the S1 down-genes in U). T > 0 means the up-genes sit at the upper end of the shift.
Inputs: the decoder files are the vendor files `decoders/<name>/mean_delta_global.json` of the Hugging Face repository
`google/cellgemma-e4b` (fetch the four named hepg2, k562, tahoe, l1000 by plain request, one request each, record sha256 and HTTP status; work out the file structure yourself).
The S1 lists are in the single repository file
`/home/desktop/legend-development/.claude/worktrees/sci-adv366-verify-20261202/disease-models/wwox/research/drug_repurposing/gse156243/derived/query_sets.json`
(open only this file; inspect its structure, identify the set named S1 and its up and down lists; if the names are ambiguous, say which keys you used).
Report for each of the four decoders: |U|, the number of S1 up and S1 down genes found in U, T to three decimals. Say whether
each value is within 0.01 of the sentence's value (for hepg2 and tahoe) and whether every |T| < 0.10. Also report, as a robustness
line, T when the universe is the full decoder gene list including zeros (ties at zero take the midrank).

Write ONE markdown file `TABLE_D2_ADV366_AS_DELIVERED.md` and the scripts into
/home/desktop/legend-development/.claude/worktrees/sci-adv366-verify-20261202/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv366_blind_verification_sci_20261202/d2_scripts/
(create the folder). End with a count per label and the list of sources you could not open.
