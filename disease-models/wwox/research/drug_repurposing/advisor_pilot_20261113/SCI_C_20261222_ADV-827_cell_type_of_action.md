# ADV-827 — does any candidate act where the rescue has to happen?

Seat: science (`sci_succ_c_20261222`), 2026-12-22. Read only: no card, ranking, current file or registry edited.
Paths: `disease-models/wwox/research/drug_repurposing/cards/` (30 `*.card.json`), `ranking_it8_p9_20261029/ranking.json` (opened, not used: see below), `discovery_ledger_current.md` DL-MECH-031 (:765-768), `therapeutic_hypotheses_ledger_current.md` HYP-07 (:294-306), `claim_registry_current.md` CLAIM 003 (:84); held PMID 42422765 (`files/fulltext/PMID42422765_Obeid2026_PMC_2026-09-27.xml`, 81,205 chars after tag stripping and dash folding; figure `files/figures/PMID42422765_r2/gr1.jpg`, opened).

## Answer

**The question was asked and answered on 2026-07-09 and the cards already carry the answer. The premise as ADV states it is stronger than the paper. No candidate has the wrong cell type of action. Two cards could say it better (one optional row).**

1. **ADV's duplicate check missed the record because it searched a phrase.** `discovery_ledger_current.md` **DL-MECH-031** is titled "WWOX hypomyelination is **secondary to the neuron**, not a cell-autonomous oligodendrocyte defect" (source: this same paper, full text read). Its consequence was written the same day: **HYP-07** (pro-myelinating agents) was reoriented on 2026-07-09c, "an oligodendrocyte-autonomous pro-myelinating agent is not the right lever", status `stress-tested` → **`parked`**, ranking 9/15, then 7/15 on 2026-07-10c. CLAIM 003 (:84) carries the limit (recovery incomplete; an OL-specific function is the authors' IPOTESI; Olig2-Cre deletion shows no developmental hypomyelination and a defect only under challenge: aging at 18 months, remyelination after cuprizone).
2. **The promoter comparison does not say what ADV says.** The paper's MBP arm is not "oligodendrocyte-directed delivery that lost to neuron-restricted delivery": it is a vector that did not express. Fig 1M (cortex, WWOX IHC, P18): the MBP panel shows essentially no signal, against diffuse signal for EF1a/CMV and a clear signal for SynI. Text: "weak expression". Authors' own limits (Discussion): the MBP result "may reflect the limited oligodendrocyte tropism of AAV9 following neonatal ICV administration rather than a lack of relevance for oligodendrocyte WWOX expression"; one titre (4E10) for all vectors; expression "not normalized across promoter conditions"; n = 5 for MBP (Fig 1G-I; SynI n = 6). The MBP arm has **no myelin readout** at all: MBP immunostaining was done on WT, KO and hSynI-treated mice only (Fig 6). So the cards' wording is the correct one: F02 "the oligodendrocyte-promoter vector gave no detectable WWOX, so that arm does not test oligodendroglial relevance"; C01/C04 "the oligodendrocyte question is unanswered, not answered negatively".
3. **What does carry "myelin is downstream of neurons"** is the loss side, not the rescue side: neuron-specific (Synapsin-Cre) and progenitor (Nestin-Cre) deletion recapitulate the phenotype, astrocyte (GFAP-Cre) and oligodendrocyte (Olig2-Cre) deletion give no overt abnormality in young unchallenged mice (Obeid refs to PMID 33914858; H02 card: 3.3x fewer myelinated callosal axons at P17 by EM, 3 mice per genotype). Same laboratory for loss and rescue (C01 card: "the two papers share senior author and institution"). The rescue evidence for myelin is MBP image intensity (Fig 6F, representative panels, no treated-arm quantification; F02 card says so).
4. **One thing neither source separates:** whether the myelin deficit is downstream of neuronal activity or of the neuron-rescued systemic state (hSynI also normalised glucose, weight and survival). DL-MECH-031 treats activity as the route, as IPOTESI. I did not test this; it is stated as open.

## The objection, answered

ADV's objection holds in part. The finding constrains a candidate only through what the candidate does:

| Mechanism class | Cards | What neuron-restricted rescue implies | Cell-type criterion |
|---|---|---|---|
| **A. Restore WWOX where its loss matters** (chaperone, read-through, splice, boost, gene replacement) | A01-A05, B01, B02, C01-C04 | Must reach neurons (Syn-Cre loss; hSynI rescue). Reaching other cells is not shown to matter or to harm (CMV/CBA gave transient rescue, not harm). | **Real, and recordable:** "acts in post-mitotic neurons". |
| **B. Bypass or compensate downstream in a cell that is not the origin** (oligodendrocyte, glia) | F02, J01, L01, H02 | Says "not the primary defect", not "useless". Whether the downstream process drives the phenotype is untested; DL-MECH-039 (DEE: controlling seizures does not rescue development) weakens the activity chain. | **No mismatch to flag;** the question is driver versus consequence, not cell type. |
| **C. Act on a neuronal circuit or metabolism** (receptors, chloride, ISR, LDH/PDK, HIF, Wnt) | D01, D02, E01-E04, F01, F03, F04, G01, H01, I01, K01, M01, P11 | No constraint either way; the neuron result only supports neurons as the site for F01/F03/F04/P11. | Site is the card's own `cellular_context`. |

## Card census (ADV's counts corrected)

- `cards/` holds **62 files = 30 cards + 30 packets + `README.md` + `check_cards.py`**. "22 of 62 cards name oligodendro" is **22 files = 11 cards + their 11 packets**: A01, A02, C01, C04, E03, F02, H02, I01, J01, K01, M01.
- "The cards never record a cell type": every one of the 30 cards has `p4_fields.cellular_context` with `target_expression`, `cells_tissue_stage`, `coverage`, `limits`. **Fully UNKNOWN in 8**: A03, A04, A05, B02, C02, C03, D02, E04. The literal phrase "cell type of action" is absent; the field exists.
- Depth: I read `cellular_context` for all 30, and the endpoint, limit and neuron/oligodendrocyte passages for C01, F02, J01, L01, M01, H02. The other 24 are classified from `cellular_context` and candidate name only. `ranking.json` opened (keys: selection_table, units, summary, ...) and not used: I did not map rank to cell type.

## Cards that could say it better (not defects)

| Card | State | Optional text |
|---|---|---|
| **L01** NRF2 (acts on glia: HPA astrocytes 153, microglia 197, neurons 30-51 nCPM) | Its `cellular_context` has no neuron-origin sentence. J01 has it ("the only manipulation that moves GFAP, Iba1, survival, weight, glucose and myelination together is neuronal restoration; astrocyte- or oligodendrocyte-specific deletion gave no phenotype ... unchallenged young mice"). Obeid S7: neuronal restoration reduced astrocyte reactivity and microglial density in a dose-dependent manner. | One sentence in L01 `limits`: "Glial reactivity is reduced by neuronal restoration (PMID 42422765, Fig S7), so a glia-acting agent treats a downstream state; see J01." Orchestrator's call; a card edit owes `check_cards` and the view trio. |
| **A02** proteasome inhibitors | Precedent cells are iPSC-derived oligodendrocytes (HIKESHI), none WWOX. | None; already "none WWOX". |
| **M01** | States the timing itself (radial-glia phase prenatal; "which compartment is reachable after birth"). Nestin-Cre deletion also recapitulates, so the loss side does not separate progenitor from post-mitotic neuron. | None. |

## What this changes

- **Ranking:** nothing. HYP-07 was parked on this logic in July; the cards inherit it.
- **The criterion ADV wanted** exists as `cellular_context` and as class A above. A useful record is one line in `cards/README.md` ("for a class-A candidate, record whether it reaches post-mitotic neurons; reaching oligodendrocytes is not a criterion"), not a new field. I made no edit.
- **ADV's brief:** the count and the "never recorded" claim are file counts and a phrase search; the finding (neuron origin) is already `DL-MECH-031`.

## Verified, assumed, not done

- **Verified this turn:** the paper's MBP, SynI, EF1a, CMV statements, limitations and Fig 6 legend in the held XML; Fig 1 (`gr1.jpg`) panels G-I and M; card census by script (30 cards, 11 naming oligodendro, 8 fully UNKNOWN); DL-MECH-031, HYP-07, CLAIM 003 :84 read.
- **Taken from records, not re-read by me:** the Olig2-Cre and Syn-Cre results (Repudi 2021 via Obeid and CLAIM 003; the held Repudi text was not reopened), the H02 EM figure (3.3x), the L01 HPA numbers.
- **Not done:** the other 24 cards beyond `cellular_context`; mapping ranking position to class; Repudi 2021 re-read; whether hypomyelination drives any behavioural phenotype (nothing in the record tests it).

## Paste line for RP-015

`ADV-827 (2026-12-22, SCI-C): the question was answered 2026-07-09 (DL-MECH-031 "hypomyelination secondary to the neuron"; HYP-07 parked 9/15 -> 7/15; CLAIM 003 :84; cards F02, C01, J01 carry it). The paper's MBP arm did not express (Fig 1M, authors' own tropism caveat, no myelin readout), so the support is the loss side (Syn-Cre vs Olig2-Cre, same lab), not the promoter comparison. No candidate has the wrong cell type; class A (restore WWOX) must reach neurons, class B (glia/oligodendrocyte bypass) is driver-vs-consequence, not cell type. Counts: 30 cards (62 files), 11 name oligodendro, cellular_context in 30/30, fully UNKNOWN in 8. One optional sentence for L01.`
