# ADV-575 result: blind read of the ADV-570 rewritten sentences (SCI window, 2026-12-06; figure-free by design)

```
assignment        ADV-575 (assignments/ADV-575.md on main da95da170)
mandate           none bound by this window
checked/changed   41 sampled units read blind; 7 shifted meanings found and repaired at source (KIND A); 8 pre-existing defects reported, not edited
external report   none
cost (census)     window 63 turns, claude-sonnet-5-5, effort high, peak context 209,359, output 64,304; delegate A 35 turns, sonnet 5.5, effort medium (read back), peak 179,095, output 31,572; delegate B 51 turns, sonnet 5.5, effort medium (read back), peak 250,271, output 44,536
```

No removed figure is quoted in this folder. Locations are file and line (at main `da95da170`); the removed
text is in git at `9032b2533~1`. Nothing here is medical advice.

**Classifier record.** The first write of this result file was refused by the auto-mode classifier. The
window did not resend that text. It had itself quoted figures the order forbids (a drug working level, a
survival percentage, a fold range) in the draft; this version states the same findings by location and in
words only.

## Result in four lines
1. **ADV-570's rewrites mostly stand:** 25 of 41 sampled units were judged SUPPORTED by a reader who saw only the new unit and its cited sources.
2. **Seven units changed meaning when the figure became words** (all seven were units whose old text carried a figure; 7 of 26 such sampled units). They are repaired at their sources; views and PDFs rebuilt.
3. **Eight more defects were already in the old sentences** (a dropped direction, an "alike", a clause that rests on a figure image, a superseded "not reached"): reported below, not edited, because ADV-570 did not cause them.
4. The readers' verdicts bind the sample only. The 62 units not sampled got a mechanical screen against the same patterns, not a read (section 6).

## 1 · Population, sample and method
- Population: hand-edited sources changed by `9032b2533` and `c938421bd`, net old to new, cut at sentence and semicolon boundaries, hash-only cells dropped: **103 units** (card packets 24, report JSON 28, ranking inputs 22, reader tables 12, needs 11, work order 3, comparison 2, dossier 1). 67 of the 103 had an absolute concentration figure in the old text.
- Sample: stratified, random with seed 575, fixed in `PREDICTIONS_BEFORE_READERS.md` before any reader ran: **41 units** (card 10, report 10, ranking input 9, reader table 4, needs 3, work order 2, comparison 2, dossier 1). Every kind has at least two units except the dossier, whose population is one unit. The coverage matrix changed only hashes and holds no sentence. 26 of the 41 had a figure in the old text.
- Readers: two delegates, one at a time, sonnet, effort medium, `SOURCE_FIRST`; each got a packet with the NEW unit, its new surrounding text (for reference only) and the cited sources as paths; never the old sentence, git, the ADV-570 window's reasoning or the derived views. Packet A (18 units: cards, needs, work order, comparison, dossier) and packet B (23 units: reports, ranking inputs, reader tables). Primary full texts: held copies, or open-access XML fetched from Europe PMC into a scratch folder; where only an abstract or nothing was reachable the reader was told to say UNVERIFIABLE.
- Only after both verdict files were in did this window read the OLD units from git, to decide whether a non-SUPPORTED verdict came from the rewrite or was already there.
- Verdicts: SUPPORTED, OVERSTATED, UNDERSTATED, CHANGED, UNVERIFIABLE. The readers' verdict files are kept outside the repository (they quote source figures, which the order forbids here); each verdict is summarised by location and reason in `VERDICTS_TABLE.md`.

## 2 · Counts by reader verdict (41)
| SUPPORTED | OVERSTATED | UNDERSTATED | CHANGED | UNVERIFIABLE |
|---|---|---|---|---|
| 25 | 5 | 2 | 2 | 7 |

Not all UNVERIFIABLE, so the packets carried their sources and the result stands. The seven UNVERIFIABLE are a source missing from the packet or a clause that rests on a figure image, not defects of the sentence; the table says which.

## 3 · Per-sentence verdicts
`VERDICTS_TABLE.md`: 41 rows with id, file and line, stratum, reader verdict, packet and attribution after reading OLD.

## 4 · Hypotheses, as fixed before the readers
- **H1 (faithful)** holds for 25 of 41 and for all 15 sampled units whose old text had no figure: none of those shifted.
- **H2 (silent shift)** holds for 7 of the 26 figure-bearing sampled units, in the predicted forms: (a) the finding itself became "was measured" or "in two groups" (report-095, report-080); (b) an order or threshold was lost or inverted (ranking-059 threshold widened; ranking-069 and -070 a comparison turned into "is not set against"); and one form not predicted, (c) a magnitude or level word the source does not carry (ranking-060 "far above" for a distance of about an order of magnitude; report-072 "low" for the paper's standard assay level).
- **Counterexample to H2 observed:** several order and threshold cases survived the rewrite and read SUPPORTED (the lower versus higher viability pair, the IC50 direction across pH, the GluN2D below GluN2C below GluN2B order, the Kir2 share arithmetic). So the loss is not intrinsic to qualitative restatement: it happens when the restatement drops the contrast the figure carried.
- Limit: 7 of 26 is a small count, and the screen in section 6 flagged only one more candidate among the 62 unsampled units, so the population rate may be lower than 27 percent. No interval is claimed.

## 5 · Repairs made at the source (KIND A, figure-free)
| unit | source file (line at da95da170) | what changed |
|---|---|---|
| report-095 | `view/research_reports/montelukast.json:16` | restated with both sampling times, the slightly higher later mean and the authors' remark that the peak may not have been reached (checked in the open-access XML) |
| report-080 | `view/research_reports/chlorzoxazone.json:25` | names the non-obese and obese groups and the direction (lower in the obese group). The primary full text was not reachable by the reader or by this window (publisher XML refusal), so the wording rests on the held dossier `continuous_compounds/chlorzoxazone/README.md` line 27: second-hand |
| report-072 | `view/research_reports/acetoacetate.json:13` | "low" replaced by "the paper's standard external assay chloride level, the lower of the two levels it compared" (checked in the held full text of the paper) |
| ranking-059 | `ranking_it8_p9_20261029/investigations.tsv:19`, `investigations_it20.tsv` | the threshold is again "the working Ba2+ concentrations, well below the millimolar range" (the working window of the source packages), not "sub-millimolar" |
| ranking-060 | same two files | "far above" replaced by a ratio between the printed half-block value and the working value (about an order of magnitude) |
| ranking-069, ranking-070 | `ranking_it8_p9_20261029/unit_caveats.tsv:14`, `units.tsv:18`, `selections.tsv` (two rows) | the potency values are again set against the labelled plasma range: a screening bound far above it, or a target-unspecified value that the range brackets, so T-type occupancy at that range is at most partial and cannot be sized (checked in the Q07 rows of the qualification package) |

Rebuilt after the edits: the three report PDFs (byte-deterministic), `ranking.json`, the full and shareable views in all languages, the i18n inventory and the shareable package; checks in section 8.

## 6 · Findings for ADV that this window did not repair
Pre-existing in the old sentences, not caused by ADV-570. Whoever owns the file decides; the readers proposed rewordings that their sources carry, available from this window's scratch folder.
1. `cards/E02_ldh_inhibition.packet.json:256` (card-009): the clause "first marked significant at the intermediate one" has no text source; check the figure image or drop the clause.
2. `cards/A01_pba_class.packet.json:101` (card-003): the wild-type survival clause with a percentage is in no text source (the legend gives full survival at the two lower levels only); check Fig 1C or drop.
3. `cards/I01_pdk_inhibition_dca_premise_seizure_glycaemia.packet.json:514` (card-022): the between-laboratory fold range leaves out the isoform whose exact values differ least, and "unknown-origin" does not fit the 2025 recombinant document.
4. `needs/needs.json:3207` (needs-039): the perampanel sentence and "intracellular Ca2+" are in no listed source; the absence sentence is UNSETTLED (a dated search is owed).
5. `ranking_it8_p9_20261029/investigations.tsv:19` (ranking-059, -060): "TASK-1 not reached" is superseded by `it44_k2p_primary_it55_20261115/README.md` (TASK-1 was measured, only above the working window).
6. Same row (ranking-061): the ASIC1a clause is in no source the packet named.
7. `generation_it40_20261109/reader_view.tsv:12` (reader_table-027): "alike" is too strong (TREK/TRAAK-type channels are only weakly blocked; astroglial Kir4.1 is weak in situ).
8. `continuous_compounds/README.md:762` (dossier-024; Codex lane, not edited): "both sensitive" omits the direction (both reduced) and that glutamate was affected more strongly than GABA in the lower condition.

Unsampled units: a mechanical screen (new text with a magnitude word absent from the old, or a hollowed sentence) flagged 22 of the 62; this window read each against the old text, and 21 keep order and direction. One is owed a source read: `view/research_reports/etifoxine.json:7` (the rewrite states a comparison with the rat assay level that the old figure-only sentence did not state). Not a blind read.

## 7 · Limits
- One classifier refusal inside reader A (the adv098 sheet folder): recorded, not retried; it affects the absence clause of card-021 and card-022 only.
- Reader verdicts depend on the packet's sources. ranking-062 was UNVERIFIABLE only because the HCN package was not in the packet; this window checked it (`hcn_20261107/verify/audit_c.md` line 99 carries the ratio and the working level of the cited study): that check is not blind.
- Readers could not see figure images; clauses resting on a figure stay UNVERIFIABLE.
- Report-080's primary paper was not reached by anyone; its repair is second-hand.
- ADV-574 (HepG2 oxalate sentence, agmatine PDF) runs in parallel and rebuilds the same derived views; after a merge the derived files regenerate. No source file of ADV-574 was edited here.

## 8 · Landing record
One landing with `safe_push.py development main --serialize`; the commit that carries this file is the record (git log of this folder). Derived-view checks before the push: `repurposing_view.py check`, `package --check`, `i18n --what check` and `repurposing_research_reports.py --check` all current (full and shareable, en).
