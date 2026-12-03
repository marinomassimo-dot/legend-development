# ADV-393 predictions, fixed 2026-12-03 BEFORE any catalogue page or API was opened

Written from memory and from the ADV-387/ADV-373/ADV-377 files only. Hypothesis level; not medical advice; no drug amount anywhere. Scored in the result file, failures first.

## Two explanations for "feasibility UNCONFIRMED", with observables

- **E1 (the arm is a catalogue problem).** Floxed Wwox is obtainable from a public repository, so the missing fact is only a lookup. Observable: at least one public repository page lists a Wwox conditional allele with an availability word such as "live", "cryo" or "available".
- **E2 (the arm is a lab-transfer problem).** The floxed line used in the slice platform exists only in the originating laboratory or in a repository as a targeted-ES-cell/KOMP tm1a/tm1c resource, so a class-selective arm needs a material-transfer agreement or a conversion step, not an order. Observable: no repository lists a Wwox floxed strain as a live or cryo mouse; only ES cells or an IMPC phenotyping line.
- Counterexample that would separate them: a JAX or MMRRC strain page for a Wwox flox allele with status "live" or "cryopreserved". If found, E1 holds for that page and E2 is wrong for that allele.

## Numeric predictions (probability the statement is true)

| # | Statement | p |
|---|---|---|
| 1 | At least one Wwox conditional (flox or tm1a/tm1c, i.e. Cre-convertible) allele is listed in MGI | 0.90 |
| 2 | JAX lists a Wwox floxed strain as orderable | 0.30 |
| 3 | MMRRC lists a Wwox strain or ES cell line | 0.60 |
| 4 | EMMA/IMPC lists a Wwox tm1a or tm1c line from KOMP | 0.70 |
| 5 | The floxed allele of the slice platform (Breton 2021, PMID 34634460) is identified in the paper by allele name or originating laboratory | 0.60 |
| 6 | The Syn-Cre (pan-neuronal) line of the platform is a JAX stock | 0.80 |
| 7 | Each of Emx1-Cre, Gad2-Cre, Pvalb-Cre, Sst-Cre, Vgat/Slc32a1-Cre, CaMKIIa-Cre, Nkx2.1-Cre has a JAX page that names a live or cryo status | 0.85 (all seven), 0.97 (each one) |
| 8 | Wwox sits on mouse chromosome 8 and no listed driver is within 20 cM of it, so linkage does not complicate the cross | 0.85 |
| 9 | At least one of the drivers has a documented off-target recombination note (non-class cells, early or ectopic expression) on its catalogue page or in the primary paper | 0.85 |
| 10 | The germline-null Wwox mouse is listed (JAX or MMRRC) | 0.50 |
| 11 | Neither a Wwox x Emx1-Cre nor a Wwox x Gad2-Cre cross is published as a cortical-slice burst study (not found after strings, PubMed, 2026-12-03) | 0.85 |

## Breeding arithmetic prediction (stated before computing)

Standard Mendelian fractions, unlinked loci, no sex limitation. Two generations from a heterozygous-flox stock to the experimental animal for a Cre-hemizygous driver crossed once: flox/flox x flox/+;Cre gives 25 percent flox/flox;Cre (experimental), 25 percent flox/flox (Cre-negative control), 25 percent flox/+;Cre (heterozygote-class arm), 25 percent flox/+. Expect about 1 experimental pup per 4. Expect per-arm-and-class animal needs from ADV-377 stage 1 (38 to 75 animals) to translate into 150 to 300 pups born per class-selective arm if the arm uses the 1.75 slices per animal yield. Time: about 3 to 4 months from first cross to first P13 to P17 slice (gestation 3 weeks, F1 maturity 8 to 10 weeks, F2 gestation and 13 to 17 days).

## What the arm would and would not discriminate (stated before reading anything)

- Would: whether Emx1-class or Gad2-class (pan-GABAergic) Wwox loss alone reaches the pan-neuronal burst incidence (ADV-387 O-PYR, O-INT, O-MIX), with the animal as the unit.
- Would NOT: which subunit carries the bursts; whether the effect is cell-autonomous (a circuit effect from a deleted class is not separated from a cell-intrinsic one); the PV versus SST split (needs two more arms); whether non-recombined cells outside the driver domain (thalamic, midbrain, Emx1-negative excitatory cells; astrocytes in the Emx1 lineage) contribute; the in vivo spike-wave phenotype at P14-21 unless EEG is added.
- Falsifier of the plan itself: a single class-selective arm in which recombination of the floxed allele in the target class is below the level needed to be sure the null class is Wwox-deleted (no recombination check without a protein or transcript read in that class).
