"""ADV-546: write the dated reviewed_delta notes (usage: write_deltas.py <continuous_compounds dir>). The six cards have no earlier delta file; tideglusib's is appended to."""
import sys
from pathlib import Path

root = Path(sys.argv[1])
HEAD = ("Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written here. This note is dated; earlier text of the dossier is not edited. "
        "The register checkpoint line of this compound was reworded on 2026-12-05 after a cold reading of its public card (ADV-544) and a source re-check (ADV-546, "
        "`advisor_pilot_20261113/ADV-546/ADV-546_result.md`, which holds the old / new / locator table of every sentence).")
cards = {
    "brivaracetam": ("Brivaracetam", [
        "**Attribution corrected.** The checkpoint line listed the rat astrocyte study among analyses that \"did not identify\" suppression. Its abstract (PMID 35562864, primary cultured rat astrocytes, artificial high-frequency burst schedules) reports that subchronic brivaracetam suppressed fast-ripple-induced glutamate release and plasma-membrane Cx43 and SV2A expression. The line now says that, and that this is not a measure of absolute excitatory input.",
        "**Scope stated.** No brivaracetam experiment exists in WWOX tissue: the WWOX recordings (neuronal Wwox-knockout mouse neocortex, PMID 34634460, abstract) do not mention the drug; the occupancy comparison is a calculation on adult healthy-volunteer imaging data (this dossier, exposure note); the direct firing study (PMID 25444522, abstract) used cultured rat cortical and adult mouse CA1 neurons; the simulation is PMID 33916190 (abstract: currents in a pituitary-derived cell line and a hippocampal cell line, then a simulated hippocampal neuron). \"Independent\" was dropped from the firing sentence (the firing study is by the sponsor's laboratory).",
        "**Label.** The bare \"Brivaracetam parked.\" became \"parked for pediatric WWOX trial priority\", the dossier's own disposition (park for a discriminating measurement), so the card prints its Decision."]),
    "l_leucine": ("L-leucine", [
        "**Referents added, no number changed.** Fly: Aβ42 background raw-area ratio 0.528 (one-pool omission range 0.485 to 0.591), LacZ 1.094 (0.913 to 1.244), five replicate pools of ten fly heads per arm (`fly_reintegration_20261126.md`, Result table and its header line). Human: GSE126075 gene table, one library per condition after differentiation; centred LARS1 difference −0.03 or +0.01 against a median log2 difference of −1.34 over 6,859 background genes (`neural_cage_interpretation_20261126.md`). The card now says what the peak is, which gene was knocked down, the replicate unit and why the verb is cautious."]),
    "l_ergothioneine": ("L-ergothioneine", [
        "**Referents added.** Population and route (healthy human volunteers, by mouth) and PMID 27488221 from the abstract; the mouse sentence (ergothioneine-free diet, restoration reversed lower cognition and hippocampal neurogenesis, a TrkB inhibitor blocked the recovery) from the abstract of PMID 38321007, with \"not a WWOX preparation\".",
        "**Not re-opened.** The clause \"different time courses\" rests on Fig. 3A and 3B of PMID 27488221; the article is not in PubMed Central and its publisher figure could not be fetched by this check, so it was kept as the register's own reading (this dossier's replay of the digitized panels) and not strengthened."]),
    "sodium_dichloroacetate": ("Sodium dichloroacetate", [
        "**\"Found none\" replaced.** PMID 35328751 (human skin fibroblast line edited with a WWOX guide; full text in PubMed Central, re-opened 2026-12-05): its Results text reports no significant difference in pyruvate dehydrogenase activity between the edited and control lines in the conditions it describes (one passage names \"pyruvate dehydrogenase kinase\" for the normal-oxygen, normal-glucose condition), the Fig. 5 legend lists ANOVA significance marks and gives no sample size, and nothing in the paper tests equivalence. The abstract reports higher glycolytic enzyme activity and lactate and does not mention PDH. The line now says that.",
        "**Internal text removed.** The working-log phrases (an assignment identifier, a research-slot note and a reconciliation date) are replaced by the reopening conditions themselves; the fresh-search date 2026-12-28 stays."]),
    "topiramate": ("Topiramate", [
        "**Referents added and two claims moved out of the card text.** Mouse hippocampal nuclei (README of this folder); the infant trial is PMID 20089937 (abstract: double-blind, placebo-controlled, infants with refractory partial-onset seizures); the amygdala study is PMID 19417176 (abstract: rat basolateral amygdala slices; a GluK1 agonist enhanced spontaneous and suppressed evoked inhibitory currents, and topiramate suppressed the first and blocked the second); the single-child sentence is PMID 39101447 (full text re-opened: about three months without recurrence on the first regimen, topiramate added after a tonic episode, about three months again, spasms at eight months). The mouse neocortex reversal-potential sentence and the 13-child cohort sentence remain in `circuit.md` and `clinical_timeline.md`; they were the least-loss claims to leave the card's found paragraph (92 words before and after).",
        "**Not re-opened.** The serum CO₂ clause is not in the trial abstract and was kept as written."]),
    "dimethyl_fumarate": ("Dimethyl fumarate", [
        "**Referents added; one figure removed.** PMID 25920452 (full text re-opened): MMF applied directly on control (naive) corticostriatal slices, recordings from striatal neurons with GABA-A transmission blocked (bicuculline in the bath), n = 10 neurons, frequency reduced (P < 0.01) and amplitude unchanged; the text gives no magnitude, so \"about 20%\" is stated as read from the figure. The nominal bath concentration is no longer printed on the card. PMID 39110748 (full text re-opened): rat organotypic cerebellar and hippocampal slice cultures, 30 min oxygen-glucose deprivation, 24 h exposure, region-specific EC50 values several-fold above the acute figure. MMF is defined as the active metabolite."]),
}
for slug, (name, paras) in cards.items():
    body = f"# {name}: source-reviewed corrections of 2026-12-05\n\n{HEAD}\n\n" + "\n\n".join(paras) + "\n"
    (root / slug / "reviewed_delta_20261205.md").write_text(body, encoding="utf-8")
extra = """

## 2026-12-05 · internal clauses removed from the register line (ADV-546)

Research use only. Not medical advice. The public card printed two internal working-log clauses: "(internal decision note ADV-322)" and "the string list is in the internal ADV-214 record". Both were removed from the register line; the finding, its date and the search scope of the held-table negative (tabular files, symbols searched, 121 files with a hit across 37 studies, every WWOX-deficient one opened by hand; figures, PDFs and prose not searched) are unchanged. The generator now also removes such a clause by rule (`strip_internal_parentheses`). Earlier sections of this note are not edited.
"""
with open(root / "tideglusib/reviewed_delta_20261204.md", "a", encoding="utf-8") as handle:
    handle.write(extra)
print("ok")
