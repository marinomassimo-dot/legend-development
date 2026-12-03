# ADV-400: classification of the cold-read items. stdlib only. Run: python3 -I build_classification.py OUTDIR
# Classes: TEXT_REPAIR (applied to the brief), DESIGN_GAP (a real gap; what it needs is in the note), LAB_ONLY (a choice of the executing
# laboratory: reagent, vendor, instrument, cell handling), NOT_DEFECT (already answered in the document, or intended).
# Repair ids: R1 reading note 2; R2 reading note head of section 3; R3 head of section 5; R4 section 13.1 BP-reaction sentence;
# R5 section 13.1 V definition; R6 section 13.2 pointer; R7 section 13.5 note (e); R8 section 10; 15.n.m = section 15 item.
import sys, collections
T, D, L, N = "TEXT_REPAIR", "DESIGN_GAP", "LAB_ONLY", "NOT_DEFECT"
rows = [
# QUESTIONS
("Q1","QUESTIONS",D,"G1","vector sequence file (login) not read; the intact-exon assumption and V rest on it; R4/R5 state the dependency and 15.3 step 1 makes the laboratory read it first"),
("Q2","QUESTIONS",T,"R5","201 and 202 are not used in any size; V defined from primer positions"),
("Q3","QUESTIONS",T,"15.4","insert read in the plus-strand direction vector exon 2 to exon 3 stated beside the primers; confirmation on the vector file stays"),
("Q4","QUESTIONS",T,"R6, 15.4","tailed primers printed in the brief"),
("Q5","QUESTIONS",L,"","gene synthesis or PCR from a template is the laboratory's choice; the coordinates (section 7, 15.4) define the insert"),
("Q6","QUESTIONS",L,"","mutagenesis method; series and sibling are optional and placed in M2' (15.2)"),
("Q7","QUESTIONS",T,"15.2","core constructs listed; the series and sibling are optional and not needed for a release"),
("Q8","QUESTIONS",T,"15.1.1","rounding defined"),
("Q9","QUESTIONS",T,"15.1.4","round defined; each round has its own wild-type preparations"),
("Q10","QUESTIONS",T,"15.1.6","correction formula and denominator written"),
("Q11","QUESTIONS",T,"15.1.3","seen versus resolved separated"),
("Q12","QUESTIONS",T,"15.1.3","one floor from the hardest case applied to all products, rationale stated"),
("Q13","QUESTIONS",T,"15.1.3","series per construct size set, serves both hosts; L per construct and host"),
("Q14","QUESTIONS",L,"","label position, dye, size standard and instrument"),
("Q15","QUESTIONS",T,"15.1.5","extension only after exactly one positive; asymmetry stated as a choice"),
("Q16","QUESTIONS",T,"15.1.8","calls state size, not kind; products reported beside the call"),
("Q17","QUESTIONS",T,"15.1.4","one test for every wild-type preparation"),
("Q18","QUESTIONS",T,"15.1.9","failed acceptor-loss control is a finding about the construct and releases nothing"),
("Q19","QUESTIONS",L,"","plasmid masses and well format"),
("Q20","QUESTIONS",T,"R3, 15.2","same transfection day and capillary run as the construct controlled; whole plate counted"),
("Q21","QUESTIONS",T,"15.1.12","no-RT per preparation, mock per host and day, no-template per run"),
("Q22","QUESTIONS",D,"G2","second host: culture state, transfection and whether the vector splices there are untested; needs the laboratory to show a wild-type construct transfects and gives the normal product in SH-SY5Y (15.3 step 3 and 5)"),
("Q23","QUESTIONS",T,"15.1.10","constructs called separately; release needs both"),
("Q24","QUESTIONS",N,"","intron-derived products are counted at face value and flagged as uncorrected (14.1)"),
("Q25","QUESTIONS",L,"","primer-dimer and hairpin check of an untested pair; acceptance test in 15.1.11"),
("Q26","QUESTIONS",T,"15.1.13","standard carries the whole spliced product between the primer sites"),
("Q27","QUESTIONS",T,"15.1.6","three technical repeats for the curve as for the series"),
("Q28","QUESTIONS",L,"","transfection reagent, mass and harvest time"),
("Q29","QUESTIONS",N,"","endogenous arm is optional (reading note 1; section 4 options 3 to 5)"),
("Q30","QUESTIONS",T,"R1","the three protein variants named in reading note 2; section 9 optional"),
# TERMS
("T1","TERMS",N,"","'held' is defined in reading note 1"),
("T2","TERMS",T,"R1","reading note 2 states that the receipts files stay with the programme and what replaces them"),
("T3","TERMS",N,"","a design for a bench experiment, stated in the opening paragraph"),
("T4","TERMS",T,"R2, R3","M2 read as M2' at the head of sections 3 and 5"),
("T5","TERMS",N,"","first exonic base is shown with its exon in 15.4"),
("T6","TERMS",N,"","scores explained in reading note 1"),
("T7","TERMS",N,"","avHet and snp151Common explained in reading note 1"),
("T8","TERMS",N,"","standard RT-PCR design terms"),
("T9","TERMS",L,"","Tm program"),
("T10","TERMS",T,"R5","amplicon size convention stated"),
("T11","TERMS",N,"","naming of cryptic acceptors is defined in 13.5 note (a)"),
("T12","TERMS",N,"","frame wording of section 2"),
("T13","TERMS",N,"","nine AGs are read from the genome by the laboratory; not a defect"),
("T14","TERMS",L,"","'used in turn' (clones alternate across preparations): laboratory's schedule"),
("T15","TERMS",T,"R1","L (floor) is not primer pair L"),
("T16","TERMS",N,"","'fitness' is explained by its own item 2"),
("T17","TERMS",T,"R1","plain gloss of the five calls"),
("T18","TERMS",T,"R1","'release' glossed"),
("T19","TERMS",T,"15.1.13","standards are DNA mixed by mass; curve mixtures by mass of amplicon"),
("T20","TERMS",T,"R1","2-nt size standard is a pair of templates"),
("T21","TERMS",T,"15.1.12","three blank lanes defined"),
("T22","TERMS",N,"","lineage claim limit stated in 14.2"),
# CONFLICTS
("C1","CONFLICTS",T,"R7","note (e) gains the M1 exception of note (c)"),
("C2","CONFLICTS",T,"R2, R3","stale endogenous sizes pointed to 13.5"),
("C3","CONFLICTS",T,"R2","M2 read as M2'"),
("C4","CONFLICTS",T,"R2","'only the normal product' is the call NORMAL"),
("C5","CONFLICTS",T,"R2","'complete' is the call COMPLETE"),
("C6","CONFLICTS",N,"","Sanger of the dominant band is a back-up; the 2-nt product is counted by fragment analysis (13.6)"),
("C7","CONFLICTS",N,"","the series cannot lower L below the stated 0.05 choice; intended"),
("C8","CONFLICTS",T,"15.1.4","single test for the wild type; L above 0.10 blocks NORMAL by design"),
("C9","CONFLICTS",T,"15.1.1","rounding"),
("C10","CONFLICTS",T,"15.1.6","curve per construct; formula; uncorrected labelled"),
("C11","CONFLICTS",T,"15.1.2","one counted-product test"),
("C12","CONFLICTS",T,"15.1.5","asymmetry stated"),
("C13","CONFLICTS",T,"15.1.9","pass criterion of the aberrant COL4A5 control"),
("C14","CONFLICTS",N,"","species change must be written down (14.2); comparability limit stated there"),
("C15","CONFLICTS",T,"R3, 15.2","whole plate counted; 'same plate' replaced"),
("C16","CONFLICTS",T,"15.2","section 4 minimum separates skipping from a cryptic acceptor; 15.2 counts the core for a release"),
("C17","CONFLICTS",N,"","14.1 item 5 and 14.2 state what releases section 9; 15.2 counts it"),
# NEEDS
("N1","NEEDS",D,"G1","vector sequence file; see Q1"),
("N2","NEEDS",T,"R4","BP reaction with attP vector stated; recipe is the laboratory's"),
("N3","NEEDS",T,"R6, 15.4","insert parts and tailed primers printed for all five inserts"),
("N4","NEEDS",L,"","template or synthesis vendor"),
("N5","NEEDS",L,"","eleven mutagenesis steps; COL4A5 contexts now in 15.4"),
("N6","NEEDS",L,"","host sources, media, transfection"),
("N7","NEEDS",L,"","transfection reagent, mass, DNA carry-over control by the no-RT lane"),
("N8","NEEDS",T,"15.4","COL4A5 exons 34 and 35 coordinates, lengths, inserts, primers and sizes added (own public lookup, 2026-12-03; own_checks/col4a5_exons.py)"),
("N9","NEEDS",L,"","RNA kit, RT, linear range"),
("N10","NEEDS",L,"","polymerase and annealing optimisation"),
("N11","NEEDS",L,"","dye and primer choice"),
("N12","NEEDS",L,"","capillary instrument and conditions; whether 2-nt resolution holds at about 480 nt is tested by the series itself"),
("N13","NEEDS",L,"","separating co-migrating bands for Sanger"),
("N14","NEEDS",T,"15.1.13, 15.2","seven standards named with sizes"),
("N15","NEEDS",L,"","DNA quantitation method"),
("N16","NEEDS",N,"","positive controls listed in section 5 and 15.2"),
("N17","NEEDS",L,"","Sanger primers across the insert"),
("N18","NEEDS",N,"","mock lane and the insulin-primer caution are in 13.4"),
("N19","NEEDS",N,"","optional arm, feasibility UNCONFIRMED (section 6)"),
("N20","NEEDS",L,"","translation block and NMD control"),
("N21","NEEDS",D,"G2","second host protocol and feasibility; see Q22"),
("N22","NEEDS",T,"R8","dated lines travel with the results"),
("N23","NEEDS",T,"15.1.6","curve per construct and fit by observed against known fraction; fit method is the laboratory's"),
("N24","NEEDS",L,"","plate layout"),
("N25","NEEDS",L,"","file formats"),
("N26","NEEDS",L,"","label stability and run order"),
("N27","NEEDS",N,"","biosafety is the laboratory's own"),
("N28","NEEDS",N,"","calibration set is background, not needed to run"),
("N29","NEEDS",N,"","dated lines of section 12 are the version history"),
# CLINICAL
("K1","CLINICAL",N,"","none found; confirmed by the topic search of section 4 of the result"),
# own items
("O1","OWN",T,"15.1.11","pair V2 is the only calling pair and untested: acceptance test and fallback to V1 written (P-5)"),
("O2","OWN",T,"15.1.6","correction curve was stated for M2' only (P-4)"),
("O3","OWN",T,"15.2","whole-plate count (P-7; the delegate counted it in task B)"),
("O4","OWN",T,"15.4","COL4A5 exon boundaries resolved by public lookup; both variants are the first exonic base (P-8)"),
("O5","OWN",T,"R6, 15.4","primer file not provided to the laboratory (P-2)"),
("O6","OWN",T,"R4","'destination vector' wording against the BP route"),
("A1","DRYRUN",T,"15.1.1","set 1: same data NORMAL or ABERRANT depending on rounding"),
("A2","DRYRUN",T,"15.1.3","set 2: a floor from a 2-nt series applied to every product, stated as intended"),
("A3","DRYRUN",T,"15.1.6, 15.1.7, 15.1.8","set 3: skipped plus 2-nt product at the PARTIAL/COMPLETE edge; denominator, unresolved peaks and kind of lesion"),
]
out = sys.argv[1]
with open(f"{out}/CLASSIFICATION.tsv", "w") as f:
    f.write("item\tlist\tclass\tlink\tnote\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
by = collections.Counter(r[2] for r in rows if r[1] in ("QUESTIONS", "TERMS", "CONFLICTS", "NEEDS"))
tot = sum(by.values())
print("delegate items:", tot, dict(by))
for lst in ("QUESTIONS", "TERMS", "CONFLICTS", "NEEDS"):
    print(lst, dict(collections.Counter(r[2] for r in rows if r[1] == lst)))
print("design-gap items:", [r[0] for r in rows if r[2] == D])
print("share TEXT_REPAIR %.0f%%, LAB_ONLY %.0f%%, NOT_DEFECT %.0f%%, DESIGN_GAP %.0f%%" % tuple(100 * by[k] / tot for k in (T, L, N, D)))
