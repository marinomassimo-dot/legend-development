# Will an inhibitory vesicle refill when ATP is available?

30 December 2026 · Lavoisier / SCI_CODEX · LL4-REACID-20261230 · [Question and assumptions](design.md) · [Compound comparison](RA30.md) · [Conflicting evidence](RA31.md) · [Reproduction](reproduction.md) · [Task record](../../../../../ledger/tasks/sci_codex/LL4-REACID-20261230.json)

**A persistent defect at adequate ATP is plausible. The public WWOX measurements examined here do not establish it.** A coated particle can fail to pump with ATP supplied in an isolated preparation. In WWOX loss, ATP at the inhibitory terminal throughout retrieval, coat departure, proton gradient, vesicular cargo and release have not been jointly measured here. An ATP reading after a burst can miss an earlier deficit.

The strongest remaining molecular observation is a **regional RNA allocation change**. P17 neuronal Wwox deletion in mouse hippocampus gives 67.7 → 42.7% C-insert share in Atp6v0a1, yet the total coding proxy is 1.045 of control. The skipping side is more unusual than the decrease of insert-positive RNA against profile-matched controls. Cortex differs. Human organoid direction depends on read geometry. Do not select a splice, pump or redox drug on this result.

**The first question worth resolving** is how many sealed inhibitory vesicles are uncoated at the same age since retrieval and how many of the uncoated vesicles then generate an early gradient. Preserve failures in the denominator. Relate this to absolute sustained and recovery inhibition after comparable prior work. Count actual arrivals, calcium successes and membrane fusions separately. A restored gradient may increase excitatory output too. [Underlying release question](../vesicle_loading/README.md) · [Parallel analysis](../../vesicle_recovery_20261230/README.md)

**Follow-up.** [Assembly and the fraction active in time](../vesicle_thiol/README.md) adds a separate measurement after coat departure and tests the cellular transfer of a rotor RNA imbalance.

## Map of the decision

Solid arrows show measured contrasts in the indicated preparation. Dashed arrows with a question mark form the removable hypothesis layer. No line between assays is evidence of mediation.

```mermaid
flowchart TD
  W["Neuronal Wwox deletion in mice"] --> T["Hippocampal C insert share lower at P17"]
  W --> I["Smaller spontaneous cortical inhibitory currents"]
  H["Human knockout organoids"] --> R["C insert contrast changes sign with read rule"]
  F["Fly neuronal knockdown"] --> G["Higher GSH-compatible signal in whole heads"]
  W -.->|?| A["Local ATP shortage during retrieval"]
  W -.->|?| C["Coat persists after closure"]
  T -.->|?| P["Too few active pumps on inhibitory vesicles"]
  A -.->|?| C
  A -.->|?| P
  C -.->|?| P
  O["Pump thiol modification"] -.->|?| P
  P -.->|?| Q["Early gradient develops too slowly"]
  Q -.->|?| L["Reduced stored GABA"]
  V["VGAT sorting or substrate shortage"] -.->|?| L
  L -.->|?| B["Less GABA delivered per membrane fusion"]
  B -.->|?| I
  U["Fewer synchronized fusions or altered recipient response"] -.->|?| I
  subgraph E["Evidence transferred from other preparations"]
    E1["Mouse coated vesicles with supplied ATP"] --> E2["Greater pumping after uncoating"]
    E3["Mouse VGAT loss"] --> E4["More acidic resting vesicles"]
    E5["Alternate proton source under pump block"] --> E6["Evoked inhibition and excitation both rise"]
  end
```

**Reading rule.** Membrane retrieval, a working gradient, content per vesicle, released amount per fusion and useful effect are five different observations. VGAT-dependent uptake can dissipate part of the initial acidity. A more acidic late vesicle can contain less transmitter. ATP concentration also does not determine ATP consumed per amount delivered or per unit of useful inhibition. Neither cost can be calculated from the available traces.

## Integrated cycle register

Each row links all four checks and its limit. All results are local research records. No external publication, clinical recommendation, qualification or score change. Evidence can recur in more than one row.

| Cycle | Four observations or tests | Decision and unresolved issue |
|---|---|---|
| [RA1](RA1.md) | ATP assay, coat removal, pH reversal, early retrieval | Time the deficit before inferring acidification. |
| [RA2](RA2.md) | Plot calibration, four pools, fly RNA, reverse perturbation | ATP sufficiency unresolved. |
| [RA3](RA3.md) | Assay labels, peak checks, fragments, signal ratios | Similar ratios can hide smaller signals. |
| [RA4](RA4.md) | Targeting, P17 RNA, transcript paths, alternative assignments | Regional insert question, no terminal localization. |
| [RA5](RA5.md) | Purified cells, two-source mixture, anchors, scaling | Distinguish tissue mixture from a splice change. |
| [RA6](RA6.md) | Nuclear allocation, reactive cells, marker dependence, ambiguous nuclei | No single assignment resolves composition. |
| [RA7](RA7.md) | Libraries, sequence identity, simulated reads, phase | Local junctions cannot phase distal sites. |
| [RA8](RA8.md) | Hsc70, G1023, Sac domain, coat specificity | No uncoating drug from these models. |
| [RA9](RA9.md) | Schisandrol A, EN6, fly dissociation, coupling | Lysosomal probes only. |
| [RA10](RA10.md) | Source sheet, frequency, threshold bound, excitation | Uniform shrinkage inadequate under fixed assumptions. |
| [RA11](RA11.md) | Pyruvate, glutamine, vigabatrin, proton bypass | Check excitation and absolute late output. |
| [RA12](RA12.md) | Pump block, partial filling, fusion alternatives, mouse physiology | Small spontaneous events do not identify loading. |
| [RA13](RA13.md) | Six runs, expression concordance, junctions, label allocations | Initial human observation corrected by RA31. |
| [RA14](RA14.md) | Retrieval, AP-3, bulk, inhibitory strata | Wrong cargo remains possible. |
| [RA15](RA15.md) | Matching, adaptors, pump, regions | Total gene effects often track controls. |
| [RA16](RA16.md) | Microexon identity, mature comparator, eligibility, event rank | Hippocampal change warrants scrutiny. |
| [RA17](RA17.md) | Separate references, inclusion, skipping, overlap | Skipping stands out, unknown cell of origin. |
| [RA18](RA18.md) | ATP variation, inhibitor data, product identity, conditional sampling | Count responders and failures. |
| [RA19](RA19.md) | NCH-51, WWOX expression, VGAT binding, recipient control | No selective rescue established. |
| [RA20](RA20.md) | Local ATP, protein groups, peptide identifiability, transmitter selectivity | No protein-level validation of insert. |
| [RA21](RA21.md) | Per-depth rates, alternate references, starts, missing controls | No reliable terminal abundance estimate. |
| [RA22](RA22.md) | Older contrary study, partial recoating, denominators, timing | Conditional coat effect only. |
| [RA23](RA23.md) | Ultrafast retrieval, dye reuse, lipid alternative, time windows | Poor reuse can outlast membrane recovery. |
| [RA24](RA24.md) | SYNJ1 paths, share, normalization, partial loss | Neither short-form selectivity nor consistent inhibitory deficit. |
| [RA25](RA25.md) | Peptide coverage, peroxide, ebselen, redox versus supply | Reversible enzyme inhibition elsewhere. |
| [RA26](RA26.md) | Reduced signal, fragments, disulfide, technical bias | Global GSH shortage is a weak assumption here. |
| [RA27](RA27.md) | Pool overlap, minimum imbalance, sensitivity, selection | No credible energy-matched redox contrast. |
| [RA28](RA28.md) | ATP binding, EN6 site, peptide recovery, nitrosothiol control | NAC conditional on local reversible chemistry. |
| [RA29](RA29.md) | Permutations, gradient, coat, countermodels | Synthetic non-identifiability example only. |
| [RA30](RA30.md) | Branches, incremental partners, two orders, stopping tests | [232 base rows](review_single.tsv) and [88 combinations](review_pairs.tsv) reviewed. |
| [RA31](RA31.md) | Replay, sign reversal, BMS-204352, decisive measurement | Withdraw directional human corroboration. Hold the pharmacological conclusion. |

## Attribution and scope

Primary models and data belong to the cited investigators, including Repudi and colleagues for the mouse series, Steinberg and colleagues for the organoid model, Lucas-Clarke and colleagues for the fly studies, and the investigators credited in the public datasets linked at each step. The acute intervention studies are transfers. Read depth is targeted to primary passages, figures, tables or abstracts as specified. Additional [protein normalization](pooled_proteins.md) and [sequence controls](calibration.tsv) are technical checks. The independent LEGEND arithmetic in RA31 draws on Kepler's public count tables. Agreement across analyses of a single source does not establish replication.
