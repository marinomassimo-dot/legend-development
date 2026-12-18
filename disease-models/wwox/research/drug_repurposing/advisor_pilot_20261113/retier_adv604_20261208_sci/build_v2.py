#!/usr/bin/env python3
"""ADV-604: write scorecard_v2.tsv, the rows of the ADV-599 scorecard that change after ADV-602 and ADV-603.

Old tiers are read from the ADV-599 scorecard, never retyped. Every new sentence names its source and its depth.
Research use only. No dose, regimen, weight-based amount, concentration or exposure figure of any drug appears here.

Usage (from the repository root):
  python3 -I <this file> <ADV-599 scorecard.tsv> <out scorecard_v2.tsv>
"""
import csv
import sys

csv.field_size_limit(10 ** 7)
old = {}
for r in csv.DictReader(open(sys.argv[1]), delimiter="\t"):
    old[r["folder"]] = r

ADV603 = "claim_audit_adv603_20261208_sci/RESULT.md"
ADV602 = "case_treatment_adv602_20261208_sci/RESULT.md"
OLIVER = ("PMID 36779245 Table 2 (patient columns by the paper's own numbering), re-opened in the held text by ADV-603 "
          "(oliver2023_table2_drug_listing.tsv)")
LABEL = "label_safety.tsv (public US labelling via openFDA, 2026-12-08; headings only, no amounts)"

# folder, new A tier, new C note, kind of change, sentence, source, depth
ROWS = [
    ("../ethosuximide_20261123", "A3",
     "S2 carried; US label: no boxed warning, paediatric safety not established below 3 years, periodic blood counts and "
     "liver and kidney tests advised",
     "TIER DOWN, qualifier, second human row, sizing bracket",
     "Arm present in all three genotypes (+/+, +/-, -/-) in one experiment of one laboratory; the authors mark the drug effect "
     "n.s. in +/+ and +/- and significant in -/-, which is not a genotype-by-drug test; mouse pups, 6 null per arm, provoked "
     "score; pup age, strain and the 'not absence-type' human EEG are not printed in the cited papers (the human paper tests "
     "only the Lennox-Gastaut hallmark). Human rows: two (PMID 36779245 Table 2 Patient 6, current set unmarked, and the adult "
     "case PMID 39507621), neither with an outcome. Sizing: about 100 to 320 pups per cell (95-318 across the wild-type "
     "variance sources, within-animal correlation assumed 0.6 to 1.0; the 95-141 end uses a wild-type arm of which only 37 of "
     "60 minutes are readable).",
     ADV603 + " sections 2.1, 3.1, 3.4; " + ADV602,
     "ADV-603: held full text and Fig 7b PNG read by eye, targeted not complete; ADV-602 one reader"),
    ("cannabidiol", "A2", "S2 carried; label: no boxed warning, labelled from 1 year of age for three syndromes; hepatic injury and sedation named",
     "TIER UP (literal A2 rule)",
     "Listed in four patient columns of one table (6, 9, 10, 11) plus one single case with no benefit; the only gene-level group "
     "figure: 3 WWOX patients, mean seizure reduction 41.7% (SD 38.2), 2 of 3 at least halving, in a retrospective add-on "
     "cohort of 266 patients whose mean was 38.6% and in which treatment had to last 3 months or more (PMID 40126049 Table 2). "
     "No comparator; the WWOX row does not differ from the cohort.",
     OLIVER + "; PMID 35573960 and PMID 40126049 via ADV-602; Table 2 of PMID 40126049 re-read in the open PMC XML (PMC12291005) in this window",
     "table re-read in this window; other rows ADV-602 one reader"),
    ("lamotrigine", "A2", "S2 carried; label: BOXED warning for serious skin rashes (higher in children), so the ADV-599 S3 wording 'boxed' would apply: flagged for ADV",
     "TIER UP (literal A2 rule)",
     "Listed in four patient columns of one table (2, 6, 7, 13) and in two further case series; no outcome tied to it by name except a combination.",
     OLIVER + "; ADV-602 for the other rows", "ADV-603 re-opened Table 2; other rows ADV-602 one reader"),
    ("zonisamide", "A2", "S2 carried; US label: paediatric use under 16 not established, oligohidrosis and hyperthermia named in children, metabolic acidosis",
     "TIER UP (literal A2 rule)",
     "Listed in one patient column of Oliver 2023 Table 2 and in three further reports: one row in a published cohort table that ties a benefit to it by name "
     "(PMID 37583270 row 39, not re-opened here, no comparator) and two without benefit in combination (ADV-602).",
     OLIVER + "; PMID 38407561 abstract re-read in this window; ADV-602 for the others", "Table 2 ADV-603; abstract of 38407561 this window"),
    ("lacosamide", "A2", "S2 carried; label: no boxed warning, labelled from 1 month of age; PR interval and syncope named",
     "TIER UP (literal A2 rule)",
     "Listed in three patient columns (6, 7, 11) of one table, which is the whole human record (1 publication); the older target-state "
     "datum (more depolarised null pyramidal cells, PMID 34634460) is carried unchanged.",
     OLIVER, "ADV-603 re-opened Table 2"),
    ("oxcarbazepine", "A2", "S2 carried; label: no boxed warning, adjunctive from 2 years; hyponatraemia and seizure aggravation named",
     "TIER UP (literal A2 rule)",
     "Listed in two patient columns (6, 9) and in one further case in which the listing contradicts itself (ADV-602).",
     OLIVER, "ADV-603 re-opened Table 2"),
    ("brivaracetam", "A2", "S2 carried; label: no boxed warning, labelled from 1 month of age",
     "TIER UP (literal A2 rule)",
     "Listed in one patient column (13) of one table and nowhere else; no outcome; no WWOX experiment exists with it.",
     OLIVER, "ADV-603 re-opened Table 2"),
    ("pyridoxine", "A2", "S1 carried; no single-ingredient label returned by the openFDA query: not checked here, so S is 'partly' by the pre-fixed rule",
     "TIER UP (literal A2 rule), now re-opened",
     "Named in two single-case reports, both with continued seizures: PMID 30362252 (full text: 'phenobarbital, topiramate, and "
     "pyridoxine' after little relief; the case carries a second gene variant with its own phenotype) and PMID 38407561 "
     "(abstract: vitamin B6 and zonisamide given, seizures not relieved). A listing of non-response satisfies the literal A2 "
     "wording and nothing more. The empirical trial of B6 in early infantile epilepsy is general practice, so its presence is "
     "not a WWOX-specific choice (background, not from the sources).",
     "PMID 30362252 (PMC6296882) and PMID 38407561, re-opened in this window; ADV-602 build.py rows",
     "full text of 30362252 main text (supplements not seen); abstract only for 38407561"),
    ("carbamazepine", "A2", "S3 carried (excluded from the ten)", "TIER UP (literal A2 rule); stays excluded on safety",
     "Listed in three patient columns of Oliver 2023 Table 2 and in three further reports; no outcome.", OLIVER, "ADV-603 re-opened Table 2"),
    ("phenytoin", "A2", "S3 carried (excluded from the ten)", "TIER UP (literal A2 rule); stays excluded on safety",
     "Listed in two patient columns of Oliver 2023 Table 2 and in two further reports; no outcome.", OLIVER, "ADV-603 re-opened Table 2"),
    ("perampanel", "A2", "S3 carried (excluded from the ten); label boxed warning on psychiatric reactions not re-read here",
     "TIER UP (literal A2 rule); stays excluded on safety",
     "Listed in two patient columns of Oliver 2023 Table 2 and in the adult case (PMID 39507621); no outcome.", OLIVER, "ADV-603 re-opened Table 2"),
    ("fenfluramine", "A2", "S3 carried (excluded from the ten)", "TIER UP (literal A2 rule); stays excluded on safety",
     "One listing, taken from ADV-602; not re-opened by ADV-603 or here.", ADV602, "ADV-602 one reader, not re-opened"),
    ("clemastine", "A2t",
     "S2 carried; US label of the syrup: no boxed warning, labelled from 6 years (graded 'partly' here because of the datum in the B note)",
     "B NOTE CHANGES, tier unchanged",
     "B-dev: mechanistic. The phenotype is measured (P17 neuronal Wwox knockout callosum, n = 3 mice per group; control 180 +/- 40 against "
     "knockout 55 +/- 35 myelinated axons per field, the paper's own numbers and its own inconsistency noted by ADV-603); a drug effect on it "
     "is not. In Wwox-intact C57BL/6 mice, clemastine given during development raised the share of mature oligodendrocytes, slowed callosal "
     "conduction and ALSO reduced the number of myelinated axons, the number of nodes of Ranvier and myelin thickness (PMID 35372341, one "
     "laboratory, n = 10 to 12 mice per group): the adverse datum is in the same direction as the WWOX phenotype and larger than the "
     "velocity change the row recorded. No clemastine arm in any WWOX system; zero published human WWOX case rows.",
     "PMID 33914858 and PMID 35372341 (abstract re-read in this window; Results of both per ADV-603 section 2.3); ADV-602",
     "ADV-603 held full text; abstract of 35372341 this window"),
    ("../memantine_20261123", "A2c", "S2 carried; US label: paediatric safety and effectiveness not established, and a paediatric autism trial failed",
     "BASIS TEXT ONLY, tier unchanged",
     "The d-APV arm is 51 bursts in 5 slices from 3 animals, so the statistics are on bursts and the independent unit is 3 mice; "
     "bursts occurred in 36 of 42 knockout slices (24 mice), 0 of 11 wild-type slices (7 mice) and 4 of 23 heterozygote slices "
     "(14 mice); memantine itself was never applied (class tool arm only, one lineage shared with the clemastine hook).",
     "PMID 34634460 per " + ADV603 + " section 2.2; " + LABEL, "ADV-603 held full text"),
    ("topiramate", "A2", "S2 carried; label: no boxed warning, labelled from 2 years; myopia and glaucoma, oligohidrosis, metabolic acidosis named",
     "TEXT CORRECTION, tier unchanged",
     "Case PMID 39101447: two roughly three-month intervals without recurrence, but only the second followed topiramate; the "
     "authors credit levetiracetam, phenobarbital and topiramate together; n = 1, confounded, no comparator.",
     ADV603 + " section 3.2; " + ADV602, "ADV-603 held full text"),
]

out = open(sys.argv[2], "w")
w = csv.writer(out, delimiter="\t", lineterminator="\n")
w.writerow(["compound", "adv599_order", "old_A_tier", "new_A_tier", "old_C_tier", "C_note_v2", "kind_of_change", "sentence", "source", "depth"])
for folder, newa, cnote, kind, sentence, source, depth in ROWS:
    o = old[folder]
    w.writerow([o["compound"], o["order"], o["A_tier"], newa, o["C_tier"], cnote, kind, sentence, source, depth])
print("rows", len(ROWS))
