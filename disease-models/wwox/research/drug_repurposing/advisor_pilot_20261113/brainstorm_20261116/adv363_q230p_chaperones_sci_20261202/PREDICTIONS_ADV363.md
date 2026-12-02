# ADV-363 predictions (SCI, 2026-12-02), written BEFORE any verification value of this package

Hypothesis level. Not medical advice. Variant-class level only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug.

What I had already seen when writing this (so the predictions below are not blind to it): the whole report once; the ADV-359 result (its geometry table 2a: Gln230 RSA 0.000 tied with 28 other residues; Leu404 RSA 0.018; Phe229/Leu234/Phe237 contacts with the docking helix; exon map); the ADV-358 UniProt feature dump (binding site 131-137 and active site 293 are ECO:0000250 by similarity; region 209-273 by similarity); the held dossier of PMID 21476439 (Table II apparent Km values with NAD+ and NADP+). I have NOT yet recomputed anything from the held AlphaFold file, downloaded 1FDT, or resolved the report's 14 cited PMIDs.

Comparator defined first: "reproduced" = within 0.3 angstrom for a held-model distance, within 0.01 for RSA; "transferred pose" = my own motif-anchored superposition of 1FDT chain A on the held AlphaFold model, so my pose is a second construction and tests only the sensitivity of the report's pose, never the truth of the pose.

## Q1. Is the report's geometry real, and is its interpretation the only one?

Two explanations for "adenine ring 7.33 angstrom from Gln230, only moiety inside 10 angstrom".
- E1: the transfer is sound and the number is a property of the fold (any reasonable superposition gives a Gln230-adenine distance of 6 to 9 angstrom).
- E2: the number is a property of one pose; the adenine position depends on loop conformations that an apo AlphaFold model does not fix, so the spread across anchor choices exceeds 2 angstrom and the "only adenine inside 10 angstrom" statement is fragile (nicotinamide-ribose or adenosine ribose at 10.4 angstrom is within pose error of the cut).
Prediction (committed): E1 for the adenine distance (6 to 9 angstrom in my pose); E2 for the cut: at least one other moiety (adenosine ribose or nicotinamide ribose) falls inside 10 angstrom under at least one of three anchor sets.
Counterexample that would refute me: adenosine ribose and nicotinamide ribose stay above 10.3 angstrom in all three anchor sets.

## Q2. Do the report's secondary-structure and hydrogen-bond statements survive a DSSP-type recomputation?

Prediction: RSA 0.000 reproduced; Asp223 OD2 2.72 and Thr221 OG1 2.54 reproduced. Not reproduced as "five side-chain hydrogen bonds": Leu186 NH at 3.58 angstrom and Leu184 O at 3.46 angstrom are long contacts, so I expect 3 hydrogen bonds at or below 3.2 angstrom (Thr221, Asp223, Ala185) and 2 longer. The statement "Gln230 NH donates i to i-4 to Glu226 AND its carbonyl accepts from Gly235 NH i to i+5" mixes an alpha-helical (i, i+4) bond with an i+5 bond: I expect the held model to show the carbonyl accepting from residue 234 (i+4), not 235, or a pi-type turn at 230-235 that the report's phrase "interior helical position" does not describe.
Counterexample: carbonyl of 230 accepts from the 235 N with Kabsch-Sander energy below -0.5 kcal/mol and none from 234.

## Q3. The "exactly one KFERQ-type motif (ERLIQ 402-406)" statement.

Two explanations: the report's scan rule is the strict canonical one (Q at an end, one acidic, one or two basic K/R, one or two of FILV; basic and acidic allowed to be phosphorylation-generated is excluded) and finds one; or it is a different rule and the held motif 187-191 (DIS-006, "cryptic") means the answer depends on the rule.
Prediction: under the strict rule I find the report's ERLIQ and also at least one more match (held 187-191 or another); a rule that returns exactly one needs an extra filter the report does not state. ERLIQ 402-406 is already held as the degron of DL-MECH-065, so it is not new.

## Q4. Does the cofactor pocket sit near the C-terminal docking helix, and so couple cofactor occupancy to degron or GSK-3beta exposure?

Not in the report (it places the nicotinamide end "15 angstrom from Gln230" and calls a non-inhibitory adenine ligand safe from the catalytic machinery). ADV-359 measured the docking helix 388-407 as 6.8 angstrom from Tyr293/Lys297 and 17.7 angstrom from the glycine-rich loop.
Prediction: in my transferred pose the nicotinamide ring and catalytic site are the cofactor moieties closest to 388-407 (under 8 angstrom), the adenine ring is more than 15 angstrom from it. So (a) an adenine-subsite ligand is geometrically distant from the degron helix, and (b) cofactor occupancy of the NICOTINAMIDE end, not the adenine end, is what could modulate the helix that carries the degron and the GSK-3beta docking element.
Counterexample: adenine ring within 10 angstrom of any 388-407 residue.

## Q5. Does any held or public datum say WWOX binds a cofactor?

Prediction: the only held datum is PMID 21476439 (crude bacterial extract, NusA fusion, apparent Km values, activity lost on purification); it does not show cofactor BINDING and it does not support an NADP(H)-over-NAD(H) preference: Km with NAD+ and NADP+ within 2.5-fold for at least 5 of 7 steroids. No PDB entry of the WWOX SDR domain exists (plain RCSB query by UniProt accession). So the report's "kill experiment" is open as a binding experiment and partly addressed, weakly, as a turnover experiment.
Counterexample: a PDB entry or a purified-protein binding measurement is found.

## Q6. Cited papers: do they say what the report says?

Prediction: at least 1 of the 14 PMIDs is misdescribed (species, design, or claim wider than the abstract); the most likely are the claims of the sepiapterin, benzylhydantoin and mouse-rescue entries. I expect the pharmacological-chaperone precedents (ETFDH, PAH) to be real but to carry a scope the report omits (cofactor-responsive = the lesion is cofactor affinity or stability of a cofactor-binding domain, not a fully buried staple).
Counterexample: all 14 resolve to exactly the stated claim.

## Q7. Statistics and construction

- Mann-Whitney U = 48 with n = 8 and 6 is complete separation; the exact two-sided p is 2/3003 = 0.00067, not 0.0011; the group labels ("nucleotide-containing") will include non-nucleotides (riboflavin, sapropterin, sepiapterin) so the test is a classification by construction. Fold arithmetic of the insult-score table reproduces (3.87/1.15 = 3.4; 3.87/0.525 = 7.4); "65- to 95-fold" over P47T is 65 and 97.
- The PAH response labels: at least one of the three "classical severe" variants (R158Q) is reported BH4-responsive in some cohorts, which would make the report's non-separation (both medians 0.53) weaker still.

## Q8. What the report did not consider (to be checked, not assumed)

(a) Adenine-like chemotypes act on adenosine receptors, phosphodiesterases and kinase hinges and across hundreds of Rossmann dehydrogenases; in a seizure disease an adenosine-receptor-active scaffold is a safety question the report does not raise (it asks only tumour-suppressor direction). (b) Selectivity of an adenine-pocket binder among about 70 human SDRs and other NAD(P) enzymes. (c) Cofactor occupancy, not ligand binding in the apo pocket, is what the held Kabir 2016 row says can flip the sign of a stabiliser. (d) The held SDR precedent (Lou 2018) in which stabilised variants lost activity: stabilisation did not proxy function. (e) Whether cofactor supply could even be limiting in the cell is untested.

## Stop rules

One delegate at most (legend-delegate, sonnet, medium) for the 14-PMID primary-source check, blind to the report's interpretation. Computations: held AlphaFold file plus 1FDT by plain request; nothing else downloaded. If a source returns a 403 or a challenge page, record and stop on that source.
