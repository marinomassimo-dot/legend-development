# Cold read of BRIEF.md (receiver laboratory view)

Read in full: reading note, sections 0 to 14, dated lines (section 12). No other source used. Arithmetic: `recompute.py` in this folder (`python3 -I`).

## Top: counts, decision, five most delaying items

Counts: QUESTIONS 30, TERMS 22, CONFLICTS 17 (of which 0 arithmetic errors; 9 internal inconsistencies or ambiguities in the rule; the rest are number-vs-text mismatches), NEEDS 29, CLINICAL 0 (none found).

Decision (C): ONLY PART. We could start the cloning of M1, M2' and the exon 8 control, and the 2-nt size standard, from the text. We could not start the measurement as section 14 defines it (calling rule, controls, second host, counts) without a call.

Five items that would most delay a start:
1. The vector sequence file (login) has not been read; the exon structure and the V = 222 / 109 constants rest on an assumption (13.1). We would have to buy the plasmid and sequence it first (N1).
2. The COL4A5 control constructs have no exon coordinates, lengths, sequences or sizes (14.3 item 1; "read by the laboratory"). Four more constructs to design (N8).
3. The calling rule 14.1 has several places where it gives two readings (rounding of mean and delta; denominator of corrected f; 2-nt level "seen" versus "resolved"; wild-type set for round 2). See A (K-free; C9 to C14).
4. The count of preparations, plates, hosts and runs cannot be fixed (B): "same plate, same day" against 78 or more wells; mock and no-RT "per sample"; which constructs the series and sibling go in.
5. Second host SH-SY5Y: culture state, transfection, availability and whether the vector splices there are all untested (14.2); plus fluorescent label, size standard and sequencer are unnamed (N14 to N16).

## 1. QUESTIONS

Q1. 13.1: Is the vector exon structure really intact rat Ins2 exons 2 (201 nt) and 3 (202 nt)? "the vector nucleotide sequence has not been read". Who reads it, and what if V differs?
Q2. 13.1: "from the primer sites to their joint" for exon lengths 201 and 202: do these lengths refer to whole exons or to the part between primers? We cannot tell which nt are counted.
Q3. 13.2: Which orientation does the insert take in the vector ("confirm the orientation on the vector file")? Which strand of the insert is the plus strand read in the reporter?
Q4. 13.2: The files `receipts/insert_primers.txt` and `receipts/minigene_sizes.py` are named but not provided. Where are the full tailed primers and the sha256 of each segment (section 6 "receipts/intron_cryptic_and_minigene.txt")?
Q5. 13.2 / 6: "synthetic DNA": is it gene synthesis of the 607, 1,575 and 765 nt inserts, or PCR from genomic DNA? What genomic template? ("Fragments are joined without the missing middle of each intron": joined at what exact bases, any added restriction sites?)
Q6. 4 / 13.2: How are the variant, the series (c.410G>T, G>C, c.411G>T), the three positive controls and the sibling made? "method: the laboratory's". Into M1, M2', or both?
Q7. 5 / 14.1: Which constructs carry the series and the sibling (M1, M2', both)? 14.1 says the rule is applied to "each construct (M1, M2')": does the series count in the minimum?
Q8. 14.1: Is the mean wild-type f rounded to two decimals before Δ is formed, or only the individual f and the final Δ? (see A, set 1.)
Q9. 14.1: In "mean f of the wild-type preparations of the same construct, host and round", what is "round"? Does the second round of three (preps 4 to 6) get its own wild-type preparations, or the first round's?
Q10. 14.1: After correction through the mixing curve, is the denominator of f the corrected total, the raw total, or renormalised? How is a sample with skipped plus cryptic products corrected when the curve was made from two products only?
Q11. 14.1 / 14.3: The 2-nt series fixes the "smallest level seen in all three runs": seen means peak at least 3x the no-template peak, not "resolved from the main peak". Is a 0.05 level that is seen as a shoulder but not resolved counted as seen?
Q12. 14.1 item 1: The series is the 2-nt product (0.05 to 0.50 shorter product), but L is applied to f of any product including the 107-nt skipped product. Why does a detection floor for a 2-nt product apply to the skipped product? Is a separate series per product size intended?
Q13. 14.1 item 1: "per construct and host": do three series runs need to be made for each host (plasmid DNA mixtures do not depend on host)? What varies by host except the wild-type range?
Q14. 14.1: Which primer carries the label, forward or reverse? Which dye, which size standard, which instrument (single-nucleotide resolution depends on all three)?
Q15. 14.1 item 4: With first round 2 of 3 positive the call is ABERRANT, but 2 of 6 after extension is UNDECIDED. Is that intended? Can the extension be requested only when exactly one was positive in round 1?
Q16. 14.1: What is "COMPLETE" when a cryptic product dominates and no skipping exists? The rule is defined for f only; no label for "both a cryptic and a skipped product" (section 3 row).
Q17. 14.1 item 6: "wild type f below 0.10": each preparation, mean, or any? Item 2 says "any wild-type preparation has f of 0.10 or more", item 6 "f below 0.10": the same?
Q18. 5: The positive control c.410-2A>G is "never measured: its outcome is part of the result". 14.1 item 6 requires it to be called ABERRANT for a release. If it is NORMAL, is the run invalid or is that a finding?
Q19. 5 / 8: "three plasmid masses for the wild type": which masses (ng or fmol), per well of what size? "low dose" is not defined. Do three-mass wild-type wells count in the three preparations?
Q20. 8: "same plate, same day" (section 5): the full set is far more wells than one plate (see B). What exactly must share a plate and day?
Q21. 14.3 item 3: "No-reverse-transcriptase lane and mock-transfected lane for every sample": one per sample (78 or more of each), or per construct, or per plate?
Q22. 14.2: Which culture state of SH-SY5Y (undifferentiated or differentiated, which protocol) is intended? Is transfection efficiency known? Is it required that both hosts run the full control set?
Q23. 14.1 item 5: If M1 is NORMAL and M2' is ABERRANT in the same host, what is reported? Only "NORMAL for every construct" releases; is there a joint call for the variant?
Q24. 3 vs 14: What happens when a single prep produces an intron-derived product of any one of eight lengths (uncorrected)? Is it counted in f at face value?
Q25. 13.4: Is `CAGCACCTTTGTGGTTCTCA` (V1 F) within primer-dimer or hairpin risk? No self-complementarity check is given for V2 (untested, unpublished).
Q26. 14.3 item 2: "cloned spliced-form inserts (plasmid or synthetic fragment)": cloned in which vector, with what flanks, since the PCR priming sites for V2 are in the vector exons? Does the standard need the vector exon sequence on both sides?
Q27. 14.3: How many technical repeats of the correction series (0.05 ... 0.90) and of the 2-nt series are required, and in which runs?
Q28. 0 / 14.2: Is the recommended host for the first measurement HEK293T for both M1 and M2'? Transfection reagent, plasmid amount and harvest time are not stated.
Q29. 8: Endogenous arm: how is the translation block done and with what NMD control transcript? ("reagent and amount per the laboratory's standard") Is this arm expected of us, or only options 1 and 2?
Q30. 9: Why Q230P, P252A, P282A? Not defined anywhere; is section 9 within our scope at all ("optional")?

## 2. TERMS

T1. "held" / "the held ClinVar export", "held exon table" (reading note, 0, 1): we do not hold them; "held observation" in 5.
T2. "receipts/", "delegate_blind", "ADV-368 / 369 / 374 / 376 / 391", "PREDICTIONS_ADV369_FIXED_BEFORE_ANY_SEQUENCE.md", "design gap G1 / G1b", "cold read": internal labels (reading note covers only some).
T3. "hypothesis level" (title note, 14): a design, not a protocol?
T4. "M1", "M2", "M2'" (4, 13.3): M2' differs by intron 3 and intron 6 flanks; "read M2 as M2'" is a rule but section 2 and 5 still print M2.
T5. "first-or-last-exonic-base variants" (0), "first exonic base" (14.3): a variant at c.N where N is the first base of an exon.
T6. "SpliceAI maximum delta score", "acceptor gain at +2", "NNSplice 0.81 / 0.58" (0): readers cannot judge scale; plain statement of "a score of 0 to 1 predicted by program X" is given only in the reading note.
T7. "avHet", "snp151Common" (4, reading note).
T8. "junction-flanking", "spans an exon junction", "found exactly once in the coding sequence" (2): cDNA properties.
T9. "Tm by a nearest-neighbour model at 50 mM Na+ and 250 nM primer, no Mg" (2): which formula and which program?
T10. "spliced-cDNA amplicon lengths in nt" (2) vs "from one primer 5' end to the other primer 5' end" (13.5): the two definitions agree only if the primer is counted from its 5' end; we verified they do.
T11. "cryptic acceptor at c.412 (2 nt lost; the AG made by the variant)" (2) vs "cryptic acceptor c.N means exon 5 would begin at c.N" (13.5 note a): the naming is by the first exon base after the AG, not the AG position.
T12. "frame / first stop (edited sequence)" and "frame is not the same as a full-length protein" (2).
T13. "nine AG dinucleotides inside the mutant exon 5" (13.5 note a): three have rows in section 2, nine in 13.5; we cannot check the nine (no exon 5 sequence beyond 12 nt).
T14. "independent preparation" (14.1): separate well, transfected, harvested, RT'd, amplified. Plain, but "at least two independent, insert-sequenced clones per construct, used in turn" is not defined ("in turn" per preparation?).
T15. "f", "Δ", "L" (14.1): the symbol L is also the name of the primer pair L (section 2) and "L_F/L_R". The floor L collides with pair L.
T16. "fitness" (14.1 item 2): meaning "validity of the run".
T17. "NORMAL", "ABERRANT", "PARTIAL", "COMPLETE", "UNDECIDED" (14.1): "NORMAL" here means no detectable excess, not "proved normal"; capitalised calls need a plain gloss.
T18. "releases" / "release the missense follow-on" (14.1 item 5, 14.2): a gating word for a decision to proceed to section 9; to us unclear who is releasing what.
T19. "mixing control", "mixing series", "amplicon mass" (8, 14.1, 14.3): a mix of purified PCR products by mass or plasmid by mass? "concentration measured by the laboratory's fluorometric or equivalent assay" suggests plasmid or fragment DNA, but the correction curve is by "amplicon mass".
T20. "2-nt size standard" (14.3 item 2): this is not a size ladder but a pair of spliced-form templates; the phrase misleads next to "internal size standard" (13.6).
T21. "no-template lane", "mock lane", "no-RT lane" (14.1, 14.3): the three blanks need one line each.
T22. "lineage claim", "neural lineage means the catalogue's tissue term" (14.2).

## 3. CONFLICTS (recomputed items listed first)

Recomputed by us from sequences and rules in the text (all reproduced; script `recompute.py`):
- Insert lengths: M2 1,175; M1 607; M2' 1,575; exon 8 control 765 (4, 13.3). Coordinates give the same segment lengths (179, 150, 250, 107, 250, 150, 89; 250 + 89 for the added flanks; 250 + 265 + 250), intron 4 49,028 and intron 5 222,570, and c.953 = 78,432,649. All agree.
- Exon lengths 58, 179, 107, 89, 186, 265 (section 1) and frame effects (107 mod 3 = 2). Agree.
- Section 2, pairs A, B and L: normal 228 / 467 / 1,135; every skip and the three cryptic acceptors; "no product" for pair A when exon 4 or 6 is skipped (A_F lies in exon 4, A_R in exon 6): all 30 cells agree. Intron-4 insertions: A 294 to 455, B 533 to 694; frame (multiple of 3) only for 66 and 195. Agree.
- Section 13.5: V1 and V2 constants 222 and 109 (from 139-360 and 192-300). All M1 rows (19 per pair), all M2' rows (25 per pair), exon 8 (487, 374): all 88 cells agree. No two outcomes share a size within one construct, except that M1 "exon 5 skipped" equals "no insert exon" by design (note c); note e is then slightly overstated (C4). In 14.3 and 14.1 the quoted sizes (216/214, 484/482, 329/327, 597/595, 484/377) agree.
- Primer position check in 13.4: 86 and 97, 29 and 34 nt agree with one joint at cDNA 244|245; consistent.
- Section 0/8: 14 of 20 pyrimidines (agree); stop at codon 138 and 535 nt (agree: 949 - 414 = 535).
- 14.1 arithmetic: see A. Could NOT recompute: stop codons by exon edit (codons 82, 103, 150, 157, 162, 166, 239), the "9 AGs" in exon 5, the Tm values, the 6 of 11 / 26 calibration counts, any of the cited paper outcomes, the 2-nt product "first base of exon 6" for GCA (no sequence given).

Conflicts and ambiguities found:
C1. 13.5 note (e) "no two distinct outcomes in one construct share a size" versus note (c) "in M1 [skipped] and [no insert exon] cannot be told apart": they share size 222 / 109.
C2. Section 2 still gives M2 sizes in the cells that are "scope: coding-sequence primers" and section 3 and 5 keep "121 (A)", "378 (B)", "121 / 360 / 1028 only" as the readouts of the controls, but 13/14 say the minigene arm uses V2 and sizes 377/395/etc. A reader who starts at section 5 gets the wrong sizes; 13.5 note (f) is the only repair. Header of section 5 not marked.
C3. Section 2 still describes M2 with exon 4 and exon 6 as spliced exons ("exons 4+5+6 skipped"); 13.3 says M2 cannot splice them. Consistent only if the reader applies the correction.
C4. Section 3 "Only the normal product ... variant and wild type indistinguishable" versus 14.1 item 4 NORMAL (no preparation with Δ at least L; Δ between 0.03 and L is "small excess ... not called aberrant"): a NORMAL call may contain a consistent excess of up to L; "indistinguishable" no longer holds.
C5. Section 3 "Exon 5 skipped, complete (... only)" versus 14.1 COMPLETE = median f ≥ 1 - L (up to 5 or 10 percent normal product). Section 3 says "only".
C6. 14.1 item 4: NORMAL requires Sanger of "the dominant band" intact c.409-c.410-c.411, but the 2-nt product (c.412 acceptor) retains c.409 and loses c.410-411 inside a band that co-migrates; the rule is only protective if the 2-nt product is a counted product in f; it is, but then the Sanger step duplicates it; no conflict of numbers but of logic: a 0.05 2-nt product is below the Sanger mixed-trace sensitivity (not given).
C7. 14.1 item 1: L is the largest of three quantities, one of which (smallest level of the series seen in all three runs) can only be 0.05, 0.10, 0.25 or 0.50. So L is 0.05 or 0.10 or the "twice the range" number or, if the lowest seen level is 0.25 or 0.50, above 0.10 (item 2 then blocks NORMAL). L = 0.05 is the only floor that the series cannot refine below, so the "0.03 to L" window is 0.03 to 0.05 when L = 0.05. Not an error, but the series can never lower L below 0.05.
C8. 14.1 item 4 and item 5 versus item 2: a wild type with f 0.05 to below 0.10 is "reported as it is", yet twice the wild-type range may push L above 0.10 (range above 0.05), which blocks NORMAL; the 0.10 limit of item 6 ("L at most 0.10") and the "0.10 or more" limit of item 2 are different tests (L > 0.10 versus any WT f ≥ 0.10).
C9. 14.1: "All fractions are rounded to two decimals before any comparison": undefined for the mean wild type, for Δ and for 1 - L, and for the half-way case (0.045). Set 1 of A: the same data give 0 positives (unrounded Δ 0.0467 < 0.05) or 2 positives (rounded Δ 0.05) and thus NORMAL or ABERRANT.
C10. 14.1 correction of f: the curve is for normal against exon-5-skipped (M2', V2) only, but f applies to every construct, including M1 (216 and 109 nt), the exon 8 control (374 and 109), COL4A5 controls and all hosts; "other sizes ... are not corrected". The skipped band is corrected, the 2-nt band not, the denominator ill-defined (A, set 3).
C11. 14.1 item 3 "A preparation with no counted product above the highest peak of the no-template lane has failed" versus item 1 requiring the same 3x peak for "seen": two different thresholds (above the highest peak; at least three times that peak) for "counted" and for "seen".
C12. 14.1 item 4: first round 2 of 3 positive is ABERRANT; extension to six makes 2 of 6 UNDECIDED. A preparation set that gets worse evidence-wise does not change; the rule is non-monotone only if a further round is run after an ABERRANT call, which the text forbids; fine, but 1 of 3 then 3 of 3 further positives (4 of 6) is ABERRANT while 3 of 3 plus 0 would also: consistent. Flagged only as asymmetric: 1 of 3 and extension to 2 of 6 is UNDECIDED, but 2 of 3 (without extension) is ABERRANT.
C13. 14.1 item 6 requires the aberrant COL4A5 control (c.2918G>A) to be called ABERRANT (PARTIAL "expected") in every host; the paper's outcome was "partial exon skipping" measured elsewhere; the "expected" PARTIAL is not part of the pass criterion. If it came out COMPLETE the host would pass; if it came out NORMAL (leaky) it fails in a host. Which host is the primary result judged against? Unclear.
C14. 14.1 item 5 versus 14.2: NORMAL "in both hosts of 14.2" releases; 14.2 says the second host is "written down before the run" and "Neuro-2a is allowed if SH-SY5Y cannot be used", mouse host with human insert: the 2-nt control and COL4A5 pass criterion are then defined on a different species with no comparability.
C15. Section 5 "same bench, same plate, same day" versus the volume of 14 (B): at least 78 independent preparation wells and their no-RT and mock lanes cannot be one plate; 8 ("same plasmid mass across constructs") also conflicts with 14.3 item 2 where DNA is mixed by mass.
C16. 4 "Minimum that separates exon skipping from a cryptic acceptor: option 1 or 2 ..." versus 14.1 (both M1 and M2' per host, two hosts): the minimum of section 4 is smaller than the minimum of section 14; section 14 is declared current for the rule but not for scope.
C17. Reading note says sections 3, 4 (options 1 and 2), 5 and 8 are the required RNA readout, and section 9 optional; section 14.1 item 5 ties a release of section 9 to the RNA outcome; consistent, but 14.2 makes a second host required before any "normal" has consequence, which is not in "sections 3, 4, 5 and 8".

## 4. NEEDS

N1. The vector sequence file of Addgene 32485 (login) and a check that exons 2 and 3 are intact; plus a vendor for the plasmid (13.1).
N2. Gateway BP reagents, donor vector (pDONR) and a ccdB-resistant and a ccdB-sensitive strain are unnamed ("recombined by BP reaction"); how is the pSpliceExpress "destination" used with an attB PCR product (BP needs attP donor; the vector has attP1 and attP2: the text says destination vector)? Needs the recipe.
N3. Insert-specific 18 to 25 nt parts: the first and last 24 nt of each insert, in `receipts/insert_primers.txt` (not provided). Primers for M1, M2', exon 8 and 2 COL4A5 exons are not given in this document.
N4. Genomic template for the inserts (which DNA, supplier) or gene synthesis (vendor, 1,575 nt with a 250 nt AT-rich intron fragment).
N5. Mutagenesis method and primers for: c.410G>A, c.410G>T, c.410G>C, c.411G>T, c.406A>G, c.516+1G>A, c.410-2A>G, c.517-2A>G, c.953C>T, c.2918G>A, c.3017G>T (11 changes; the sequence context of c.953 and the COL4A5 positions is not given).
N6. HEK293T source, culture medium, passage limits; SH-SY5Y source, medium, differentiation (if any), transfection method for each. Not given anywhere.
N7. Transfection reagent, plasmid mass, well format, harvest time, DNase treatment (a plasmid DNA carry-over would amplify with vector primers): none specified.
N8. COL4A5 (NM_000495.5): exon boundaries and lengths for the two exons (c.2918 and c.3017), 250 nt flanks, and their cloning primers; product sizes "V plus the exon length" unknown.
N9. RNA extraction kit, reverse transcriptase, RT primer (random or oligo-dT or gene-specific), RT volume, cycles; "fewest cycles in the linear range" (8) with no way to determine linearity given.
N10. Polymerase for PCR (A-addition is expected, 13.6, so not proofreading) and an annealing temperature for V2 (Tm 58.9 / 59.6 with a nearest-neighbour model, no Mg): optimization needed.
N11. Fluorescent primer: dye, vendor and which of F or R (14.1 "one fluorescently labelled primer"); the same primer for all constructs?
N12. Capillary instrument, polymer, internal size standard (type, range), run conditions, software, peak-calling settings; "single-nucleotide resolution" at 482 versus 484 nt: no data that this is achievable.
N13. Sanger sequencing of "every band" incl. a gel purification or cloning step to separate co-migrating 2-nt products: not described (a mixed band gives a mixed trace; separation needs cloning).
N14. Spliced-form control inserts (14.3 item 2): sequence for the vector exons plus exon 5 with and without first two bases, in a vector; plus a second pair for exon 5 skipped for the curve.
N15. Fluorometric DNA quantitation (vendor not named) for mixing by mass; how to convert to molar when sizes differ.
N16. The exact list of the "three positive controls" in M2' and primer-based confirmation that each gives a distinct size from the others, including exon 6 skipping with c.517-2A>G.
N17. Preparations: at least two insert-sequenced clones per construct: Sanger across the full insert, 1,575 nt or 1,175 nt, and the primers for it (the vector sites are not given).
N18. A positive control for the lack of a vector-derived product in mock lanes (insulin expression of the host, V1 R within 2 mismatches of human INS): confirm RT-PCR of mock cells and which cell line expresses insulin.
N19. Endogenous arm (options 3 to 5): a genome edit, guide and donor, line; none given (feasibility UNCONFIRMED).
N20. NMD factor knock-down or translation block reagent, amount and endogenous NMD control (8).
N21. A second host of different lineage (8) "chosen by the laboratory", plus 14.2 which makes the choice SH-SY5Y; its culture protocol and a way to document the culture state, passage and date.
N22. The statistic software and the written-down thresholds file (14: "can be changed only by a dated line written before the variant peaks are read"): where is the dated line kept and who witnesses it?
N23. The mixing correction curve for M1 (216 / 109) and exon 8 and COL4A5 constructs, or a rule for these; a fit method for "observed against known fraction".
N24. "Mock-transfected lane" reagent control and "no-template (water) lane per run": plates and layout are not drawn.
N25. A data file format for section 10 items: "raw traces", "the vector map", "host cells and passage": a template is not given.
N26. A rule for the order of the runs: "The series is run on a capillary run before the variant preparations are read": the dye-labelled primers and RT-PCR of preparations must be stored; storage stability not given.
N27. An ethical, safety or biosafety note: none needed; but the need for BSL conditions for HEK293T and plasmid work is the laboratory's own.
N28. SpliceAI and BDGP/NNSplice calls are not needed to run it, but the calibration set of 26 variants is not provided for us to judge the 0.05 stated choice.
N29. A contact or version control for the brief (changes after 2026-12-03): none stated.

## 5. CLINICAL

K1. None found. Searched in plain words: any instruction to treat, give, administer or start a drug; any dose, concentration, schedule or route; any statement about what a patient or family should do; any prognosis or "recommend" language. The text states "not medical advice", "No drug, dose or concentration is specified anywhere" (0), and the only reagent amounts are deferred to the laboratory (translation block, 8). The words "patient blood RNA", "leukocyte RT-PCR" appear only as literature facts about published outcomes (5). Section 9 refers to proteasome, lysosome and chaperone-mediated autophagy arms as bench conditions, with no compound named. "Releases the missense follow-on" (14.1 item 5) is a research gate, not a clinical step.

## A. CALLING-RULE DRY RUN (all values SYNTHETIC; not data)

Values come from `recompute.py` (Decimal arithmetic) except where noted.

### Set 1 (SYNTHETIC): rounding probe. Construct M2', V2, one host, three preparations
Series: 0.05 seen in all three runs. Wild type f: 0.02, 0.04, 0.04 (range 0.02, twice = 0.04, mean 0.0333, rounded 0.03). L = max(0.05, 0.05, 0.04) = 0.05. Fitness passes (L at most 0.10, wild-type f below 0.10).
Variant f: 0.08, 0.08, 0.06.
- Reading 1 (mean kept unrounded, Δ compared unrounded): Δ = 0.0467, 0.0467, 0.0267: 0 positive; NORMAL if Sanger shows c.409-c.411 intact; the consistent Δ 0.0467 lies between 0.03 and L: reported as small excess below the calling floor.
- Reading 2 (Δ rounded to two decimals before comparison, or mean rounded first): Δ = 0.05, 0.05, 0.03: 2 positive; ABERRANT; median f of positives 0.08, below 1 - L = 0.95: PARTIAL.
Same data, two calls (NORMAL versus ABERRANT/PARTIAL). The sentence "rounded to two decimals before any comparison" does not say whether the mean or Δ is the thing rounded. Also: Δ = 0.05 exactly at L is positive ("at least L"): in binary floating point 0.08 - 0.03 gives 0.05 and compares true here, but only because of the particular values; the laboratory must use decimal or integer percent. Extension (set 1 continued, if one preparation had been the only positive): preparations 4 to 6, with f 0.03, 0.04, 0.10 give Δ = 0, 0.01, 0.07 against round-1 mean wild type: with the first round's positive, 2 of 6 positive: UNDECIDED, "reported as such". Where the rule could not be applied: which wild-type mean for the extra three (Q9).

### Set 2 (SYNTHETIC): wild type at 0.07, floor from the series, small excess. M2', V2
Series: 0.05 seen in only 2 of 3 runs, 0.10 in all 3. Wild type f: 0.07, 0.07, 0.07 (range 0.00). L = max(0.05, 0.10, 0.00) = 0.10. Fitness: L is not above 0.10 and every wild type is below 0.10, so NORMAL stays possible (wild type 0.07 "reported as it is"). Variant f: 0.20, 0.17, 0.12. Δ = 0.13, 0.10, 0.05: positives are the first two (Δ 0.10 equals L, "at least L" is positive); the third (0.05) lies between 0.03 and L, "small excess". Call: ABERRANT (2 of 3 positive); median f of positives 0.185 < 0.90 (1 - L): PARTIAL.
Problems: (i) 0.05 level "seen in 2 of 3 runs" set L to 0.10 although a wild type of 0.07 is unrelated to the 2-nt series; the floor from the 2-nt series is applied to a different product. (ii) With a wild type at 0.07 a consistent 0.05 excess in a variant counts for nothing yet the wild type itself sits above the nominal 0.05 floor: the rule permits a "normal" wild type whose own f is higher than the floor, so the Δ-based rule hides the question whether the wild type is itself leaky; item 6 only asks f below 0.10. (iii) Had the wild type been 0.07, 0.07, 0.12: item 2 stops NORMAL (any wild type f of 0.10 or more) and 2x range = 0.10, L = 0.10: ABERRANT still callable; the document says so. (iv) If the lowest seen level had been 0.25, L = 0.25 > 0.10: the 2-nt series then also fails item 6 ("resolves the 0.25 level as two peaks and L is at most 0.10"), run is ABERRANT-only.

### Set 3 (SYNTHETIC): skipped plus 2-nt cryptic product together; PARTIAL/COMPLETE edge. M2', V2
Series: 0.10 smallest level seen in all three; L from wild type range 0.02 (twice 0.04) so L = 0.10; 1 - L = 0.90. Wild type f 0.00, 0.02, 0.01 (mean 0.01).
Variant preparation (each of 3 identical, raw peak shares): normal 0.10; skipped 0.60 (484 versus 377 nt); 2-nt cryptic (482) 0.30. Raw f = 0.90; Δ = 0.89 for all three: 3 of 3 positive; ABERRANT; median f 0.90, equal to 1 - L: COMPLETE.
Two readings: (a) with raw f the call is COMPLETE although 10 percent of the transcript is normal and two lesions are present; (b) the skipped band is "corrected through the curve" (a synthetic curve in which an observed 0.60 skipped among normal + skipped counts for a true share of 0.45 of the total), giving (corrected skipped + cryptic) of 0.75 with normal 0.10, f either 0.75 / 0.85 = 0.88 (renormalised) or 0.75 (against raw total 1.00): both are below 0.90: PARTIAL. The same plate gives COMPLETE or PARTIAL depending on correction and denominator (hand arithmetic; the synthetic curve is invented). Also: the correction curve was made for two products only and is not defined with a third product; the text says "other sizes are not corrected", but the 2-nt band changes the denominator. Also: "a cryptic 2-nt product alongside the skipped product" has no row of its own in the calling table: it is a "mixture of lesions" (section 3) and only f is called. If the two peaks 482 and 484 are not resolved at this level, the 2-nt area is added to the normal peak and f falls to 0.60 (ABERRANT, PARTIAL) with Sanger showing a mixed trace; the rule has no step for "unresolved". One preparation of three failed (no counted product) would be "reported and replaced, never counted": fine.
Edge also tested by hand: one positive of three (Δ 0.12, 0.04, 0.02 at L = 0.10) gives UNDECIDED and three more; with 3 or more positive of six ABERRANT, else (2) UNDECIDED; with 1 or 0 positive NORMAL if Sanger intact. The 0.03 to L small excess is reported only if "consistent": consistent is not defined (all three? mean?).

## B. WHAT WE WOULD ORDER AND RUN (minimum useful experiment, section 14 as written)

Constructs (variant plus its wild type; shared wild type counted once):
- M1: wild type, c.410G>A = 2
- M2': wild type, c.410G>A = 2
- Positive controls in M2': c.516+1G>A, c.410-2A>G, c.517-2A>G = 3
- Negative control: exon 8 wild type, S318L (c.953C>T) = 2
- COL4A5 pair: two variants and two wild-type counterparts = 4
Total 13 constructs (2+2+3+2+4). With series c.410G>T, c.410G>C, c.411G>T in M1 and M2' = +6 (19); with the optional sibling c.406A>G in both = +2 (21). Section 5 does not say if the series is in M1, M2' or both (Q7).
Clones: at least two sequenced clones each = 26 (13 x 2), 38 with series, 42 with series and sibling.
Hosts: 2 (HEK293T, SH-SY5Y); the rule says NORMAL is judged "in both hosts".
Independent preparations: 3 per construct and host: 13 x 3 = 39 per host; x 2 hosts = 78. With the series in both constructs: 19 x 3 x 2 = 114. With extension to six for any UNDECIDED: +3 per construct and host (up to +78 if all were UNDECIDED, which will not occur; only variant and series constructs; not countable in advance).
Three plasmid masses of wild type (section 8): wild type M1 and M2' x 2 extra masses x 3 preparations x 2 hosts = 24 extra wells (if every mass has three preparations; the text does not say).
No-RT lane and mock lane "for every sample": 78 + 78 (minimum), 234 reactions in total with the preparation lanes (78 x 3); no-template lane per run.
Standards: 2-nt series: 4 levels x 3 technical repeats x 3 runs = 36 injections per construct (M1 and M2' would double this: 72; the text says "per construct and host"); correction series 5 levels (0.05, 0.10, 0.25, 0.50, 0.90) for M2' V2 = 15 with 3 repeats (repeats not stated); the 0.10 mixture again in the sample run per run.
Capillary runs: at a 96-well plate, the 234 sample lanes need at least 3 runs, plus 1 run for the standards (series are run "before the variant preparations are read"); with the extra wild-type masses and the other series 4 to 6 runs; the number of runs depends on how many wells are loaded per run and cannot be fixed: 96-lane format is our assumption, not the text's.
Where the document does not let us count: the construct set for the series and the sibling; whether mock and no-RT are per sample; whether three-mass wild type is a separate set; whether the series is per host; the number of technical repeats; whether M1 and M2' are both needed with the controls (controls are in M2'; M1 controls: the exon 8 and COL4A5 controls are in "the same vector", but their own wild-type f needs preparation counts); the extension rounds; the number of capillary runs.
Time and cost: not estimable (no vendor, no protocol).

## C. DECISION

Only part. Yes for: ordering the plasmid and reading its sequence, cloning M1, M2' and the exon 8 control by Gateway after a call to confirm the recipe (N2), size predictions for V2 (reproduced), and building the 2-nt standard pair. No for: the calling rule as written (C9, C10, Q8 to Q11), the COL4A5 controls (no coordinates), the second host (no protocol), and the plate/lane count (B).

The five items that would most delay a start: (1) vector sequence file and V check (N1); (2) COL4A5 control constructs with no coordinates (N8); (3) rounding and correction ambiguity in 14.1, which can change a NORMAL into ABERRANT on the same data (A, set 1 and set 3); (4) unclear count of preparations, mocks, no-RT lanes and plates (B); (5) unnamed capillary, label, size standard and RT-PCR conditions plus second-host protocol (N11, N12, N6).
