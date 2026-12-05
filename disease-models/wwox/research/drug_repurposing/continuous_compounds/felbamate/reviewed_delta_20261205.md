# Felbamate: source-reviewed additions of 2026-12-05

Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written here, and nothing here guides any individual. Nominal administered levels are named only by order.

**Basis.** The claims below were reviewed against their primary records by an independent source-level check (ADV-522, `advisor_pilot_20261113/ADV-522_result.md`) and each entered sentence was re-read against its primary source in the integration window (ADV-526, 2026-12-05). Depth is stated per row; the two pharmacology sources are **abstract depth** and nothing from them goes beyond the abstract. This note adds facts and limits. It does not change the disposition, the comparison or the next step of the [pretest](pretest_20261127.md), the [first comparison](first_comparison_20261127.md) and the [disposition note](activity_history_and_disposition_20261127.md), which stay ADV's call. The frozen pretest is not edited.

## 1 · Identifiers resolved on 2026-12-05

| Short name | PMID | DOI | PMC |
|---|---|---|---|
| Breton et al. 2021, neocortical Wwox knockout slices | 34634460 | 10.1016/j.nbd.2021.105529 | PMC8609180 (body present, Table 1 read) |
| Pisani et al. 1995, felbamate on rat striatal neurones | 8640345 | 10.1111/j.1476-5381.1995.tb16411.x | PMC1908940 (efetch record without a body; PMC page behind a browser check; abstract only) |
| Mazarati et al. 2000, felbamate in self-sustaining status epilepticus | 10691107 | 10.1111/j.1528-1157.2000.tb00130.x | none found |

Absence statement (Three checks, clause 1): PMIDs 8640345 and 10691107 are not found in any tracked file of `disease-models/`, `framework/` and `governance/` on 2026-12-05 outside the ADV-519 to ADV-525 review files (a different Pisani paper is held in the valnoctamide folder). The Breton resting-potential values are held in other compounds' files (for example the ganaxolone and inhibitory-defect folders); no file of this folder uses them for a sodium-channel comparison.

## 2 · Entered facts

| # | Fact | Source, locator, depth | Replicate unit and species | Limit and what it does not change |
|---|---|---|---|---|
| F1 | In rat striatal slices the compound did not affect field potentials or cortically evoked synaptic potentials in physiological magnesium, produced a dose-dependent reduction of both when magnesium was removed (the NMDA-receptor-dependent component), reduced currents evoked by NMDA, directly inhibited current-evoked firing, and reduced voltage-dependent sodium current in isolated neurones. | Pisani 1995, Abstract points 2 to 5 (efetch record without a body) | rat, slices and isolated cells | **Abstract depth.** Not entered: that early spikes were spared, the sodium-inactivation midpoint shift and its n, the cell counts, the direction of the magnesium restoration. A burst fall with a preserved first synaptic response is therefore a reading that the abstract allows but does not prove. Does **not** change the verdict. |
| F2 | In adult male Wistar rats with self-sustaining status epilepticus after perforant-path stimulation, the compound given early (10 minutes after stimulation ended) shortened total seizure time in a dose-dependent manner (control about 410 minutes), and when given on the plateau (40 minutes after) the higher level was more effective than phenytoin or diazepam in shortening seizure duration and lowering spike frequency; neuronal injury was milder. | Mazarati 2000, Abstract | rat, animals | **Abstract depth.** Not entered: the early-versus-later contrast as a ratio (the figure is not reached) and the later pooled several-agent study the round cites (not located). Does **not** change the verdict. |
| F3 | Cortical pyramidal cells of the Wwox knockout have a more depolarised resting potential than wild type: wild type -79.25 ± 1.99 mV (13 cells, 5 animals), heterozygote -75.51 ± 1.81 mV (15, 6), knockout -73.62 ± 1.36 mV (40, 15), the last two marked P < 0.05 against wild type; interneurons wild type plus heterozygote -67.11 ± 3.81 mV (5, 4) and knockout -71.52 ± 2.28 mV (6, 5), not marked. Sensitivity arithmetic, not a measurement: on an availability curve assumed by the round (midpoint about -55 mV, slope about 7 mV, both its choice and not measured here) the knockout pyramidal resting potential alone leaves about 93% of sodium channels available against about 97% at the wild-type one, before any drug-induced shift; the interneuron contrast has the opposite sign but is not significant at 5 and 6 cells. | Breton 2021, Table 1 (full text read; values re-read); the two availability figures re-computed here from the assumed curve | mouse neocortical slices, cells within animals (the paper's unit for the P marks is not restated here) | The resting potential is a named confound for any sodium-active comparator: a fixed shift removes a different fraction of channels at a different baseline. The shifted-curve rows of the round use a slope and shift taken from a figure of the Pisani paper that is not reachable, so they are **not entered**. It does **not** change the verdict; it sharpens the next step only. |

## 3 · What these facts do not change

- **Disposition.** Conditional circuit comparator, no pediatric WWOX trial priority: unchanged by F1 to F3.
- **F1 and F2.** They are statements at abstract depth in rat tissue and in an induced-status model; no sign is carried to WWOX.
- **F3.** It adds a confound to the sodium-engagement half of the comparison; the next step stays as written until ADV decides.

## 4 · Open, not entered (missing access)

| Claim | Missing access |
|---|---|
| Early spikes spared, the midpoint shift and its n, magnesium-restoration direction | Pisani body: PMC record has no body element and the PMC page returned a browser-check page; route stopped |
| The early-versus-later contrast of the status-epilepticus study and the pooled later study | Figure not reached; the later article was not located by identifier |
| The shifted availability rows of the round | Depend on the unreachable Pisani figure |

## Wording corrections of 2026-12-05 (ADV-530, after the blind reading of ADV-528; dated addition, rows above unchanged)

Each correction was re-checked against the primary record first. No number changed.

- **Structure.** The register sentence "Reopen the mechanism for" reads "Reopen for", the form the generator splits on, so the question prints in the next-step block and the summary in the first block.
- **A concentration figure on the card.** The card sentence on selected rat assays carried a nominal bath figure with no assay named. Both assays are open: an NMDA-current patch-clamp study in rat hippocampal neurons (PMID 14742679: late sustained current inhibited, micromolar-NMDA currents negligibly inhibited or enhanced) and a spontaneous excitatory current study in rat entorhinal cortex slices (PMID 17980555: lower event frequency, occluded by an NMDA antagonist). The card now names the two assays and sources, says the figure is a nominal bath level, and does not print it; the figure stays in the dossier, where its meaning (nominal bath against estimated free plasma) is stated.
- **Resting-potential paragraph.** The card now says the knockout is neuron-specific and the slices are mouse neocortical, gives cells and animals (40 from 15 against 13 from 5; interneurons 6 from 5 against 5 from 4), states the P < 0.05 marking against wild type in Table 1 of the source, and names the assumed curve as the round's own; "when it is removed" reads "when magnesium is removed".

## Wording repair of 2026-12-05 (ADV-535, after the blind reading of ADV-534; dated addition, rows and the section above unchanged)

Each clause below was re-opened in its primary record before it was written. No number changed and none was added except the counts named.

- **Sign sentence (ADV-534 F-2b).** The card sentence "The sign depends on assay and recruitment history" presented a dependence found within one paper as a dependence between assays. Both open assays report a reduction in one setting. Only the first shows dependence on NMDA drive and prior NMDA exposure: PMID 14742679, **abstract only** (the publisher page returned a 403 browser challenge on 2026-12-05 and was not retried; no PMC id). The second (PMID 17980555, PMC2496957, body read) used one level, seven neurons (three with the NMDA antagonist applied first, four with the compound first); the frequency of spontaneous excitatory events fell, with amplitude and kinetics unchanged, and the effect and the antagonist's effect occluded each other. The card now says this.
- **Weak-drive wording (ADV-534 F-2a).** "Weak-drive facilitation" is replaced by the abstract's own words: currents elicited by weak NMDA drive were "only negligibly inhibited or even enhanced" (PMID 14742679, abstract). In PMID 17980555 two of three neurons rose slightly after the compound in the antagonist-first series, with no marked change overall; the card does not claim facilitation from it.
- **Moved to this note (length, ADV decision).** The card sentence on the rat striatal slices and the rat status-epilepticus model is removed from the register cell; its facts stay in rows F1 and F2 above and its open items in section 4, unchanged. It read: "Rat striatal slices (PMID 8640345) and a rat status-epilepticus model (PMID 10691107) are at abstract depth only: synaptic potentials unchanged in physiological magnesium and reduced when magnesium is removed, and shorter seizure time when the compound is given early; finer details (early spikes spared, the sodium shift and its n, the early-versus-later ratio) are open because no body text is reachable."

The numeric extractions, recomputations and interpretation are original notes. The underlying papers remain with their providers.
