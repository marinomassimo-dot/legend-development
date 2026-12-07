#!/usr/bin/env python3
"""Builds spec.json for manifest_scaffold.py (P372, PMID 36498839). Run with: python3 -I build_spec.py <outdir>.
Body snippets are exact sentences from the JATS body; figure entries are visual attestations bound to the inspected image hash."""
import json, sys
from pathlib import Path

XML = "files/fulltext/PMID36498839_Lin2022_PMC.xml"
A = "files/fulltext/PMID36498839_assets/"
FIG = {n: f"{A}ijms-23-14510-g00{n}.jpg" for n in range(1, 8)}
SUPP = [f"{A}supp_pages/s-{i:02d}.jpg" for i in range(1, 16)]
SUPP_PDF = A + "ijms-1941526-supplementary.pdf"
ATT = "[figure attestation - pixels cannot be quote-matched] "

entries = []
ids = {}


def body(key, prop, snippet, anchor, rel="text_only"):
    ids[key] = len(entries)
    entries.append({"proposition": prop, "snippet": snippet, "anchor": anchor, "surface": "body",
                    "artifact": XML, "panel_text_relation": rel})


def fig(key, prop, att, anchor, art, rel="panel_only", **extra):
    ids[key] = len(entries)
    e = {"proposition": prop, "snippet": ATT + att, "anchor": anchor, "surface": "figure",
         "artifact": art, "panel_text_relation": rel, "found_or_sought": "found"}
    e.update(extra)
    entries.append(e)


# ---------------- body locators ----------------
body("inj10", "Fig 3 design, mouse (3xTg, 10 months at injection), Zfra4-10 vs PBS tail vein, once a week for 4 weeks (Results).",
     "3xTg mice received tail vein injections of PBS (sham control) or Zfra4-10 peptide (2 mM in 100 μL PBS) once per week for 4 consecutive weeks, followed by resting for another week.",
     "Results 2.3, para 1")
body("n10", "Fig 3 sample size stated in Results: 10 mice per arm (unit: mice), with the arms named sham and control.",
     "Zfra vs. control experiments; sham: n = 10; control: n = 10",
     "Results 2.3, para 4")
body("n5", "Methods give five 10-month-old 3xTg mice for the Zfra-restoration experiment (unit: mice), against n = 10 in Results and the Fig 3 legend.",
     "five 10-month-old 3xTg mice (body weight: 31~35 g) received four consecutive injections of Zfra4–10 solution (2 mM in PBS, 100 μL each injection) via the tail veins on a weekly basis",
     "Methods 4.4, para 2")
body("inj3m_methods", "Fig 4 schedule in Methods: 3 weekly injections from 3 months of age (3xTg mice).",
     "3-month-old 3xTg mice received Zfra4-10 peptide or PBS via tail vein injections once per week for 3 consecutive weeks.",
     "Methods 4.4, para 3")
body("inj3m_results", "Fig 4 schedule in Results: 4 weekly injections from 3 months of age (3xTg mice); disagrees with Methods and the Fig 4 legend (3 weeks).",
     "3-month-old 3xTg mice received Zfra4-10 peptides via tail vein injections once per week for 4 consecutive weeks.",
     "Results 2.4, para 1")
body("stm_p06", "Fig 4A short-term memory: Results state the ANOVA was p = 0.06 (not significant) for Zfra-treated 3xTg mice against decline.",
     "However, Zfra-treated mice did not show memory decline in novel ORT (Figure 4A, p = 0.06 ANOVA).",
     "Results 2.4, para 2")
body("fig5label", "Results 2.4 cites Figure 5A for the 3xTg control decline; Figure 5 is the Wwox heterozygote experiment (text label error).",
     "In the short-term memory task, the control mice tended to have age-related decline in novel ORT (Figure 5A).",
     "Results 2.4, para 2")
body("het_behav", "Heterozygote behaviour claim, Wwox+/- vs +/+ mice at 10 months (novel object recognition, short- and long-term; Morris water maze): text says wild type significantly better in both short- and long-term memory.",
     "In both short- and long-term memory analyses, wild-type mice performed significantly better than heterozygous Wwox mice, suggesting that WWOX plays a critical role in the maintenance of non-spatial and spatial memory (Figure 5A,B)",
     "Results 2.5, para 1")
body("het_tpc6a", "Hippocampal TPC6A-delta IHC, 10-month-old wild type vs Wwox+/- (text says 10 months; Fig 5C legend says 11 months).",
     "the 10-month-old wild-type mice had significantly reduced amounts of TPC6AΔ in the hippocampus compared to the heterozygous Wwox mice, as determined by immunohistochemistry (Figure 5C)",
     "Results 2.5, para 1")
body("cortex_sig", "Cortex IHC at 11 months, Wwox+/- vs +/+: significant increase for pS35-TPC6A-delta and SH3GLB2; the text assigns SH3GLB2 to Figure 6C.",
     "Significant increases in protein aggregates such as pS35-TPC6AΔ (Figure 6A) and SH3GLB2 (Figure 6C) were observed in the cortex of 11-month-old heterozygous mice.",
     "Results 2.6, para 2")
body("cortex_ns", "Cortex IHC at 11 months: pS37-TIAF1, TIAF1, wild-type TPC6A and pT181-Tau not significantly increased in the heterozygote.",
     "Aggregation of pS37-TIAF1, TIAF1, wild-type TPC6A, and pT181-Tau were not significantly increased",
     "Results 2.6, para 2")
body("pt12_agg", "pT12-WWOX aggregates in cortex of 11-month-old Wwox+/- but not wild-type mice.",
     "In stark contrast, pT12-WWOX aggregates or plaques were shown in the cortex of 11-month-old heterozygous Wwox mice, but not in the wild-type mice (Figure 7C).",
     "Results 2.7, para 2")
body("pt12_suff", "Sufficiency inference drawn from the pT12-WWOX IHC (mouse cortex, 11 months): phosphorylation at T12 is said to be sufficient to cause aggregation; no manipulation of T12 is reported.",
     "The data suggest that increased phosphorylation at T12 is sufficient to cause WWOX to undergo aggregation.",
     "Results 2.7, para 2")
body("py33", "pY33- and pY287-WWOX immunointensity increased in Wwox+/- cortex (11 months) by IHC.",
     "Increased phosphorylation of WWOX at Y33 and Y287 was observed in the cortex of heterozygous Wwox mice, as reflected by increased immunogenicity for these proteins (Figure 7A,B).",
     "Results 2.7, para 1")
body("mpp_design", "Design: human neuroblastoma SK-N-SH cells, MPP+ 24 h, non-reducing SDS-PAGE and Western blot.",
     "Neuroblastoma SK-N-SH cells were treated with various doses of MPP+ in vitro for 24 h at 37 °C.",
     "Results 2.2, para 2")
body("mpp_tpc6a", "Fig 2C text: TPC6A-delta polymerisation from 62.5 uM MPP+ rising at 125 and 250 uM (SK-N-SH, non-reducing PAGE, band-level reading, no quantification in Fig 2).",
     "followed by gradual increase in polymerization at 125 and 250",
     "Results 2.2, para 2")
body("mpp_s", "Text on the supplementary MPP+ quantification: APP unchanged; pY33-WWOX suppressed and Abeta increased, citing Figures S1 and S2.",
     "MPP+ had no apparent effect on APP expression (Figures S1 and S2). However, MPP+ significantly suppressed the expression of pY33-WWOX, and yet significantly increased the expression of Aβ (Figures S1 and S2)",
     "Results 2.2, para 2")
body("upreg", "Discussion statement that MPP+ upregulates TPC6A-delta (SK-N-SH, 24 h).",
     "By treating neuroblastoma SK-N-SH cells with neurotoxin MPP+, upregulation and aggregation of TPC6AΔ, along with aggregation of TIAF1, SH3GLB2, Aβ, and tau occurred.",
     "Discussion, para 3")
body("mef1a", "Fig 1A text: Wwox knockout MEF show elevated aggregated TIAF1 while wild-type TPC6A and JNK1 stay relatively unchanged (mouse embryonic fibroblasts, one blot).",
     "the Wwox knockout cells exhibited intracellularly elevated levels of aggregated TIAF1, whereas the levels of wild-type TPC6A and JNK1 remained relatively unchanged",
     "Results 2.1")
body("mef1c", "Fig 1C text names TGF-beta2 (the Fig 1 legend names TGF-beta1 for panel C).",
     "TGF–β2 increased the polymerization during treatment for 1 h (Figure 1C).",
     "Results 2.1")
body("ab_validation", "Methods state the pT12-WWOX antibody was characterised by Western blotting and peptide blocking 'as previously described'; no blocking experiment is reported in the article or its supplement.",
     "The generated antibody was characterized by Western blotting and peptide blocking, as previously described [61].",
     "Methods 4.3")
body("stats", "Stated statistics: two-tailed t-test for IHC protein expression; Mann-Whitney for behaviour (a different test from the ANOVA/Bonferroni in the legends).",
     "a two-tailed unpaired t-test (protein expression in immunohistochemistry)",
     "Methods 4.8")
body("fields", "IHC quantification unit: pictures per microscopic field (10 per field); animals vs fields as the n is not stated.",
     "Microscopy was carried out, and 10 pictures per microscopic field were taken (OLYMPUS BX51 Microscope).",
     "Methods 4.7")
body("peptide", "Peptide identity: Zfra4-10 is the 7-residue RRSSSCK.",
     "The Zfra4–10 (RRSSSCK) peptide was synthesized by Genemed Synthesis (San Antonio, TX, USA).",
     "Methods 4.2")
body("dose", "Peptide dose in Methods: diluted to 1-4 mM in 100 uL PBS for tail vein injection (Results and 4.4 state 2 mM).",
     "the peptide stock solution was freshly diluted to 1–4 mM in 100 μL degassed phosphate-buffered saline (PBS)",
     "Methods 4.2")
body("zfra_wwox_deg", "Discussion: Zfra binds WWOX and this may accelerate WWOX degradation (relevant to any WWOX-deficient use of the peptide; stated as a possibility, not tested here).",
     "Zfra binds WWOX to the N- and C-terminal domains of WWOX, and this may lead to acceleration of the degradation of WWOX",
     "Discussion, para 5")
body("therapy", "Discussion claim that Zfra4-10 can be used for therapy and prevention of age-related AD.",
     "Zfra4-10 peptide can be used for both therapy and prevention of age-related AD.",
     "Discussion, para 1")
body("trial", "Discussion states a clinical trial of Zfra has been planned (no registry id, no reference).",
     "Indeed, a clinical trial for Zfra in has been planned in the near future.",
     "Discussion, para 1")
body("pt12_open", "Authors state it is not established whether pT12-WWOX aggregation induces TPC6A-delta polymerisation.",
     "whether pT12-WWOX aggregates induce TPC6AΔ polymerization remains to be established",
     "Discussion, para 8")
body("concl", "Conclusion that Zfra4-10 retards age-dependent neurodegeneration in 3xTg mice (behaviour readouts only in this paper).",
     "The first critical discovery in this study is that the Zfra4-10 peptide effectively retards age-dependent neurodegeneration in 3xTg mice",
     "Conclusions, para 1")
body("patent", "Patent on the intervention evaluated is listed under section 6.",
     "Nan-Shan Chang and Yu-Min Kuo. Method for treating Alzheimer’s disease and a method for downregulating protein aggregation in the brain. U.S. patent #10344065. 6 March 2018.",
     "Section 6, Patents")

# ---------------- figure locators ----------------
fig("f1a", "Fig 1A, mouse embryonic fibroblasts Wwox+/+ vs -/-, +/- TGF-beta1 5 ng/mL 1 h, reducing SDS-PAGE: TPC6A, TIAF1, JNK1 blots with a printed '% Increase in expression' row (TPC6A 0, -0.1, 2.7, 7.4; TIAF1 0, 2.1, 31, 44; JNK1 0, 1.3, 1, 20; unit %, one blot, no n or error bar). TIAF1 bands visibly stronger in -/-; TPC6A change small.",
    "Fig 1A has three blots (TPC6A, TIAF1, JNK1) with four lanes each (+/+ and -/-, minus and plus TGF-b1) and a row labelled '% Increase in expression' reading 0, -0.1, 2.7, 7.4 (TPC6A), 0, 2.1, 31, 44 (TIAF1) and 0, 1.3, 1, 20 (JNK1); no n, error bar or statistic.",
    "Figure 1, panel A; native JPEG inspected", FIG[1], "text_confirmed_by_panel")
fig("f1bc", "Fig 1B-C, MEF: NFT blot Wwox+/- vs -/- with TNF-alpha (printed % increase 0, 3.1, 20, 21) and TPC6A oligomer ladder (TPC6A)2/3/4 in cytosol vs nucleus +/- TGF-beta2 (printed % 0, 17, 23, 35); panel C label says TGF-beta2, the legend says TGF-beta1; the tubulin bands of the nuclear lanes are visibly weaker than the cytosol lanes.",
    "Fig 1B shows an NFT blot with '% Increase in expression' 0, 3.1, 20, 21 and an alpha-tubulin strip; Fig 1C shows cytosol and nucleus lanes with TGF-b2 minus/plus, a (TPC6A)4/(TPC6A)3/(TPC6A)2/TPC6A ladder, values 0, 17, 23, 35 and a tubulin strip whose nuclear lanes are fainter than the cytosol lanes.",
    "Figure 1, panels B-C; native JPEG inspected", FIG[1], "panel_qualifies_text",
    qualifies=None, qualifies_needle="TGF–β2 increased the polymerization during treatment for 1 h")
fig("f2", "Fig 2A-E, human SK-N-SH, MPP+ 0/62.5/125/250 uM 24 h, non-reducing 6% PAGE, two repeats (legend), representative blot only, no quantification: SH3GLB2 band (~70 kDa) rises with dose; TIAF1 bands visible only at 250 uM; TPC6A-delta bands near 130, 70-80 and 45 kDa, the ~130 band stronger at 125 and 250; pS35 bands at 125-250; tubulin slightly stronger in 125 and 250 lanes. The monomeric TPC6A-delta (17 kDa) lies below the lowest marker (40 kDa).",
    "Fig 2 has five blots over four MPP+ doses (0, 62.5, 125, 250 uM): SH3GLB2 (A), TIAF1 (B), TPC6A-delta (C), pS35-TPC6A-delta (D) and tubulin (E), with arrowheads on higher-molecular-weight bands, a size key, and no quantification or error bar; the lowest marker is 40 kDa.",
    "Figure 2, panels A-E; native JPEG inspected", FIG[2], "text_confirmed_by_panel")
fig("f3a", "Fig 3A, 3xTg mice 10 months old, PBS vs Zfra4-10 (legend n = 10 per arm), novel object recognition, % exploration time, bars with error bars and no individual points: acquisition ~49 vs ~51; short-term (2 h) ~52 vs ~72 (*); long-term (24 h) ~50 vs ~64 (*).",
    "Fig 3A has three bar charts, PBS (black) against Zfra4-10 (white): acquisition about 49 and 51 with no mark, short-term memory about 52 and 72 with one asterisk, long-term memory about 50 and 64 with one asterisk; no individual data points.",
    "Figure 3, panel A; native JPEG inspected", FIG[3], "text_confirmed_by_panel")
fig("f3b", "Fig 3B, same 3xTg cohort: escape latency (s) days 1-4 (PBS ~105 s vs Zfra ~75 s on day 3 ***, day 4 **) and target-quadrant probe (PBS ~35% with a large error bar vs Zfra ~64%, ***).",
    "Fig 3B has a learning curve of escape latency in seconds over days 1 to 4 with PBS above Zfra4-10 on day 3 (three asterisks) and day 4 (two asterisks), and a probe bar chart of % time in target quadrant, PBS about 35 and Zfra4-10 about 64 (three asterisks).",
    "Figure 3, panel B; native JPEG inspected", FIG[3], "text_confirmed_by_panel")
fig("f4a", "Fig 4A, 3xTg mice treated from 3 months, tested at 3, 6, 9 months (legend n = 5 per group); bars 1-3 control, 4-6 Zfra: acquisition ~47-54; short-term control ~48, 45, 41 vs Zfra ~52, 51 (*), 48 (*); long-term control ~52, 45, 38 vs Zfra ~53, 57 (*), 59 (**). Zfra short-term bars sit near 50%.",
    "Fig 4A has acquisition, short-term and long-term bar charts with bars 1-3 (control, 3, 6, 9 months) and 4-6 (Zfra, 3, 6, 9 months); short-term Zfra bars at 6 and 9 months carry one asterisk each at about 51 and 48; long-term Zfra bars carry one asterisk (6 months, about 57) and two (9 months, about 59).",
    "Figure 4, panel A; native JPEG inspected", FIG[4], "panel_qualifies_text",
    qualifies=None, qualifies_needle="Zfra-treated mice did not show memory decline in novel ORT")
fig("f4b", "Fig 4B, same 3xTg cohort: escape latency days 1-4 (day 3 ***, day 4 **) and probe PBS ~40% vs Zfra ~67% (**); bar fill colours are swapped relative to Fig 4A.",
    "Fig 4B has a learning curve with PBS above Zfra4-10 at day 3 (three asterisks) and day 4 (two asterisks) and a probe chart of % time in target quadrant, PBS about 40 and Zfra4-10 about 67 (two asterisks).",
    "Figure 4, panel B; native JPEG inspected", FIG[4], "text_confirmed_by_panel")
fig("f5a", "Fig 5A, Wwox+/- (bars 1-2) vs Wwox+/+ (bars 3-4) at 3 and 10 months, novel object recognition: short-term ~58, 49, 63, 61 with no significance mark; long-term ~69, 49, 75, 63 with a single asterisk over the 10-month wild-type bar; acquisition ~54-60. The text says wild type is significantly better in both short- and long-term memory.",
    "Fig 5A short-term memory bars 1 to 4 (3-month and 10-month Wwox+/-, then 3-month and 10-month Wwox+/+) read about 58, 49, 63 and 61 and carry no asterisk; long-term memory bars read about 69, 49, 75 and 63 with one asterisk above bar 4.",
    "Figure 5, panel A; native JPEG inspected", FIG[5], "text_contradicted_by_panel",
    contradicts=None, contradicts_needle="wild-type mice performed significantly better than heterozygous Wwox mice")
fig("f5b", "Fig 5B, Wwox+/- vs +/+ mice: learning curve (y-axis mislabelled '% Exploration time'; escape latency in other panels is in seconds), day 3 (*), day 4 (***); probe time in target quadrant het ~37% vs wild type ~53% (**), printed n = 5 (the legend says n = 20 for the probe).",
    "Fig 5B has a learning curve whose y-axis reads '% Exploration time' with stars at day 3 (one) and day 4 (three), and a probe chart, Wwox+/- about 37 and Wwox+/+ about 53 (two asterisks), with 'n = 5' printed on the panel.",
    "Figure 5, panel B; native JPEG inspected", FIG[5], "panel_only")
fig("f5c", "Fig 5C, hippocampus DAB IHC for TPC6A-delta, wild type vs Wwox+/- (legend: 11 months, n = 20, 200x): plaques per microscopic field het ~13 vs wild type ~8 (**); the wild-type bar is not zero; representative wild-type micrographs show no obvious plaques; the unit of n = 20 is not stated.",
    "Fig 5C shows hippocampal micrographs of wild type and Wwox+/- with a red dashed box on the het image and a bar chart of '# Plaques' with Wwox+/- about 13 and Wwox+/+ about 8 and two asterisks.",
    "Figure 5, panel C; native JPEG inspected", FIG[5], "text_confirmed_by_panel")
fig("f6ae", "Fig 6A and 6E, cortex IHC at 11 months, Wwox+/+ vs +/- (plaques per field, Student's t): A pS35-TPC6A-delta wild type ~1.2 (~10 dots) vs het ~6.3 (~11 dots), *p<0.05; E SH3GLB2 ~1.4 (5 dots) vs ~9.8 (5 dots), **p<0.001. SH3GLB2 is panel E, not C.",
    "Fig 6A pS35-TPC6A-delta shows about ten wild-type dots (mean about 1.2) and eleven Wwox+/- dots (mean about 6.3) with '*p<0.05'; Fig 6E SH3GLB2 shows five dots per genotype (means about 1.4 and 9.8) with '**p<0.001'; the lettering of the six panels runs A pS35-TPC6A-delta, B TPC6A, C pS37-TIAF1, D TIAF1, E SH3GLB2, F pT181-Tau.",
    "Figure 6, panels A and E; native JPEG inspected", FIG[6], "text_contradicted_by_panel",
    contradicts=None, contradicts_needle="SH3GLB2 (Figure 6C) were observed in the cortex")
fig("f6bcdf", "Fig 6B, C, D, F, cortex IHC at 11 months: wild-type TPC6A ~0.3 vs ~0.15, pS37-TIAF1 ~0.2 vs ~0.6, TIAF1 ~0.4 vs ~0.75, pT181-Tau ~4.5 vs ~7.7 plaques per field (wild type vs Wwox+/-), all p>0.05; the no-primary negative control is shown only with the pT181-Tau panel.",
    "Fig 6B, 6C, 6D and 6F each print 'p>0.05' over wild-type and Wwox+/- bars (about 0.3 and 0.15; 0.2 and 0.6; 0.4 and 0.75; 4.5 and 7.7); only panel F carries a 'Negative control' pair of images.",
    "Figure 6, panels B, C, D, F; native JPEG inspected", FIG[6], "text_confirmed_by_panel")
fig("f7ab", "Fig 7A-B, cortex IHC at 11 months: pY287-WWOX and pY33-WWOX immunointensity wild type 100 vs Wwox+/- about 190 and 175 (% of wild type, mean +/- SD, **p<0.001, legend n = 5).",
    "Fig 7A and 7B bar charts of '% changes in immunointensity' show wild type at 100 and Wwox+/- at about 190 (pY287) and 175 (pY33), each marked '** p<0.001'.",
    "Figure 7, panels A-B; native JPEG inspected", FIG[7], "text_confirmed_by_panel")
fig("f7c", "Fig 7C, pT12-WWOX in cortex at 11 months: immunointensity wild type 100 vs Wwox+/- about 108, p>0.05 (legend n = 5); plaques per field wild type ~0.7 (three dots near 0-1) vs Wwox+/- ~22 (three dots at about 3, 17 and 46; SD about 22), marked ** p<0.001 in Fig 7C and * p<0.002 in the enlarged Fig S4C; legend n = 3. A pooled t on the read-off dots gives t about 1.7, df 4, p about 0.17 (reader's approximation).",
    "Fig 7C has an immunointensity chart with wild type at 100 and Wwox+/- at about 108 labelled 'p>0.05', and a '# Plaques' chart with three dots for Wwox+/- at about 3, 17 and 46 (mean about 22) and three dots near 0 to 1 for wild type, labelled '** p<0.001'.",
    "Figure 7, panel C; native JPEG inspected", FIG[7], "panel_qualifies_text",
    qualifies=None, qualifies_needle="increased phosphorylation at T12 is sufficient to cause WWOX to undergo aggregation")
fig("f7de", "Fig 7D-E, pS14-WWOX immunointensity wild type 100 vs Wwox+/- about 108 (p>0.05); E is a no-primary-antibody negative control pair (cortex, 11 months).",
    "Fig 7D shows pS14-WWOX micrographs with an immunointensity chart at about 100 and 108 labelled 'p>0.05'; Fig 7E shows two negative-control micrograph pairs without primary antibody.",
    "Figure 7, panels D-E; native JPEG inspected", FIG[7], "panel_only")
fig("s1", "Fig S1 (supplement p1), SK-N-SH, MPP+ 24 h, non-reducing, n = 3: total TPC6A-delta about 100, 85, 110 (*), 85 % of control at 0, 62.5, 125, 250 uM; pS35-TPC6A-delta about 100, 102, 116 (*), 92; APP and alpha-tubulin flat. The caption title says MPP+ 'induces the expression of TPC6A-delta in a dose-dependent manner'.",
    "Fig S1B bar charts show TPC6A-delta at about 100, 85, 110 (one asterisk) and 85 percent of control and pS35-TPC6A-delta at about 100, 102, 116 (one asterisk) and 92, with APP and alpha-tubulin flat; the caption is titled 'MPP+ induces the expression of TPC6AD in a dose-dependent manner'.",
    "Supplementary Figure S1 (PDF page 1); rendered page inspected", SUPP[0], "panel_qualifies_text",
    qualifies=None, qualifies_needle="upregulation and aggregation of TPC6AΔ, along with aggregation of TIAF1")
fig("s2", "Fig S2 (supplement p2), SK-N-SH, MPP+ 125 uM time course 0-24 h, n = 3: pY33-WWOX falls to about 35% at 12 and 24 h (**); TPC6A-delta about 105, 112, 110, 70, 45 (**) at 12 h, about 90 at 24 h; Abeta about 100, 118, 95 (*), 105 (**), 120 (**), 128 (no mark); APP flat. Panel letters: B APP, C pY33-WWOX, D tubulin, E Abeta, F TPC6A-delta.",
    "Fig S2 charts show pY33-WWOX at about 35 percent at 12 and 24 h (two asterisks), TPC6A-delta at about 45 percent at 12 h (two asterisks) and 90 at 24 h, Abeta at about 118, 95 (one asterisk), 105 (two), 120 (two) and 128 (no mark), APP flat.",
    "Supplementary Figure S2 (PDF page 2); rendered page inspected", SUPP[1], "panel_qualifies_text",
    qualifies=None, qualifies_needle="MPP+ significantly suppressed the expression of pY33-WWOX")
fig("s3", "Fig S3 (supplement pp 3-9) is the enlarged Fig 6, same dots and p values for panels A-F (A pS35-TPC6A-delta *p<0.05; E SH3GLB2 **p<0.001; B, C, D, F p>0.05); no new data.",
    "Supplementary pages 3 to 8 show panels A to F of enlarged Fig 6 with the same dot plots and labels as the main figure; page 9 carries the caption 'Digitally enlarged Figure 6'.",
    "Supplementary Figure S3 (PDF pages 3-9); rendered pages inspected", SUPP[2:9], "text_confirmed_by_panel")
fig("s4", "Fig S4 (supplement pp 10-14) is the enlarged Fig 7; in S4C the plaque chart reads 'plaques per microscopic field', three dots for Wwox+/- (about 3, 17, 46) and the label '*p<0.002' (main Fig 7C: '** p<0.001').",
    "Supplementary page 12 (S4C) shows a chart of 'Plaques per microscopic field' with Wwox+/- dots at about 3, 17 and 46 and wild-type dots near 0 to 1, labelled '*p<0.002'; pages 10, 11 and 13 repeat Fig 7A, 7B and 7D and page 14 Fig 7E with the caption.",
    "Supplementary Figure S4 (PDF pages 10-14); rendered pages inspected", SUPP[9:14], "panel_qualifies_text",
    qualifies=None, qualifies_needle="pT12-WWOX aggregates or plaques were shown in the cortex of 11-month-old heterozygous Wwox mice")
fig("s5", "Fig S5 (supplement p15): pT12-WWOX and pS14-WWOX antibody test on whole-brain extracts of 5 NOD-SCID mice (reducing SDS-PAGE): a ~46 kDa band in all five pT12 lanes and a fainter ~46 kDa band for pS14; no peptide-block, dephosphorylation or Wwox-null lane on the page.",
    "Fig S5 shows two blots of five lanes each labelled pT12 46 kDa and pS14 46 kDa, with one band per lane near the 48 kDa marker, no knockout lane, no blocking-peptide lane and no phosphatase-treated lane.",
    "Supplementary Figure S5 (PDF page 15); rendered page inspected", SUPP[14], "panel_qualifies_text",
    qualifies=None, qualifies_needle="characterized by Western blotting and peptide blocking, as previously described")

# resolve pointers
for e in entries:
    for k, key in (("qualifies", None), ("contradicts", None)):
        pass
POINT = {
    "f1bc": ("qualifies", "mef1c"), "f4a": ("qualifies", "stm_p06"), "f5a": ("contradicts", "het_behav"),
    "f6ae": ("contradicts", "cortex_sig"), "f7c": ("qualifies", "pt12_suff"), "s1": ("qualifies", "upreg"),
    "s2": ("qualifies", "mpp_s"), "s4": ("qualifies", "pt12_agg"), "s5": ("qualifies", "ab_validation"),
}
for key, (field, target) in POINT.items():
    entries[ids[key]][field] = f"entries[{ids[target]}]"

artifacts = [{"path": XML, "kind": "article_text"}]
artifacts += [{"path": FIG[n], "kind": "figure"} for n in range(1, 8)]
artifacts += [{"path": SUPP_PDF, "kind": "supplement_binary"}]
artifacts += [{"path": p, "kind": "figure"} for p in SUPP]

spec = {
    "pmid": "36498839", "doi": "10.3390/ijms232314510", "receipt": "FTR-20261003-36498839-02",
    "context_policy": "SOURCE_FIRST",
    "landing": ["disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/it_adv566_20261206/complete_read_p372_20261206/READING_NOTES_P372.md"],
    "group_assessment": {"total_publications": 0, "publications_on_gene": 0, "research_type": "experimental_lab",
                         "is_primary_group_for_disease": False, "is_primary_group_for_gene": False,
                         "weighting": "Carried from the earlier manifest of this paper (PubMed counts of 2026-10-02: the mechanism's records are all one laboratory's; 28 of the paper's 61 PMID-bearing references list Chang NS as an author); not re-measured in this re-read. The paper declares a patent held by two authors on the intervention it evaluates. total_publications and publications_on_gene are 0 meaning NOT MEASURED."},
    "field_density": {"queries": [{"query": "WWOX AND TIAF1 NOT Chang NS[au]", "count": 0, "source": "carried from the earlier manifest (PubMed esearch 2026-10-02); not re-run in this re-read"}],
                      "note": "Carried count, not re-measured on 2026-12-06."},
    "multihop": {"performed": False, "references_enumerated": 64, "gene_direct_refs_in_source": [], "resolved": [], "queued": [],
                 "enumeration_method": "64 reference entries read (author, title, journal) from the JATS reference list; none opened or followed in this re-read. Ref 5 (Lee et al., Zfra and 3xTg mice), ref 63 (the 3xTg line's behaviour paper) and ref 64 (sexual dimorphism in 3xTg-AD mice) bear on the cohort; they were not opened."},
    "corpus_crossquery": {"query": "registry_records.py get --pmid 36498839 --hops 1 (run after the first pass)", "hits": 4,
                          "note": "Identity records CORPUS P372, PAPER 138, LIT-0372, LIT-0436; linked from CLAIM 032 and CLAIM 043; see READING_NOTES_P372.md part C."},
    "retraction_result": "Carried from the earlier manifest (PubMed pubtype and Retraction Watch check of 2026-10-02: no retraction, expression of concern or erratum); not re-screened in this re-read.",
    "artifacts": artifacts, "entries": entries,
    "indexed_evidence": "The article's full text is in the local JATS deposit with a non-empty body element (about 32 thousand characters of section text); body quotes are verifiable against that file.",
}
out = Path(sys.argv[1]) / "spec.json"
out.write_text(json.dumps(spec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(len(entries), "entries;", sum(e["surface"] == "body" for e in entries), "body;", sum(e["surface"] == "figure" for e in entries), "figure;", len(artifacts), "artifacts")
