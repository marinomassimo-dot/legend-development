"""ADV-372: build the allele-class table (markdown) and the transfer counts from the cell data below.

Run from the repository root:  python3 -I <this file> <output_dir>
Cell codes: O obtained; T transferred; Tc transferred only under a stated condition; OT obtained for one part
and transferred for the premise that bears on the decision; A absent; NA no target in that class.
T-count of a row = cells coded T, Tc or OT (the pre-registered rule counted TRANSFERRED cells; the mixed code
OT was added while building and BEFORE any count was computed; Tc counts as T and is also reported alone).
Locator keys are defined in the result file. No dose, regimen or exposure figure of any drug appears here.
"""
import sys, collections

COLS = ["N", "Q", "G", "X", "P", "GN", "NS"]
COLNAMES = {
    "N": "null or null-like human allele (engineered KO counts, flagged)",
    "Q": "Q230P (folded missense, clearance question)",
    "G": "G137E (c.410G>A, RNA unmeasured)",
    "X": "nonsense or frameshift",
    "P": "P47T knock-in (class B; extra column, the one other held allele)",
    "GN": "germline null mouse",
    "NS": "neuron-specific mouse",
}

ROWS = [
 ("RP-015", "matched-expression panel; abundance, route, function levers", {
  "N": ("NA", "nothing to restore; a null cannot test residual function", "R356 L28"),
  "Q": ("OT", "O: one preparation, patient fibroblasts, one donor line: transcript level and length normal (qRT-PCR, exons 4-6 and 8-9; exon 7 not covered by the primers) and protein not detected (soluble RIPA lysate, second harvest). T: route and function from P252A (lysosome-dependent; one proteasome-inhibitor negative; cancer lines and HEK293T overexpression) and P282A (read as stable but inert from a visual panel, not a measured half-life); step = other missense, other cell type, overexpression", "R358 L24, s2a; LEV row A; analysis/johannsen2018_fulltext_q230p_revival_20260923.md L210-211 (found by D2)"),
  "G": ("A", "RNA never examined; no abundance datum", "R356 L23, L24, L29; LEV row E"),
  "X": ("A", "no allele of any class assayed with an NMD inhibitor; no read-through experiment; 32 alleles classed by position rule only", "PTC L21, L34"),
  "P": ("O", "protein present, level not quantified, stability untested (knock-in cerebellum, two-lane input, n 2 per group; fibroblast one individual); proteostasis class not shown pertinent and not excluded", "LEV Update 2026-11-17"),
  "GN": ("NA", "as N", "R356 L28"),
  "NS": ("NA", "as N", "R356 L28"),
 }),
 ("RP-037", "engineered suppressor tRNA, stop-codon lever", {
  "N": ("NA", "a deletion null has no stop codon to suppress", "row RP-037 opportunity"),
  "Q": ("NA", "missense has no stop codon (conditional on exon 7 being included, untested)", "row RP-037 opportunity"),
  "G": ("A", "the row names no G137E; if exon 5 is skipped the frameshift puts a stop at codon 138, which ADV-369 reads as 'does not enter as a rescuable allele' (the row's wording concerns point nonsense alleles and exon-9 escape alleles); if RNA is normal there is no stop. Both outcomes may make this NA; not decided in the held record", "S365 P1 and s8; ADV-369 result L32"),
  "X": ("T", "the one suppressor-tRNA brain datum is another protein (IDUA; 6.3 percent of wild-type IDUA activity in cortex lysate, n 3 mice, 7 weeks, neonatal dosing; histological vacuolisation resolved, no brain function readout; Pierce 2025; an adult-brain datum up to 1.3 percent of wild type exists, Wang 2022); step = other gene and enzyme to cytosolic WWOX; no WWOX allele assayed", "row RP-037 outcome 2026-11-21; rp037_stop_codon_levers_sci_20261121/RESULT_RP037_SCI_20261121.md L7, L27; PTC L21"),
  "P": ("NA", "protein-retained missense, no stop codon", "LEV row B"),
  "GN": ("OT", "O: lowest printed WWOX fractions of WT in the high-dose (HD) surviving gene-addition mice only, in the null background, n 4 v 4 mice, one blot per region (Obeid 2026, PMID 42422765, supplement S5; as corrected in the row on 2026-11-21: cerebellum 0.6 to 2.15 across ages with one lane at the knockout floor, midbrain lowest 1.3, cortex lowest 2.0; the low-dose survivor contrast is withdrawn; units as the row prints them, S5 not reopened here). T: the fraction needed (about 6 percent) is carried from another enzyme; HD survivors give an upper bound, not a floor", "row RP-037 outcome 2026-11-21 (ADV-136 and its correction)"),
  "NS": ("A", "no neuron-specific model carries this lever; the platform is neuronal AAV9 into the null", "row RP-037 decision"),
 }),
 ("RP-024", "NMDAR pore blocker and GluN2B NAM arm in the Wwox slice", {
  "N": ("T", "held line: downstream-lever evidence transfers for a protein-null class; step = neuron-specific mouse slice P13-17 to a human null-like allele (species, age, neuron-restricted against all-cell loss). Untreated engineered human null organoids: RNA only, no NMDAR function (recoded Tc to T after D2: the cell states a step and no condition)", "R356 L28; LEV answer 2; row RP-024 (Codex memantine dossiers, read only)"),
  "Q": ("Tc", "only if protein is also absent in neurons (unmeasured)", "LEV row A"),
  "G": ("A", "gated by P1; no datum", "S365 P1"),
  "X": ("Tc", "NMD-sensitive in 23 of 32 predicted single-nucleotide nonsense alleles (protein-null by premise), 1 borderline, 8 exon-9 alleles predicted to escape, unassigned; frameshifts are outside the 32; NMD never assayed", "PTC L21, L34"),
  "P": ("A", "the lever table makes 'downstream circuit levers' pertinent for the P47T class and names the tonic and phasic GABA-A components, not NMDAR block; no NMDAR, slice or block datum for P47T (D2 Q4: not found after strings, 2026-12-02); a transfer from the GABA-A levers to NMDAR block would be a step no held line takes (recoded T to A after D2)", "LEV answer 2, row B"),
  "GN": ("T", "spike-wave discharges measured P14-P21, onset unbounded below; no slice, NMDAR or block datum; step = neuron-specific P13-17 slice to germline null", "tx007 L154; S365 P6, P7"),
  "NS": ("OT", "O: d-APV eliminated the bursts reversibly, 5 slices from 3 animals (Breton 2021, PMID 34634460, mouse neocortical layer II/III slices P13-17; 36 of 42 knockout slices burst, 0 of 11 wild-type; slice nested in animal); carbenoxolone (non-specific) lowered burst frequency without abolishing them. T: sensitivity to a use-dependent pore blocker or a GluN2B NAM never measured in Wwox; support from adult mouse CA1 (Olah), adult stargazer slice (PMID 24065886), barrel cortex L2/3 P7 and P14 (Mierau 2004, numbers unverified)", "row RP-024 next_action (ADV-366) and opportunity (ADV-371); S365 P3, P7"),
 }),
 ("RP-059", "which NMDAR subunit class carries the slice bursts", {
  "N": ("T", "as RP-024", "R356 L28"),
  "Q": ("Tc", "as RP-024", "LEV row A"),
  "G": ("A", "as RP-024", "S365 P1"),
  "X": ("Tc", "as RP-024", "PTC L34"),
  "P": ("A", "as RP-024", "LEV row B"),
  "GN": ("T", "as RP-024", "tx007 L154"),
  "NS": ("OT", "O: bursts NMDAR-dependent (d-APV). Subunit identity unmeasured. T: native fractions from barrel cortex L2/3 (other region, P7 and P14), numbers unverified", "S365 P3, P7; row RP-059"),
 }),
 ("RP-026", "lithium and ethosuximide, first in vivo arm", {
  "N": ("T", "lithium lowered provoked seizures with the same sign in +/+, +/- and null, so the effect is not class-specific; step = germline null mouse to human null-like allele (recoded Tc to T after D2)", "R341 L15; R356 L28"),
  "Q": ("Tc", "only if protein-null in neurons; no datum", "R356 L28; LEV row A"),
  "G": ("A", "gated by P1", "S365 P1"),
  "X": ("Tc", "as RP-024", "PTC L34"),
  "P": ("A", "no drug arm in the P47T knock-in in the files read", "LEV row B"),
  "GN": ("O", "provoked-seizure assay in germline Wwox-null mice, one laboratory, one assay (Cheng 2020, PMID 32000863, Fig 7d); lithium same sign in +/+ and +/-; ethosuximide group curves, pattern not separable from age plus floor; per-genotype counts in ADV-339 (not reopened); regimen figures omitted", "R341 L15; row RP-026 next_action"),
  "NS": ("A", "no lithium or ethosuximide arm in a neuron-specific line (other drugs were applied to that line's slices: d-APV, carbenoxolone, a pannexin blocker; see RP-024)", "row RP-026; D2 Q3"),
 }),
 ("RP-054a", "OPC stage ratio before first seizure", {
  "N": ("A", "engineered organoids contain no oligodendrocyte-lineage cell", "row RP-054 opportunity"),
  "Q": ("A", "no datum", "S365 P10"),
  "G": ("A", "no datum", "S365 P10"),
  "X": ("A", "no datum", "S365 P10"),
  "P": ("A", "no myelin or OPC datum for P47T in the files read", "LEV row B"),
  "GN": ("T", "window P7-P8 takes 'first seizure P9' from the neuron-targeted line; germline-null onset unbounded below; myelin shown as images in treated animals only (42422765)", "S365 P6, C2, P10"),
  "NS": ("OT", "O: seizures from P9; myelin deficit at P17 by EM, 3 mice per genotype per field (Repudi 2021 Brain, PMID 33914858). T: stage ratio never measured; GSK-3 and OPC-direction data from rat culture, postnatal mouse and injured preterm rabbit, all non-Wwox", "S365 P6, N2, P4"),
 }),
 ("RP-054b", "GSK-3 line (N1): normalisation and stage sign", {
  "N": ("T", "step = mouse null blot to a human null-like allele; organoid RNA shows no transcript sign of raised GSK-3 or Fbxw7 (five bulk contrasts); activity unmeasured", "S365 P4"),
  "Q": ("Tc", "docking helix 388-407 (exon 9) packs on the Gln230 helix in the AlphaFold model (Phe229-Leu404 3.99 A, reproduced in ADV-366); model level only", "row RP-015 notes ADV-359, ADV-366"),
  "G": ("A", "Gly137 22.1 A from 388-407 (model); P1 gate; a G137E arm was added to the docking ruler, unrun", "row RP-015 notes ADV-359, ADV-366"),
  "X": ("Tc", "exon 9 encodes 353-414; truncations before 388 remove the helix; L404A abolishes binding in vitro (Wang 2012, PMID 22193544; engineered point mutant); step = engineered mutant to nonsense truncation", "row RP-015 note ADV-366 (PMID 22193544)"),
  "P": ("A", "no phospho-Ser9 or docking datum for P47T in the files read", "R364 (no allele-class statement)"),
  "GN": ("O", "pSer9 lower in -/- in three regions, one blot per genotype (class R; Cheng 2020 Fig 7c); in a germline null that dies hypoglycaemic, Ser9 may report insulin and Akt state; activity never measured", "S365 P4; R364 L123"),
  "NS": ("A", "no GSK-3 datum in the neuron-specific line; the neuronal-AAV rescue of the null measured none (zero hits); neuron-specific GSK-3beta lines (Aourz 2022, Engel 2018) are not Wwox", "R364 L25, L79, L126"),
 }),
 ("RP-054c", "sterol and 24S-hydroxycholesterol, soticlestat add-back", {
  "N": ("OT", "O (RNA only): engineered human null organoids, 15 weeks, one parental line, 2 control v 4 knockout libraries (unit: library): SQLE log2 -0.15 (CPM). T: sterol supply as limiting and any 24S-HC mass; no sterol mass measured in any WWOX system", "R351 L7, L41, L61; SOT"),
  "Q": ("A", "no datum", "R351 L61"),
  "G": ("A", "no datum", "R351 L61"),
  "X": ("A", "no datum", "R351 L61"),
  "P": ("OT", "O (RNA only, opposite sign): adult P47T knock-in, 5 v 5 animals per forebrain region, 150-280 d, Sqle log2 +0.19 (PFC), +0.32 (CTX), +0.27 (HPC), Cyp46a1 +0.26, +0.25, +0.06 (CPM); allele and age confounded. T: supply and add-back premises", "SOT rows GSE215425; row-level caveat in soticlestat region_and_assay_checkpoint.md"),
  "GN": ("OT", "O (RNA only): global-null hippocampus, 3 control v 2 knockout animals (TPM): Sqle -0.25, Cyp46a1 -0.39. T: supply premise", "SOT; R351 L24"),
  "NS": ("OT", "O (RNA only), control v knockout animals (TPM): Synapsin-Cre cortex P17, 4 v 3, Sqle -0.59; Synapsin-Cre hippocampus (juvenile; age not printed at the locator), 2 v 3, Sqle -0.68, Cyp46a1 -0.60; Nestin-Cre (neural-lineage deletion, not neuron-specific) hippocampus 2 v 2, Sqle -1.13, Cyp46a1 +0.28. T: supply premise", "SOT; R351 L41"),
 }),
 ("RP-057", "clearance route and sign of HSP70 amplification (SCI_CODEX)", {
  "N": ("NA", "nothing to rescue", "row RP-057"),
  "Q": ("OT", "O: the one abundance endpoint (as RP-015). T: precedents requested from other proteins; the two named examples are candidates, not verified (ALDH2*2 corrector: recombinant activity, no abundance readout; G6PD activator, Hwang 2018: patient lymphocytes, activity +78 percent from about 10 percent of normal and mildly improved stability in the same cells, site not determined; other ALDH2*2 papers not searched)", "row RP-057 next_action (ADV-366); R358 L24"),
  "G": ("A", "arm only after the RNA outcome is known", "row RP-057 cross-link ADV-365"),
  "X": ("A", "not a buried-core lesion by definition, but 8 of 32 predicted-escape exon-9 stops (353-406) may keep WW1, WW2 and most of the SDR region (a truncation 'may or may not be a loss of function'); NMD never assayed (recoded NA to A after D2)", "PTC L21, L34, L37"),
  "P": ("NA", "not a buried-core SDR lesion", "LEV row B"),
  "GN": ("NA", "null cannot test residual function", "R356 L28"),
  "NS": ("NA", "same", "R356 L28"),
 }),
 ("RP-058", "docking-helix missense, per-molecule binding, degron coupling (SCI_CODEX)", {
  "N": ("NA", "nothing to dock", "row RP-058"),
  "Q": ("A", "no per-molecule partner-binding measurement exists for Q230P or any SDR-domain missense; geometry is model level only. (P47T, a WW1 missense, has a cerebellar-lysate pull-down, two peptides, n 2 per group, not normalised per molecule: see column P)", "row RP-015 notes ADV-359, ADV-366; PMID36828035.md L61-67"),
  "G": ("A", "model puts Gly137 far from the helix; counterexample (global unfolding) noted; P1 gate", "row RP-015 note ADV-359"),
  "X": ("T", "step = engineered point mutants (L404A) and the 388-407 mapping to nonsense truncations in exon 9", "row RP-015 note ADV-366"),
  "P": ("T", "P47T impairs PPxY binding (WW1 groove; Hussain 2023, held full text); step = other motif and partner to the SDR docking helix", "LEV row B"),
  "GN": ("NA", "nothing to dock", "row RP-058"),
  "NS": ("NA", "same", "row RP-058"),
 }),
 ("CB", "231 continuous-compound dossier directories (read only), as one block", {
  "N": ("OT", "O (RNA only): engineered human null organoids, 2 v 4 libraries, GSE156243, used in 165 directories. T: every drug effect was measured in a non-Wwox preparation (rat, cultured rodent or human cells, clinical reports) and applied to the Wwox-deficient preparation", "census 2026-12-02 (dossier_terms.py); tx001 L270, L348"),
  "Q": ("A", "Q230P occurs in 1 directory (a chaperone result named, no Q230P measurement); 0 directories for G137E, c.410, nonsense, frameshift in 2,705 text files, 2026-12-02", "census 2026-12-02"),
  "G": ("A", "0 hits", "census 2026-12-02"),
  "X": ("A", "0 directories for nonsense or frameshift; the stop-codon and read-through group matches 1 directory (l_lysine, a mouse Kars coding-sequence comparison, unrelated to WWOX alleles)", "census 2026-12-02; D2 check"),
  "P": ("OT", "O (RNA only): 11 directories name P47T, 5 use the adult P47T deposit GSE215425 (celecoxib, l_leucine, riboflavin, sapropterin, soticlestat). T: drug effects as in N", "census 2026-12-02"),
  "GN": ("OT", "O (RNA only): global-null hippocampus GSE158681 (162 directories); germline-null ECoG (Obeid) in 2 directories (clonazepam, methsuximide). T: as N", "census 2026-12-02"),
  "NS": ("OT", "O (RNA only): Synapsin-Cre cortex GSE158682 (162 directories) and hippocampus GSE158681; P17 nuclear pools GSE158684 (101). T: as N", "census 2026-12-02"),
 }),
]

def main(out):
    lines = []
    lines.append("| Row | Strategy | " + " | ".join(COLS) + " | T-count |")
    lines.append("|---|---|" + "---|" * len(COLS) + "---|")
    counts = {}
    for rid, label, cells in ROWS:
        codes = [cells[c][0] for c in COLS]
        t = sum(1 for x in codes if x in ("T", "Tc", "OT"))
        counts[rid] = (t, sum(1 for x in codes if x == "Tc"), sum(1 for x in codes if x == "OT"), sum(1 for x in codes if x.startswith("O")))
        lines.append(f"| {rid} | {label} | " + " | ".join(codes) + f" | {t} |")
    lines.append("")
    lines.append("Cell detail (code | what the held evidence is | locator key):")
    for rid, label, cells in ROWS:
        lines.append(f"\n### {rid}: {label}")
        for c in COLS:
            code, note, loc = cells[c]
            lines.append(f"- **{c}** `{code}`: {note}. [{loc}]")
    open(out + "/TABLE_CELLS_ADV372_GENERATED.md", "w").write("\n".join(lines) + "\n")
    # per portfolio row (RP-054 = union of a, b, c)
    per = collections.OrderedDict()
    for rid, label, cells in ROWS:
        key = rid.split("a")[0] if rid.startswith("RP-054") else rid
        key = "RP-054" if rid.startswith("RP-054") else rid
        per.setdefault(key, {c: [] for c in COLS})
        for c in COLS:
            per[key][c].append(cells[c][0])
    summ = ["| Portfolio row | cells with a transfer (T, Tc or OT) of 7 | of which Tc | cells with any O | cells A | cells NA |", "|---|---|---|---|---|---|"]
    for k, d in per.items():
        t = tc = o = a = na = 0
        for c in COLS:
            codes = d[c]
            if any(x in ("T", "Tc", "OT") for x in codes): t += 1
            if "Tc" in codes and not any(x in ("T", "OT") for x in codes): tc += 1
            if any(x.startswith("O") for x in codes): o += 1
            if all(x == "A" for x in codes): a += 1
            if all(x == "NA" for x in codes): na += 1
        summ.append(f"| {k} | {t} | {tc} | {o} | {a} | {na} |")
    open(out + "/COUNTS_ADV372_GENERATED.md", "w").write("\n".join(summ) + "\n")
    print("\n".join(summ))

if __name__ == "__main__":
    main(sys.argv[1])
