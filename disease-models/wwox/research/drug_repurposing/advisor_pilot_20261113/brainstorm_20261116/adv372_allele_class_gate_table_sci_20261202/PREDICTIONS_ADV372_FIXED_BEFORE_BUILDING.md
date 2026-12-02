# ADV-372 predictions, fixed before any cell of the table was filled (SCI, 2026-12-02)

Hypothesis level. Not medical advice. No dose, regimen or exposure figure of any drug. No individual-level detail.

What I had read when this was written: the ADV-372 assignment, ADV-365 (synthesis, sections 1 to 4) and the first column titles of the portfolio rows. I had NOT yet opened the cells of RP-015, 024, 026, 037, 054, 057, 058, 059 nor any compound dossier.

## Cell vocabulary (fixed now)
- OBTAINED: a held file reports a measurement in that allele class or in that animal line, with locator and printed unit.
- TRANSFERRED: no measurement in that class or line, but a held line applies, or the row's logic requires, the evidence there; the transfer step is named (species, region, age, protein, allele class).
- ABSENT: no held evidence and no held line that applies the row to that class. A blank is allowed and is a result.
- N/A: the class has no target for the row (e.g. a stop-codon lever for a missense allele).

Transfer count of a row = number of TRANSFERRED cells among its six columns (four allele classes, germline null model, neuron-specific model). Ties are reported as ties.

## Prediction 1 (two explanations, one observable each)
The two rows with the most transfers will be **RP-024 and RP-054**.
- Explanation A: both rest on evidence from preparations outside the allele-class columns, in several steps at once (RP-024: pore-blocker and age data from other species, regions and receptor preparations onto a neuron-specific slice platform; RP-054: OPC-stage and GSK-3 sign data from rat culture and a different line, onset from one line carried to another). Observable: each has at least three TRANSFERRED cells and at most one OBTAINED cell among the four allele classes.
- Explanation B (rival): the rows with the most transfers will be **RP-057 and RP-058**, because every Q230P and G137E cell in them can only be filled from other proteins' precedents (SDR missense, docking helix), so all allele cells are transfers. Observable: RP-057 or RP-058 shows four or more TRANSFERRED cells and outranks RP-054.
- Counterexample that would refute my choice: RP-057 or RP-058 outranking RP-024 or RP-054, or RP-054 having fewer than two TRANSFERRED cells.

## Prediction 2
No row has an OBTAINED cell in the Q230P or G137E class except the RP-015 / RP-057 / RP-058 group, and in that group the only OBTAINED allele-class datum is the one soluble-lysate endpoint for Q230P (transcript normal, protein not detected, patient fibroblasts) and nothing for G137E.
Counterexample: any held animal or drug result in a Q230P- or G137E-expressing preparation.

## Prediction 3
The class-independent strategies (direction does not change with the P1 outcome) will be few: only rows that act downstream of network excitability in any genotype (the NMDAR slice arms and antiseizure comparators), not rows that act on the WWOX protein, its clearance, its docking or its transcript.
Counterexample: a GSK-3 or sterol row whose held evidence includes a preparation with residual WWOX protein.
