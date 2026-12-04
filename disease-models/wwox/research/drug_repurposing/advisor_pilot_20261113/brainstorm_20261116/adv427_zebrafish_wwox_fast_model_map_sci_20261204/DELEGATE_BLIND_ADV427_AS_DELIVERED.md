# Blind read of ADV-427 (map versus source lines S1 to S11)

Only the map and the source-line file were read. Nothing about treatment is written here. Map sections are written s0 to s7, and map rows by their ids (A1 to A5).

## 1. Statement check

Verdicts are MATCH, MISMATCH or CANNOT. Source words are quoted for every MISMATCH.

| # | Statement (short) | Cited | Verdict and note |
|---|---|---|---|
| 1 | A1: one translation-blocking MO plus siRNA; mismatch and standard-MO controls; pet-shop wild-type embryos, one-cell injection | S1a | MATCH |
| 2 | A1 readouts 24 to 48 hpf | S1b, S1c | MATCH |
| 3 | A1 Ca2+ imaging "at 30 hpf" | S1 | CANNOT. S1b gives no time point, and S1d says "no time course". |
| 4 | Eggs injected: 2,460 / 2,590 / 770 | S1a | MATCH |
| 5 | Pericardial oedema 56 % (MO), 62 % (siRNA) | S1b | MATCH |
| 6 | Small eyes, shorter body, twisted backbone | S1b | MATCH |
| 7 | "abnormal bone" | S1, S3c | CANNOT under the cited ids. Bone is in S4a only ("impaired bone development"), and S3c has no bone record. |
| 8 | Ca2+ altered "after oedema formed"; "one representative image" | S1 | CANNOT. S1b says Ca2+ was high at the oedema/yolk boundary. Neither the sequence nor the number of images is in the lines. |
| 9 | Ca2+ result unquantified | S1d | MATCH |
| 10 | Brain and neural activity not examined | S1d | MATCH |
| 11 | Morphant death within one week | S1b | MATCH |
| 12 | "Knockdown, so genetic compensation does not apply" | none | CANNOT. This is the map's inference. No line says it. |
| 13 | No second non-overlapping MO; no protein check | S1f | MATCH |
| 14 | A2 uses the same MO sequence as A1 | S2c | MATCH |
| 15 | wwox is one of 39 candidate genes | S2a, S2c | MATCH. wwox is in the riboprobe and MO lists, so membership is inferred from S2c. |
| 16 | A2 larvae at 5 dpf | S2d | MATCH |
| 17 | "most" genes expressed in brain; wwox panel not read | S2b | MATCH |
| 18 | Hyperactivity only in slc25a22a/b morphants, "not in other morphants" | S2b | MATCH |
| 19 | Exposure called "sub-threshold" | S2b | CANNOT. The line says only "when exposed to [concentration omitted] PTZ". |
| 20 | wwox is "among the other morphants" with no hyperactivity | S2b, S2c | CANNOT. S2b does not say that wwox was behaviourally tested. The wwox MO is only listed in the methods. |
| 21 | Supplement not acquired; the two failed routes | S2g | MATCH |
| 22 | Four sa alleles: two stop_gained, two splice_donor | S3b | MATCH |
| 23 | All four sa alleles are "point" alleles | S3b | CANNOT. Only sa38145 is called a point mutation. |
| 24 | Three transgene-insertion records | S3b | MATCH |
| 25 | hasPhenotype and hasDisease false for the alleles | S3b | MATCH |
| 26 | Four phenotype records, all from A1 | S3c | MATCH |
| 27 | Both reviews list A1 as the only fish model | S4a, S4b | CANNOT. S4a shows one zebrafish row. S4b says only that "wwox knock-down models ... were only used to study Ca2+ dynamics". It does not say A1 is the only fish model. |
| 28 | S4b quoted wording | S4b | MATCH |
| 29 | A5: 40 (abstract) or 37 (discussion) lines | S5a, S5b | MATCH |
| 30 | wwox, Wwox, WWOX occur 0 times in the Griffin full text | S5d | MATCH |
| 31 | 8 lines with unprovoked electrographic seizures, the 8 genes listed | S5a | MATCH |
| 32 | LFP in about 3,300 larvae | S5a | MATCH |
| 33 | Early death in 4 lines (aldh7a1, depdc5, scn8aa, strada; survival to 8 to 10 dpf) | S5 | CANNOT. No S5 line mentions survival, these genes or these ages. |
| 34 | "siblings and blind genotyping stated in S5" | S5 | MISMATCH. S5c says only "at least three independent clutches of larvae for each line; a minimum of 75 larvae was...". Siblings and blinding appear in no S5 line. |
| 35 | Zebrafish has "the single ortholog" | S3a | CANNOT. S3a says only "Orthologous to human WWOX". |
| 36 | No wwox paralogue named in any source read | all | MATCH within the lines supplied. |
| 37 | Compensation after nonsense alleles is "a known risk" for the two stop_gained alleles | S10a, S10b | MISMATCH. S10a: "profound differences between the phenotypes caused by genetic mutations and those caused by gene knockdowns". S10b: organisms "may also respond to mutations by transcriptional adaptation". Neither names nonsense alleles, and the second is hedged. |
| 38 | Identifier strings found in 0 files | S2 header | MATCH. The map in s0 lists five directories. The S2 header lists three. |
| 39 | s0: 180 hits in about 50 files; PubMed 2 records; Alliance zero; query-log lines | none | CANNOT. No source line carries these. |
| 40 | Locomotion and LFP agreed "for the majority" of 13 antiseizure drugs | S6a | MISMATCH. S6a says "12 out of 13 antiepileptic drugs (AEDs) suppressed ..." about "a previous study", and "For the majority of AEDs we obtained the same response". The 13 belongs to the earlier study, and no denominator is given for "majority". |
| 41 | S6a warns that less movement can be sedation or toxicity | S6a | MATCH |
| 42 | scn1lab mutant: "seven other antiepileptic drugs have no effect" | S6b | MATCH. The line does not name scn1lab. |
| 43 | In slc25a22a mutants 1 of 9 drugs restored maximum swimming velocity, partly | S2e | MISMATCH. S2e: "VPA treatment restored the maximum swimming velocity ... However, the other ASMs did not restore the overall distance moved". The others are reported on a different measure (distance), not on velocity. |
| 44 | n per arm 16 to 43 larvae | S2e | MATCH |
| 45 | 8 of 37 to 40 lines had seizures, "so about four in five did not" | S5a, S5b | MATCH. 78 to 80 %. |
| 46 | 20 mutant lines, 10 genes, two lines per gene | S7c | MATCH. The 10 genes is derived. |
| 47 | More than 7,500 larvae; 24 parameters | S7c | MATCH |
| 48 | chd8 has decreased daytime sleep | S7c | MATCH |
| 49 | Rest/wake at 6 dpf | S7c | MATCH |
| 50 | No wwox/vertebrate sleep datum; fly data are the only sleep data | S11b | MATCH |
| 51 | Circadian: one hit, title only | S7d | MATCH |
| 52 | OL imaging "reproduced across independent laboratories for the activity dependence of sheath number (S8b, S8c, S8d, S8f)" | S8b to S8f | MISMATCH. S8b and S8c fit sheath number and activity. S8d is OPC migration (gria4a), and S8f is "myelin sheath elongation" with mGluR5. No line says "independent laboratories". |
| 53 | gria4a mutant: abnormal OPC migration, cell-autonomous | S8d | MATCH. "AMPAR subunit" is background. |
| 54 | Glutamate-signalling manipulations change OL-lineage counts | S8e | MATCH, loosely. The manipulation is iGluSnFR expression. |
| 55 | "no AMPAR antagonist effect on fish OL counts found" | S9c | CANNOT. The recorded queries concern seizure and perampanel. None searches OL counts with an AMPAR antagonist, so the negative has no recorded search. |
| 56 | Diaz Verdugo: "whole-brain" imaging | S9b | CANNOT. The line says only "neural and glial activity". |
| 57 | Perampanel PTZ study reads learning, not network activity | S9a | MATCH |
| 58 | Query counts 1 and 2 records | S9c | MATCH |
| 59 | Mutant and knockdown phenotypes differ at many loci | S10a | MATCH |
| 60 | "transcriptional adaptation is documented" | S10b | MISMATCH. The line says "Previous work has suggested that organisms may also respond to mutations by transcriptional adaptation". |
| 61 | Rank 2: juvenile mice lacking WWOX in neurons, P13 to P17 | S11a | MATCH |
| 62 | s3 rank 2: "an available fish allele" | S3b | CANNOT. A3 itself says stock availability is UNCONFIRMED. |
| 63 | Rank 3: P6, P12, P17 | S11a | MATCH |
| 64 | Myelin Stage 1: healthy P8 pups | S11a | MATCH |
| 65 | Replacement: P5 to P30, birth injection | S11a | MATCH |
| 66 | P6 tally: 1 + 1 + 3 + 1 = 6; 5 of 6 | s3 | MATCH (internal arithmetic) |
| 67 | NO-GO: "sleep row stays DL-MECH-013 (fly data and one human locus)" | S11b | CANNOT. S11b supports the two Drosophila datasets. "DL-MECH-013" and "one human locus" are not in the lines. |
| 68 | "the five briefs" | S11a | MATCH. S11a lists five questions. |
| 69 | s6: Europe PMC 115 hits and 72 hits | none | CANNOT |
| 70 | s6: PubMed 2,319 records | none | CANNOT |
| 71 | s6: the perampanel record has an "adult" learning readout | S9a | CANNOT. S9a gives a T-maze and no age. |
| 72 | s6: Griffin is "the largest fish epilepsy-gene resource" | S5 | CANNOT |
| 73 | s6: 0 occurrences of wwox in 34083748 | S5d | MATCH |
| 74 | s7: A1 in situ heart-dominant, weak optic nerve | S1c | MATCH |
| 75 | s7: Weinschutz line-agreement and the Griffin 40-versus-37 count not reconciled | S7c, S5 | MATCH |

## 2. Pairing table (s3): cells whose reason does not follow

- Rank 2, "cannot stand" column. The cell says "an available fish allele is germline". A3 says availability is UNCONFIRMED. For the reason to follow, the cell would have to say "a fish allele, if one exists or is made, is germline".
- Rank 2, same cell. "A2 reports no hyperactivity for a morphant" follows only if wwox was behaviourally tested in A2. S2b does not say so (row 20).
- Rank 3, "cannot stand" column. The reason "no fish source shows seizure onset for wwox" follows. "Systemic effects of an oedema phenotype" is an A1 morphant observation. It would have to be reproduced in a germline mutant to apply.
- Myelin Stage 1, "assay" column. The row says "tests the same variable" and cites S8a to S8f. None of those lines uses an AMPAR antagonist (S8f is mGluR5). s2 admits that no such assay was found. The "closest pairing" label follows only if the assay is first built. This is the same situation as the Rank 2 assay, which is marked "to be built".
- Myelin Stage 1, "cannot stand" column. The reasons are spinal cord versus cortex (marked background), delivery, and markers. The age mapping of larva versus P8 pup, flagged UNCONFIRMED in ranks 2 and 3, is omitted. For the reason set to be complete, it would have to be added.
- Replacement, "cannot stand" column. "Vector class" is not in the S11a line, which is cut ("..."). "Transient" for A1 mRNA is background. The conclusion "cannot stand" still follows from "P5 to P30 in null pups injected at birth".
- Sleep gap, row header. The table header says "Programme question (S11a)". The sleep question comes from S11b, not from S11a's list of five questions.
- Sleep gap, "stands best of all rows". "Diurnal larva" and "without seizures or medication" are not marked as background and are not sourced. The only viability evidence is A1, where morphants die within one week. The row's own limit says an early lethal line cannot be tracked. So "stands best" is conditional on a viable germline line, and the map gives no source that one exists. For the ranking to follow, the map would have to state that condition at the ranking itself or rank the row "stands if viable".

## 3. What a partner would misread (s1, s4, s5)

s1:
- "2,460 / 2,590 / 770 eggs" are eggs injected. They are not the number of embryos scored for the 56 % and 62 % penetrance. A partner could read them as the denominators.
- Row A5 puts "wwox is not among the lines" in the allele/reagent column, and the "Survival" column holds a list of early-death genes. Rows A1 to A4 follow a different column pattern. The 4-line early-death list has no source (row 33).
- A2 "same morpholino" could be read as a replication of the A1 conditions. The doses are omitted, and the concentration, the PTZ level and the wwox panel are not read.
- "Sub-threshold chemoconvulsant" and "single ortholog" are stated as facts. They do not follow from the lines (rows 19 and 35).

s4:
- Step 5 says "readouts in order of cost", while the same section says "no prices and no timing". Nothing in the sources gives an order of cost.
- The closing line "Everything is a larval, germline, whole-animal readout" conflicts with step 3 (a morpholino arm) and with A2 (a morphant).
- "If none, a knock-out must be generated" and "two alleles" together imply two new lines if no stock exists. The map gives no indication of that scale, which it marks UNCONFIRMED.

s5, decision parts:
- Decision: named. It is whether a fish arm is named in a brief, in two parts, (i) and (ii).
- Minimum useful result: named.
- GO action: named.
- NO-GO consequence: named.
- Inconclusive use: named. All five parts are present.

Weaknesses in s5:
- The minimum useful result is about a wwox mutant line. Decision (i) concerns "myelin Stage 1", whose fish pairing in s3 is wild-type larvae plus an AMPAR antagonist. A wwox line does not inform that arm, so the minimum result and decision (i) do not line up.
- "Oedema positive control reproduced or explicitly absent" counts either outcome as sufficient. A partner could read an absent oedema as a pass. Under E_B, absence is the informative outcome.
- "At least one of" the three readouts is enough, yet decision (ii) needs the rest/wake readout specifically.
- The rule places the decision after the experiment (GO and NO-GO follow results) but describes it as informed by this map. A partner could read the GO as conditional on an experiment not yet done. NO-GO is not tied to a stated trigger. The one in the text is the failure to reach the minimum, which is not separated from "inconclusive".
- The NO-GO text uses "DL-MECH-013 (fly data and one human locus)", which is not sourced (row 67).

## 4. Doses, concentrations, amounts

No dose, concentration or exposure figure appears in either file. These lines are the closest:
- S2b: "...when exposed to [concentration omitted] PTZ (Figs S2 and S3)."
- S2d: "PTZ was diluted in egg water to final concentrations of [range omitted] and administered to 5 dpf larvae for 30 min."
- S1a: "...injected at the single-cell stage with ~3 nL of: a translation-blocking morpholino against wwox [concentration omitted]..." (a volume of injected solution, not a dose).

Counts: MATCH 50, MISMATCH 6, CANNOT 19
