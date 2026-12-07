# T5 arm B (without the Atlas) — chloride gradient / GABA-A polarity in Wwox models

Task: which open questions or needs concern the chloride gradient or GABA-A polarity in Wwox models, and what is the status of each?
Reference genotype class only; not medical advice. No doses.

## 1. Answer

### Ground fact behind every item
No measurement of GABA polarity exists in any WWOX/Wwox model. E_GABA, chloride, NKCC1/KCC2 protein and gramicidin-perforated patch are all absent from the corpus.
- Steinberg 2021 (PMID 34268881) has zero tokens of KCC2, NKCC1, SLC12A5, SLC12A2, gramicidin, perforated patch or bumetanide. Its whole-cell patch sets [Cl-]i from the pipette. Source: `meta_gaba_paradox_current.md`, DL-MECH-098.
- The only WWOX inhibitory-current datum is Breton 2021 (PMID 34634460): sIPSC amplitude about halved. It used a chloride-loaded pipette, so it says nothing about polarity.
- The only transcript datum (P17 bulk RNA) gives no NKCC1:KCC2 support: Slc12a2 lower in 4 of 4 contrasts; Slc12a5 lower in 3 of 4 and higher in 1. Transcript level only.

### Open items (all status OPEN unless stated)

| # | Item (ID) | Question | Status as recorded |
|---|---|---|---|
| 1 | **WO-18 / NP3A4 / NEED-GABA-CHLORIDE-GRADIENT** (open_questions_map row) | Is E_GABA shifted in Wwox-deficient neurons (gramicidin perforated patch)? | OPEN, wet_lab_measurement (kind was `monitor`/literature watch at creation; narrowed by ADV-111 on 2026-11-20 to a laboratory measurement placed as a gate slot of the shared slice panel 6.17). It is the premise of bumetanide card F03: without it the depolarising-GABA rationale "stays unobserved". Row note: "No WWOX chloride-gradient measurement exists". |
| 2 | **IT57-Q01** (ADV-065, SCI 2026-11-18) | Is E_GABA depolarising or hyperpolarising in Wwox-null neurons at matched maturity across about P11 to P17, and does it move with region and preparation? | OPEN, wet_lab_measurement. ADV-065 landed. The mouse polarity switch is region- and preparation-dependent and sits near the assay ages. The one P11 mouse datum (Kasahara 2019, diazepam/pentobarbital exacerbation via NKCC1) was **withdrawn as evidence** after full-text reading. A KCC2-branch (OV350, Cdkl5-knockout pups) is judged more promising than an NKCC1 blocker on evidence level only. Both branches are gated by the same unmeasured E_GABA. An NKCC1-blocker arm is conditional and second. |
| 3 | **IT42-Q02** (chloride_gradient_sci42_20261110) | E_GABA in layer II/III pyramidal cells of the Wwox-deleted slice at P13-P17, against littermates. | OPEN, wet_lab_measurement, hypothesis-level, no rank. Reopen condition: M01 measured. |
| 4 | **IT46-Q01** (generation_it46_20261111) | GABA reversal potential by genotype (gramicidin-perforated) in layer II/III slices at P13-17, relative to rest, spike threshold and input conductance. | OPEN, wet_lab_measurement, no rank. This is also the named trigger-check for dismissal **DIS-017** (KEGG GABA enrichment in PMID 36828035 is not a measure of functional inhibition): trigger "not fired" at the 2026-11-11 check. |
| 5 | **IT46-Q10** | Are sIPSCs reduced under a physiological-chloride pipette and confirmed as GABA-A events, with evoked IPSCs and the GABA reversal potential in the same cells? | OPEN, wet_lab_measurement. |
| 6 | **IT46-Q04** | Can a Kv7 opener and a GABA-supply arm be compared in the same slices, so one recording programme answers IT45-Q01 and IT46-Q01? | OPEN, wet_lab_measurement. |
| 7 | **WO-15 / NP3P2** | Is the lost sIPSC current receptor-limited or release-limited (mIPSCs in TTX, physiological-chloride internal solution)? The source used a KCl internal solution. | OPEN, wet_lab_measurement. The same-cell triad is in no slice table. |
| 8 | **IT-ADV562-NQ1** (2026-12-06) | Is baseline inhibitory output intact, reduced or increased in the juvenile circuit: per-animal, lineage-denominated PV counts plus PV-identified evoked IPSCs under native chloride? Its pointer for "GABA-A driving force in the recorded cells" (premise 2; 5 cards by decision sentence: darigabat, etifoxine, stiripentol, pregabalin, potassium_citrate) says it is already stated by WO-18, IT42-Q02 and IT57-Q01, so no separate row. | OPEN, wet_lab_measurement. |
| 9 | **IT56-Q10R / IT56-Q10** | Does the pilot E_GABA series get one more condition: fractional block by a low-affinity competitive GABA-A antagonist class plus mIPSC in TTX? | IT56-Q10 CONCLUDED (decision to add the condition); IT56-Q10R (the measurement) OPEN. |
| 10 | **IT56-Q01** | Is the tonic GABA-A conductance different in Wwox-deficient layer 2/3 neurons? (Rin +40%, rest +4 to +6 mV.) | OPEN, wet_lab_measurement. Held data (transcripts only) cannot answer it. |
| 11 | **IT40-Q03** | Does GABA-A potentiation stop bursts without any change in glutamate-receptor currents? | OPEN, wet_lab_measurement. Adjacent: it is about GABA-A, not polarity. |
| 12 | **IT30-CQ2** (bumetanide) | Bumetanide effect on compensatory roles in developmental epilepsy is not reproduced across contexts; what differs? | IN_PROGRESS (published only on task/it30 at the time). The contexts-that-differ measurement stays open; F03's next experiment is "measure E_GABA first (WO-18)". |

### Research lines and candidates (older registers, same question at line level)
- **RL-GABA-002** "GABA depolarization hypothesis" (`research_lines_current.md`): high-interest / unresolved. Status stays so "until data exist".
  - Next action: run `CC-20260826-EGABA-EXPERIMENT-01`, gramicidin-perforated-patch measurement of the sign and driving force of GABA in WWOX loss of function.
  - Primary endpoint `DF_GABA = E_GABA - V_rest` at P14-P16, Wwox-/- versus littermate +/+.
  - Closure truth table: `DF_GABA` and mIPSC define NEITHER / M1 (weak inhibition) / M2 (depolarising GABA) / BOTH. A null that fails its positive control, power declaration or attrition report is `NOT_TESTED`, never `NOT_DIFFERENT`. No n is proposed.
  - The line states that searching for more published chloride data cannot close it.
- **RL-GABA-001** (developmental GABA dysregulation): emerging high-value. Next action: look for NKCC1/KCC2 data and patch-clamp physiology.
- **RC-001** "NKCC1/KCC2 / chloride-gradient biology in WWOX models" (`research_candidates_current.md`): high-interest, priority MEDIUM, research only. Next action: WWOX-specific or bridge literature with reverse validation.
- **Chloride-gradient biology (NKCC1/KCC2)**: listed in `meta_gaba_paradox_current.md` as "a non-formalized bridge pathway".
- **Open Questions in meta_gaba_paradox_current.md** (the dossier's own list):
  - Q1: is GABA truly depolarising in more mature human WWOX models, or only early?
  - Q2: are there NKCC1/KCC2 data in WWOX models? (Answer so far: no.)
  - Q3: does the GABA branch differ between null/null WOREE and SCAR12 / partial loss of function?
  - Q4: relation between GABA markers, synaptic function and network outcome.
  - Q5: independence of the GABA branch from prenatal architecture, myelin, metabolism and glia.
- **Competing mechanisms** (meta_gaba_paradox; CLAIM 002 note `CC-20260826-CLAIM002-01`): "hypofunction" (only this one has a WWOX measurement, Breton sIPSC) versus "depolarising GABA" (no WWOX datum). The mechanistic half of the GABAergic-drug caution is recorded as **unmeasured**, not non-predictive. The safety caution itself does not move (CLAIM 001, status conflicting evidence; the depolarising-GABA rationale does not predict clinical response, per DL-MECH-038).
- **Ledger entries**:
  - DL-MECH-035: depolarising GABA in organoids, an inference of the authors, status open.
  - DL-MECH-038: vigabatrin responses in two WWOX-null children (Shaukat 2018) contradict the rationale as a clinical predictor.
  - DL-MECH-098: the Steinberg correction; the discriminating experiment is perforated patch plus NKCC1/KCC2 and GABA response.
- **Bumetanide card F03** (`cards/F03_bumetanide_chloride_gradient.*`): its premise is the unmeasured E_GABA. The strategy-space entry says "NO WWOX-specific data" and "No direct clinical indication for bumetanide or analogs".
- **WO-14 / NEED-INHIBITORY-HYPOFUNCTION** is adjacent, not chloride: sIPSC loss graded in the heterozygote, OPEN, data_access_blocked.

### Synthesis of the status
One measurement, E_GABA by gramicidin-perforated patch in Wwox-deficient neurons (P11-P17, with `DF_GABA` and mIPSC, same cell), is requested under several IDs (WO-18, IT57-Q01, IT42-Q02, IT46-Q01, RL-GABA-002, the premise of IT-ADV562). Every one is OPEN and none has data. Related items (IT46-Q10, WO-15, IT56-Q10R, IT56-Q01) ask for physiological-chloride recordings of inhibitory currents and for the tonic GABA-A conductance. Nothing is closed, ranked or scheduled with a laboratory. Kasahara 2019 was withdrawn from the evidence base.

## 2. Commands and tool calls, in order

1. Bash: `date -u`; `cat` ADV-586.md; `ls` the atlas_eval folder and disease-models/wwox.
2. Bash: `cat` PLAN_ATLAS_EVAL_20261207.md (output truncated to a saved file, not read further); grep of framework/scripts/README.md (path failed); `grep -rIl -i` for chloride|NKCC1|KCC2|E_GABA|bumetanide over disease-models/wwox.
3. Bash: `grep -rIil` the same pattern over disease-models/wwox excluding *.html, scientific_atlas, atlas_eval_20261207 and atlante paths; output saved to a tmp file; counts per directory; list of registry/meta files.
4. Bash: `python3 framework/scripts/registry_records.py --help` (wrong cwd; file not found, not used afterwards).
5. Bash: `ls` research/drug_repurposing; `grep -rIl "NEED-"` for need files.
6. Bash: awk heading-scan for the chloride pattern over research_lines, research_candidates, discovery_ledger, dismissal_ledger, experiment_ledger, therapeutic_hypotheses_ledger, record_repair_queue, full_text_queue, working_model, claim_registry and meta_gaba_paradox.
7. Bash: `sed -n` research_lines_current (RL-GABA-001/002) and research_candidates_current (RC-001); `sed -n 95,270p` meta_gaba_paradox_current.md.
8. Bash: awk record extractor for DL-MECH-035/038/098, DIS-017 and CLAIM 001/002/016.
9. Bash: grep of research_portfolio.tsv and hypothesis_packages.tsv; grep of roadmap_current.md; listing of files carrying NEED- ids.
10. Bash: python over needs/needs.json (24 entries; output too large, saved).
11. Bash: python filter of needs.json (printed nothing visible in the preview); grep of open_questions_map.tsv for GABA terms; `ls` of generation_it46, chloride_gradient_sci42 and the ADV-065/065b folders.
12. Bash: python print of needs.json entries (TypeError, since entries have a different shape than assumed); grep NP3A4/NP3P2 in the reopen_searches TSVs; grep WO-18 in open_questions_map.tsv.
13. Bash: wide grep of open_questions_map.tsv for chlor|NKCC|KCC2|E_GABA|driving force|depolari|perforated|OV350|bumetanide|GABA-A; WO-18 row tail.
14. Bash: python on needs.json for NEED-GABA-CHLORIDE-GRADIENT (id not found at the top level; nothing printed) and on F03 card keys; `date -u`.
15. ToolSearch: load the SendMessage schema.
16. Write: this file.
17. SendMessage to "ADV - CURRENT a5e6f2ad".

## 3. Number of tool calls
17 (14 Bash, 1 ToolSearch, 1 Write, 1 SendMessage). The SendMessage count is by plan, since it is sent after this file is written.

## 4. Times (UTC)
- Started: 2026-12-06T23:51:27Z (first command).
- Last check before writing: 2026-12-06T23:57:30Z. Finished: about 23:59Z on 2026-12-06; the file does not hold a more exact finish time.

## 5. Not found / unsure
- `registry_records.py` was not run properly (I called it from the wrong directory and went to grep and the registers instead). The paper-registry PAPER entries for Breton 2021 and Steinberg 2021 were not read directly; I used the dossier text that cites them.
- I did not open the ADV-065 / ADV-065b result files, the SCI42 `output/*.tsv`, the IT46 `p8_chloride_*` files, or the F03 card body. Their content reaches this answer only through the open_questions_map status lines and the register texts. I have not checked that those texts match the result files.
- The id `NEED-GABA-CHLORIDE-GRADIENT` is cited by WO-18, but my filter of `needs/needs.json` did not show an entry under that id. Whether it is a nested key, a renamed id or a patch-proposal-only need is unknown to me. The need's wording is therefore taken from the map row.
- I did not run a count of how many other cards depend on E_GABA (ADV-562 says 5 cards by decision sentence for premise 2).
- The grep pattern did not include "GABA-A reversal" variants beyond the ones used (e.g. "Cl-", "SLC12A", "KCC3"), so there may be a missed item. The WO-17 (M-current) and IT56-Q06R (vigabatrin reports) rows are not chloride questions; I listed IT56-Q06R's neighbours only where they touched GABA-A.
- The status column in the map was last touched on different dates per row (WO-18: 2026-11-20); I did not check for newer dated lines elsewhere.

## 6. Forbidden resources
None used. I did not run or read scientific_graph (CLI), the atlante HTML, files/wwox-atlas.html, framework/manuals/scientific_graph.md or framework/graph_curator, and I did not call legend_map. I did not read PREDICTIONS_ATLAS_EVAL_20261207.md. The plan file itself was read, as the brief allows (its output was truncated and I did not re-read it). The directory name `scientific_atlas` appeared in a `ls` listing and was excluded from greps, not opened. `open_questions_map.tsv` (under batch_sci_20261105/map/) is a plain TSV register of questions, not an Atlas product. Its provenance is "map", so a strict reading of the rule might class it as Atlas-adjacent; I declare it here for the grader.
