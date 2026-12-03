#!/usr/bin/env python3
"""Apply the corrections that follow the blind reader's report (ADV-401). Each replacement asserts its old text exists."""
import sys
p = sys.argv[1]
s = open(p).read()
R = [
 ("| [E:F1c] none; V is not an outcome of the allele; P1 stays UNMEASURED | [N] none; RP-015 stays waiting | [P:A380] repair the controls (first-exonic-base pair, 2-nt series, no-RT lane) and repeat |",
  "| [P:F1c,T365] none; V is not an outcome of the allele; P1 stays UNMEASURED | [N] none; RP-015 stays waiting | [P:A380] repair the controls (the c.516+1G>A positive control and wild-type band that define V, then the first-exonic-base pair, 2-nt series, no-RT lane) and repeat (inference) |"),
 ("P1 becomes MEASURED in that host only; it releases the protein follow-on only if NORMAL in both hosts with all controls passed; P2 and P5 unchanged |",
  "P1 becomes MEASURED in that host only; it releases the protein follow-on only if NORMAL in both hosts with all controls passed; P2 and P5 unchanged (inference) |"),
 ("| [E:T372] RP-015 gains a G137E arm and drops class E; RP-057/058 run their G137E arm; RP-055 keeps its G137E half; RP-024/059/026/054 reach G137E only through the unmeasured step \"a folded protein is inert per molecule\"; RP-054b direction undefined until docking is read per allele; nothing closes |",
  "| [P:T372,B391] if released (NORMAL in both hosts): RP-015 gains a G137E arm and drops class E; RP-057/058 run their G137E arm; RP-055 keeps its G137E half; RP-024/059/026/054 reach G137E only through the unmeasured step \"a folded protein is inert per molecule\"; RP-054b direction undefined until docking is read per allele. If NORMAL in one host only: nothing is released and the arms stay held (inference). Nothing closes |"),
 ("| [P:T365] matched-expression panel with a G137E arm (rank 4, same bench); if one host only, the second neural-lineage host (ADV-391 14.2) |",
  "| [P:T365,B391] matched-expression panel with a G137E arm (rank 4 of ADV-365, run after rank 1 on the same bench); if one host only, the second host of neural lineage (ADV-391 section 14.2) |"),
 ("| [P:B369] N in both hosts, then aberrant RNA in patient tissue (tissue-specific splicing; the minigene \"does not show\" it) |",
  "| [P:B369,T365] N in both hosts, then aberrant RNA in patient tissue (the brief lists splicing in neurons or another cell type among what N does not show; ADV-365 says normal RNA would not exclude tissue-specific splicing); that this would be the surprise is inference |"),
 ("so it also tests the 138 against 212 numbering (N6) |",
  "so it may also bear on the 138 against 212 numbering (N6; inference: N6 names the PDF junction or another transcript-level source as the rejecting observation) |"),
 ("| [P:A380] an endogenous-allele arm for the NMD question (the minigene cannot test it; none designed); the RP-037 G137E cell decision |",
  "| [P:A380,T372] an endogenous-allele arm for the NMD question (ADV-380: the minigene cannot test it, endogenous arm unconfirmed); the RP-037 G137E cell decision (ADV-372 left it ABSENT) |"),
 ("| [E:F1f] S at 50 percent or more of the spliced product (my 0.15): the low predictor score then carries no information in this class |",
  "| [P:F1f] skipping or cryptic product at 50 percent or more of the spliced product (my 0.15): the low predictor score then carries no information in the acceptor-first-base class |"),
 ("| [P:B391] only after the 226/228 series resolves the 2-nt pair; without it C reads as N |",
  "| [P:B391] only after the 2-nt standard series (ADV-391 14.3 item 2) resolves the 2-nt pair; without it C may read as N (inference) |"),
 ("| [P:B369] \"other\" caused by the wild-type construct itself (the run is then unreadable) |",
  "| [P:B369,F1c] a wild-type construct with aberrant products of its own: the brief reads the run as unreadable, which ADV-381's definition would score as V, not O |"),
 ("| [P:B369] P1 aberrant, product unknown (intron retention, other cryptic site, several events) |",
  "| [P:F1c] P1 aberrant, product unknown (intron retention, other cryptic site, several events with none largest by a factor of 1.5) |"),
 ("the platform (36 of 42 knockout slices burst; premises P7 and P12, one laboratory lineage) is not reproduced in other hands |",
  "the platform (36 of 42 knockout slices burst) is not reproduced in other hands, so P7 stays single-laboratory (premise P12 names the one lineage) |"),
 ("| **A** pyramidal NAM-sensitive fraction at or below 25 percent, GluN2A fraction larger [0.37] |",
  "| **A** pyramidal NAM-sensitive fraction at or below 25 percent, GluN2A fraction larger [0.37] (categories as defined in [E:F2c]) |"),
 ("| [P:B373] A with E_GABA at or above the resting potential (my 0.25): every burst reading becomes conditional |",
  "| [P:B373,F2f] A together with E_GABA at or above rest or heterogeneous (the E_GABA sub-forecast is 0.25 on its own, not a joint probability): every burst reading becomes conditional |"),
 ("RP-024's NAM arm stays without a cell-type argument; RP-059 reopens toward the GluN2B-carried reading |",
  "[N] RP-024's NAM arm stays without a cell-type argument and RP-059 tilts toward a GluN2B-carried reading |"),
 ("| [P:T365] RP-024 NAM arm leads; RP-019 gains PV-identified physiology (its resume condition); one of ADV-355's three falsifications is not met |",
  "| [P:T365,RP] the pattern supports a GluN2B-sensitive time component (RP-024's NAM arm gains weight); RP-019's resume condition names PV-identified physiology, which the PV and SST fractions supply; one of the three falsifications listed for rank 2 (ADV-355) is not met |"),
 ("| [P:B382] AMPAR Stage 1 becomes the informative arm when A to C fail |",
  "| [P:A382,B382] A to C do not discriminate the AMPAR question (ADV-382 decision 4) and no AMPAR prediction is written for \"none fits\" (ADV-382 section 3), so Stage 1 is read without a panel-based prior (inference) |"),
 ("| [P:B382] P9 becomes the first Wwox measurement; RP-045 resume condition (i) is met (frozen entry untouched); burst readings stand |",
  "| [P:A382,RP] P9 becomes the first Wwox measurement; RP-045 resume condition (i) is met (frozen entry untouched); burst readings stand (inference) |"),
 ("(prior 0.6, with partial reduction) | [P:A382] abolition alone does not discriminate (it also follows from lost unblocking); RP-016 and RP-024 AMPAR rationale stays |",
  "(prior 0.6 for reduction or abolition) | [P:B382,A382] abolition alone does not discriminate (it also follows from lost unblocking); RP-024 gains an AMPAR arm design and RP-016 is untouched (ADV-382), so the AMPAR rationale stays open (inference) |"),
 ("prior 0.3) | [E:B382] ends the AMPAR hypothesis for this phenotype (not for seizures in a person); NMDAR or GluN2B arm leads; the burst source is GABA, coupling or intrinsic |",
  "prior 0.3 for partial persistence) | [P:B382,A382] with the block verified, NMDAR-neutrality and passive-property controls passed and the NMDAR antagonist abolishing the survivors, it ends the AMPAR hypothesis for this phenotype (not for seizures in a person); [N] the NMDAR or GluN2B arm then leads; the burst source is GABA, coupling or intrinsic |"),
 ("| [E:B382] the direction is ended; a rise that vanishes under GABA block is the Maheshwari-type pattern | [N] none | [E:B382] |",
  "| [P:B382,A382] a rise at every level ends the direction; a rise that vanishes under GABA block is the Maheshwari-type pattern (E3 reading); this map does not say which applies | [N] none | [P:B382] |"),
 ("| [P:T365] P4 (stage): a phospho-pattern difference exists before onset in that line (phosphorylation is not activity); P8 if the neuron-normalised sterol marker passes; P10: a primary block exists, not \"one or two\" (that needs A2 and A4: ADV-380) |",
  "| [P:T365,B390] P4 (stage): a phospho-pattern difference exists before onset in that line (phosphorylation is not activity); P8 if the neuron-normalised sterol marker passes; P10 only if the OPC log-DI readout is the one that passes: then a primary block exists, not \"one or two\" (that needs A2 and A4: ADV-380) |"),
 ("RP-017 resume condition (measured neural Wwox-product datum) moves [N]",
  "RP-017 is not moved by a phospho-readout (its resume text asks for a neural Wwox-product datum or a separation of signal, composition and contact) [N]"),
 ("[P:T372] the P47T line carries video-EEG and RNA but no GSK-3, Akt or sterol measure |",
  "[P:T375] the P47T line carries video-EEG and RNA but no slice, GSK-3 or Akt measurement and no sterol measurement beyond the RNA contrast |"),
 ("| [P:B390] Stage 1 is 76 animals from about 23 litters; no calendar stated, [N] breeding-bound |",
  "| [P:B390] Stage 1 is 76 animals from about 23 litters of the conditional cross (brief section 4); no calendar stated, breeding-bound (inference) |"),
 ("P4, P8 and P10 stay UNMEASURED at this stage |",
  "P4 and P8 stay UNMEASURED and P10 UNTESTED at this stage |"),
 ("| [P:F3f] RP-054 reads as cause-versus-consequence; JAK and GSK-3 compounds fall to symptom-level probes for this stage; [N] the soticlestat line is Codex-owned and is not contacted |",
  "| [P:F3f,B390] RP-054 reads as cause-versus-consequence; JAK and GSK-3 compounds fall to symptom-level probes as a premise for this stage and line only (absence at other ages or in the null is not shown: brief section 10) |"),
 ("| [E:B390] read A1 against A2 |", "| [P:B390] read A1 against A2 when post-onset arms are run (the brief's table needs A1, A2 and A4) |"),
 ("[P:F3f] a seizure before P7 to P8 in the germline null moves P6 (premise C2): the window is earlier than assumed |",
  "[P:F3f,T365] a seizure before P7 to P8 in the germline null bears on premise P6 and contradiction C2 of ADV-365: the window is earlier than assumed |"),
 ("| [P:T372] G137E joins the protein-null classes and the null-line slice evidence reaches it with a shortened transfer step;",
  "| [P:T372] if skipping is complete (partial: the arms narrow), G137E joins the protein-null classes and the null-line slice evidence reaches it with a shortened transfer step;"),
 ("| [N] a PRESENT sterol readout in the null is expected to differ in sign from a folded-allele line |",
  "| [N] a PRESENT sterol readout in the null may differ in sign from a folded-allele line (one held knock-in contrast; not an expectation) |"),
 ("[N] nothing class-specific before onset in the null-like class; JAK and GSK-3 lines become symptom-level probes for all null-like alleles, G137E included; the class question reduces to null-like against Q230P (unmeasured, P2) |",
  "[N] nothing is shown before onset in the line that was run; whether the same holds for other null-like alleles, G137E included, is not shown (brief section 10); the class question stays null-like against Q230P (unmeasured, P2) |"),
 ("loses its subunit route at this age if bursts are GluN2A-carried; the sterol arm and the NAM arm then separate | [N] a tension between two held lines, not a refutation |",
  "loses its subunit route only if the sterol difference persists to P13 to P17 (the cohort reads before onset, the slices at P13 to P17: different ages) | [N] a tension between two held lines at different ages, not a refutation |"),
 ("| **R1 V or R2 V or R3 UNINFORMATIVE with anything** | [N] the void measurement leaves its premise as it was; the other two cannot be read by class |",
  "| **R1 V, R2 V or R3 UNINFORMATIVE** | [N] R1 V leaves the G137E arms unreleased, so R2 and R3 cannot be read for the G137E class; R2 V or R3 UNINFORMATIVE leaves its own premises as they were and forms no combination |"),
 ("RP-015 lead sentence, class E of the lever table, the \"two alleles, two drugs\" argument [E:T372];",
  "RP-015 (a next_action lead sentence is already proposed in ADV-365 section 6), class E of the lever table, the \"two alleles, two drugs\" argument [P:T372,T365];"),
 ("RP-015 and RP-057/058 mandate wording \"G137E arm only after the RNA outcome\" becomes active (ADV-365 section 6.5) [P:T365].",
  "the RP-057/058 mandate wording \"G137E arm only after the RNA outcome\" (ADV-365 section 6, item 5) becomes active [P:T365]."),
 ("5. Every readable outcome: one dated reference-class line each (RNA outcome joins the control table; slice and pup results are the first points of their kind) [E:F1f].",
  "5. Every executed measurement: a new reference-class entry (ADV-381 section 5; the RNA outcome joins the control table) [E:F5]."),
 ("the sentence \"can end the one-versus-two-block question\" (ADV-380 proposal 3;",
  "the sentence about the one-versus-two-block question (ADV-380 proposal 3;"),
]
for a, b in R:
    if a not in s:
        sys.exit('MISSING: ' + a[:80])
    s = s.replace(a, b)
edge = """## 5b. Cases the main tables do not repeat, each with an owner

- RNA, first-exonic-base control or 2-nt series fails: that host cannot release a normal, and the result is reported as host-dependent [E:B391]. UNDECIDED (exactly one positive preparation): three more preparations, then a call [E:B391]. No product from the variant construct while the wild type works: exon 5 is not recognised, read as skipping if exon 5 is absent from the cDNA [E:B369].
- Slice, AMPAR block not verified, or the complete-block control not reproducing the platform: unresolved, ends nothing [E:B382]; sessions where the control fails are not read [E:B373].
- Pup, an event recorded before harvest in a pre-seizure arm: the animal moves to the post-onset class and the arm follows the 5-pair rule; suppression criterion not met: one versus two blocks is not settled [E:B390].

"""
assert "## 6. Limits" in s
s = s.replace("## 6. Limits", edge + "## 6. Limits")
open(p, 'w').write(s)
print('applied', len(R), 'replacements + edge-case block')
