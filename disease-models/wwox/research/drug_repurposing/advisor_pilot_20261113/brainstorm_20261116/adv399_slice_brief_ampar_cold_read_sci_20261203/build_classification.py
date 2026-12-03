"""Build CLASSIFICATION.tsv for ADV-399 and print the counts. Stdlib only.
Run from this folder: python3 -I build_classification.py
Items Q, T, C, R, N, CL, V come from the delegate's report (delegate_output/COLD_READ_SLICE_BRIEF_AMPAR.md); items O are my own pre-registered
candidates (PREDICTIONS file). Classes: TEXT_REPAIR, DESIGN_GAP, LAB_ONLY, NOT_DEFECT.
Link codes: R* = repair in the brief (section 11 of the brief), A* = repair in the addendum (section 9 of the addendum), G* = design gap (result file).
Repairs: R1 terms in the reading note; R2 recording Mg is an inference; R3 Banke citation; R4 peak-time count note; R5 B = 1 plateau, last-step A_complete block;
R6 GABA-B not verified by sIPSC loss; R7 pattern cut-offs named as a gap; R8 units and crude SD in section 5, correlations; R9 third column of the stages row;
R10 stages do not carry every GABA-block replicate; R11 solution wording narrowed.
A1 f and late-recurrence charge retired; A2 one definition of g and a per-slice verification rule; A3 order in the slice (NMDAR antagonist last);
A4 reading zones of the decision rule; A5 section 6 reference, arms named, t-based cells; A6 near-complete wording and Up states; A7 pitfalls 2 to 4 notes;
A8 mEPSC wording; A9 plain words (quantum, investigated only, kainate part, release-reducing, same-site, 'named by the question', blank cells).
Gaps: G1 verified block g of at least 0.9: reach and verification in the burst slice; G2 B for arms that cannot be washed out, and the extra window;
G3 sizing of the rate-ratio condition of the E2 rule and of both conditions of brief section 2.3; G4 numerical cut-offs of the native-fraction patterns.
"""
import collections
import csv

T, D, L, N = "TEXT_REPAIR", "DESIGN_GAP", "LAB_ONLY", "NOT_DEFECT"
ROWS = """
Q1|QUESTIONS|T|A1|f is defined by a pointer to a reading note that no longer holds it
Q2|QUESTIONS|T|A1|what is measured in place of the retired charge: the delayed-response amplitude and B
Q3|QUESTIONS|L||sampling rate and the window of the maximum: the brief says the laboratory states them
Q4|QUESTIONS|T|R4|n of animals for the peak time against 6 slices from 3 animals for the amplitude: not reconciled by the paper, now said
Q5|QUESTIONS|L||stimulus set and strength: the laboratory states them (brief section 10.1)
Q6|QUESTIONS|T|R1|A and A_baseline defined as the same slice's own baseline amplitude
Q7|QUESTIONS|N||the brief already says the bar type is not stated and that it moves the slices fivefold
Q8|QUESTIONS|T|R5|the scale of drive removed is the 0 to 1 scale of B
Q9|QUESTIONS|T|A2|g defined once: fEPSP slope, layer II/III, layer V stimulus
Q10|QUESTIONS|T|A2|where g is measured: the same slice as the burst, in the burst bath; whole-cell as corroboration
Q11|QUESTIONS|D|G1|a field slice and a patched cell in one preparation: the protocol and the disturbance of the burst by the evoked stimulus need a pilot
Q12|QUESTIONS|T|R6|GABA-A verified by sIPSC loss only; cell, pipette and time are the laboratory's
Q13|QUESTIONS|D|G2|A_complete block in a slice that carried a non-washable compound: default last-step competitive antagonist, one more window, UNCONFIRMED
Q14|QUESTIONS|N||the brief states 1.75 as the printed knockout slices per animal and asks for the laboratory's own yield first
Q15|QUESTIONS|T|R8|within-animal correlations 0, 0.2, 0.5 behind 11, 13, 16
Q16|QUESTIONS|D|G4|no numerical cut-offs for low, high, similar, larger in the three patterns
Q17|QUESTIONS|T|R8|two groups of cells: genotypes or cell types
Q18|QUESTIONS|T|R8|the Mierau-derived SD is crude and said so
Q19|QUESTIONS|T|R8|Dong counts are slices used as cells, one cell per slice assumed, UNCONFIRMED
Q20|QUESTIONS|D|G2|matched B for a NAM that is partial and not washable needs the A_complete block step of G2
Q21|QUESTIONS|L||early IPSC recording in the same slices is the laboratory's protocol
Q22|QUESTIONS|L||agonist, application, voltage protocol and perforation criteria of the E_GABA measurement
Q23|QUESTIONS|L||series resistance and coupling acceptance criteria for perforated patch
Q24|QUESTIONS|N||the reader's own arithmetic on 119 bursts; the brief already says the two rates are unexplained
Q25|QUESTIONS|L||full ACSF, flow, chamber
Q26|QUESTIONS|T|R1|silent slice defined; the at-least-three-bursts start rule is quoted in section 2.0
Q27|QUESTIONS|L||the baseline drift limit is the laboratory's pre-stated limit (pitfall 5)
Q28|QUESTIONS|L||which subunit-independent blocker class
Q29|QUESTIONS|L||which competitive AMPA/kainate antagonist; the g rule stated
Q30|QUESTIONS|T|A4|reading zones for 10 to 60 percent silent
Q31|QUESTIONS|T|A4|40 percent rejects E1 (sizing), 10 percent ends the hypothesis; two decisions, now stated
Q32|QUESTIONS|T|A5|the seven arms named
Q33|QUESTIONS|T|A8|"larger" removed for a difference with p = 0.30
Q34|QUESTIONS|T|R2|the brief overstated the Mg: the paper does not state the recording Mg (held note); brief corrected, addendum was right
Q35|QUESTIONS|T|A7|the unit of a sample in the dysplasia paper is not stated at the programme's reading depth
Q36|QUESTIONS|N||the code and printed numbers are a handover-bundle matter, outside the text
T1|TERMS|T|R1|A, A_baseline, A_complete block defined
T2|TERMS|T|A1|f retired
T3|TERMS|T|A2|g one definition
T4|TERMS|N||E3 is defined in one sentence under the table; adequate
T5|TERMS|N||programme words are covered by the brief's reading note when the two are read as one file; the addendum's section 8 says receipts are not part
T6|TERMS|T|R1|S-KO defined
T7|TERMS|T|R1|plateau defined in plain words
T8|TERMS|T|R1|graph read defined
T9|TERMS|T|R1|graded and threshold mapping defined in one line each
T10|TERMS|T|R1|silent slice against silent synapses
T11|TERMS|T|R1|q0 defined as a symbol
T12|TERMS|N||a statistical term a laboratory can read
T13|TERMS|T|R1|design effect defined; power is standard
T14|TERMS|T|R1|DF written out
T15|TERMS|N||NAM is defined; ifenprodil-site class is defined by example in the reading note
T16|TERMS|N||the compound is the laboratory's choice
T17|TERMS|T|A1|synonyms unified
T18|TERMS|T|A1|late-recurrence charge retired
T19|TERMS|T|A9|AMPAR quantum, burst-recording medium plain forms
T20|TERMS|T|A9|kainate part in plain words
T21|TERMS|L||compound choice for the same-pocket tool
T22|TERMS|T|A9|release-reducing manipulation given an example class
T23|TERMS|N||terms a slice laboratory knows
T24|TERMS|T|A9|investigated only defined
T25|TERMS|L||how early disynaptic inhibition is measured is the laboratory's protocol
T26|TERMS|N||the Maheshwari pattern is defined in brief section 2.2, in the same file
T27|TERMS|L||the paper's criteria for putative pyramidal cells; the laboratory's own
T28|TERMS|N||arm-level and series slice are explained in prose in section 10.3
T29|TERMS|T|A6|Up states defined
T30|TERMS|T|A7|the Jahr and Stevens equation described and the resting potential used stated
T31|TERMS|T|A9|named by the question replaced
T32|TERMS|T|R1|ticket labels explained
T33|TERMS|T|R3|Banke 2026, PMID 40994429 resolved from the held notes
T34|TERMS|N||S-CTL is defined in the reading note as the pooled group; the brief reports WT and HT separately by design
C1|CONFLICTS|T|A1|the cross-reference pointed to a place that no longer says it
C2|CONFLICTS|T|A1|matching on a quantity the brief says is not measured
C3|CONFLICTS|T|A1|f and g against B: one axis is now B, the other g
C4|CONFLICTS|T|A4|0.65 or higher (E2) against 0.65 or lower (threshold mapping): different hypotheses, now said
C5|CONFLICTS|T|A4|three thresholds for one decision: now reading zones
C6|CONFLICTS|T|A2|g defined as current, slope and charge
C7|CONFLICTS|D|G1|the printed block of the same-pocket tool is 80.5 and 89 percent, about 94 at the top of a curve (n = 3): 0.9 not shown reachable with the clinical-class compound in slices
C8|CONFLICTS|T|R2|the brief said the bursts occur at 1.3 mM; the held note says the recording bath is not stated
C9|CONFLICTS|T|A3|NMDAR antagonist in the same slice after the AMPAR arm, but budgeted as separate slices: now a last step of every AMPAR-arm slice
C10|CONFLICTS|T|A5|my first reading and the reader's arithmetic were both wrong: 11 is 9 bursting / 0.857 (the addendum's own E1 rule); the defect is the unstated reference
C11|CONFLICTS|T|A5|26 against 30: different references (9 against 11 bursting), now stated
C12|CONFLICTS|N||checked: 13 bursting slices need 16 to cut and 16 animals, 28 at three arms; the label 13 is right (own_checks)
C13|CONFLICTS|T|A3|the end-of-slice NMDAR antagonist is now in every AMPAR-arm slice
C14|CONFLICTS|T|R11|the claim that the solution compositions appear was too broad
C15|CONFLICTS|T|R4|same as Q4
C16|CONFLICTS|N||the printed 1.18 and 0.84 use the unrounded 0.406 of section 10.2; held
C17|CONFLICTS|N||276 and 13 use the unrounded baseline events; held
C18|CONFLICTS|D|G3|the bursting-slice tables size the silent share only; the second condition (the rate ratio) of section 2.3 and of the E2 rule is not sized
C19|CONFLICTS|T|R9|third column added to the stages 1 to 3 row
C20|CONFLICTS|T|R5|a cumulative titration needs a measured A_complete block at the end
C21|CONFLICTS|T|R10|the stages do not carry every GABA-block replicate
C22|CONFLICTS|T|R8|replicate unit of the Dong counts stated
C23|CONFLICTS|N||the receipts file is outside the document, said in the reading note
C24|CONFLICTS|T|A8|same as Q33
C25|CONFLICTS|T|A9|blank cells explained
C26|CONFLICTS|N||the class is named as a laboratory tool and the document says so
C27|CONFLICTS|N||the addendum's reference to the brief of 2026-12-02 is read, in the combined file, as the current text; the foot sections say so
C28|CONFLICTS|T|R1|"section 4.N" convention stated in both documents
C29|CONFLICTS|T|R5|B = 1 is the competitive antagonist's plateau, not the wild-type floor
C30|CONFLICTS|T|A3|same as C9
R1|RECOMPUTE|N||held
R2|RECOMPUTE|N||held
R3|RECOMPUTE|N||held
R4|RECOMPUTE|N||held
R5|RECOMPUTE|N||held
R6|RECOMPUTE|N||held
R7|RECOMPUTE|N||held
R8|RECOMPUTE|N||held
R9|RECOMPUTE|N||held
R10|RECOMPUTE|N||held
R11|RECOMPUTE|N||held
R12|RECOMPUTE|N||held
R13|RECOMPUTE|N||held
R14|RECOMPUTE|T|A5|the cells for g: 15 and 6 are t-based, the normal approximation gives 12 and 3 (own_checks/g_cells_check_output.txt)
R15|RECOMPUTE|N||held
R16|RECOMPUTE|N||held; the reader's label complaint was its own misreading (see C12)
R17|RECOMPUTE|T|A7|the resting potential behind the 4 to 7 fold stated; 5.4 to 10.1 for the control resting potential, reader's recomputation
R18|RECOMPUTE|N||held
R19|RECOMPUTE|N||no conflict
N1|NEEDS|L||mouse line, supplier, breeding
N2|NEEDS|L||PV and SST reporter lines or staining
N3|NEEDS|L||NMDAR compounds
N4|NEEDS|L||GABA-A and GABA-B antagonists
N5|NEEDS|L||perampanel, same-pocket tool and competitive antagonist: supplier and legal status are the laboratory's
N6|NEEDS|L||release-reducing method
N7|NEEDS|L||AMPAR isolation method
N8|NEEDS|L||gramicidin perforation protocol
N9|NEEDS|L||burst platform and filter code
N10|NEEDS|L||stimulator, rig, slice thickness
N11|NEEDS|L||chambers for 35 degrees and long recordings
N12|NEEDS|L||long baselines
N13|NEEDS|L||110 to 305 minute recordings
N14|NEEDS|L||slice yield per animal
N15|NEEDS|L||whole-cell in P13 to P17 pups
N16|NEEDS|L||evoked IPSC recording
N17|NEEDS|L||the papers and their supplements: a handover-bundle item
N18|NEEDS|L||mEPSC isolation
N19|NEEDS|L||NMDAR neutrality isolation
N20|NEEDS|L||passive-property protocol
N21|NEEDS|T|A2|two stimulus protocols in one slice stated in the addendum section 4
N22|NEEDS|L||data format
N23|NEEDS|L||mixed-model software
N24|NEEDS|L||the pilot
N25|NEEDS|L||age to the day, sex, litter
CL1|CLINICAL|N||disclaimer
CL2|CLINICAL|N||in vitro durations, not an exposure of a person
CL3|CLINICAL|N||statements of what the result would not show
CL4|CLINICAL|N||explicit non-recommendation
CL5|CLINICAL|N||the compound is named as a laboratory tool
CL6|CLINICAL|N||published precedent, no recommendation
CL7|CLINICAL|N||dose-response of the burst in the slice
CL8|CLINICAL|N||interpretive label of a slice result
V1|VERIFIED_BLOCK|T|A2|one definition of g
V2|VERIFIED_BLOCK|T|A2|the field slope in the burst slice is primary
V3|VERIFIED_BLOCK|T|A2|the same slice is required, whole-cell as corroboration
V4|VERIFIED_BLOCK|L||the stability criterion and the read times: the text now requires the laboratory to pre-state them
V5|VERIFIED_BLOCK|T|R2|the Mg is the laboratory's measured one
V6|VERIFIED_BLOCK|T|A2|per-slice point estimate rule with the interval reported (default, UNCONFIRMED)
V7|VERIFIED_BLOCK|D|G1|whether 0.9 is reached with the clinical-class compound in P13 to P17 slices at 35 degrees is unmeasured
V8|VERIFIED_BLOCK|T|A2|mEPSC in step defined as comparable fractional reduction in separate cells
V9|VERIFIED_BLOCK|D|G1|g in the GABA-blocked slices: not verified anywhere; part of the same pilot
V10|VERIFIED_BLOCK|T|A2|a rule for evoked responses coinciding with a burst required of the laboratory
V11|VERIFIED_BLOCK|L||the slope window is the laboratory's choice
O1|OWN|T|A1|found by me before the delegate and by the delegate (Q1, C1)
O2|OWN|T|R2|found by both; the direction (the brief was wrong, the addendum right) found by me from the held note, not by the reader
O3|OWN|T|A5|my pre-registered reading was wrong (11 is 9 bursting converted); the reader also read it wrong; the real defect is the unstated reference
O4|OWN|T|A2|found by both (C6)
O5|OWN|D|G1|found by both (V1 to V11)
O6|OWN|T|R1|found by both (C28)
O7|OWN|L||found by both (N5, N6, T21)
O8|OWN|T|R3|found by both (T33); the identifier resolved by me (PMID 40994429)
O9|OWN|D|G1|found by me only: the held audit of the same-pocket tool gives 80.5 and 89 percent at the exposure used and about 94 at the top of a curve (n = 3), so the addendum word near-complete was wrong
""".strip().splitlines()

CODE = {"T": T, "D": D, "L": L, "N": N}
rows = []
for line in ROWS:
    item, lst, cls, link, note = line.split("|", 4)
    rows.append({"item": item, "list": lst, "class": CODE[cls], "link": link, "note": note})
with open("CLASSIFICATION.tsv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["item", "list", "class", "link", "note"], delimiter="\t")
    w.writeheader()
    w.writerows(rows)

def count(sel):
    c = collections.Counter(r["class"] for r in sel)
    n = len(sel)
    return n, {k: c[k] for k in (T, D, L, N)}, "text-repair share %.0f%%" % (100 * c[T] / n)

delegate = [r for r in rows if r["list"] != "OWN"]
no_recompute = [r for r in delegate if r["list"] != "RECOMPUTE"]
print("delegate items, all lists with recompute rows:", count(delegate))
print("delegate items without recompute rows (133 + 11 verified-block):", count(no_recompute))
five = [r for r in rows if r["list"] in ("QUESTIONS", "TERMS", "CONFLICTS", "NEEDS", "CLINICAL")]
print("the five lists only (133):", count(five))
print("per list:", {k: v for k, v in collections.Counter(r["list"] for r in rows).items()})
print("design-gap links:", sorted({r["link"] for r in rows if r["class"] == D}))
print("repair ids:", sorted({r["link"] for r in rows if r["class"] == T}))
