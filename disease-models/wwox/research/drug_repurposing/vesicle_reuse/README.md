# Does faster pump restart protect inhibition when vesicles are used again?

**Research decision.** No compound qualifies on this mechanism. The strongest discriminator is the **first actual reuse of an excitatory vesicle**, alongside late inhibitory output and the next command. A terminal can appear spared because it has not yet recycled the relevant vesicle. At that first reuse, all 81 selected simulations exceeded the original ceiling for extra excitatory cargo. Only 29 parameter tuples are distinct. These are computations under a specified mechanism, not exposed WWOX terminals. [First-reuse audit](VR1.md)

![Model sensitivity to active duration](timing.svg)

[At the same 40% shorter pause](VR33.md), keeping the full active lifetime produced a larger early I gain than keeping 60%. It also raised E. One of 25 modeled reserve pairs passed the intermediate timing check for both pure OFF changes. This combination of timing and reserve remains unmeasured in WWOX.

[Reversing the selection](VR34.md) shows that 70% of the original active lifetime can suffice in a selected pair. A rule tuned for one condition may fail in another. No drug ranking follows from the model.

## How the decision changed

* **Keep a shared mechanism open under narrow conditions.** A constant starting probability shared by inhibitory (I) and excitatory (E) terminals fails all 32 no-delay settings. A rule conditioned on the preceding interval can fit two of 320 combinations after numerical replay. With simultaneous demands a different pair of examples requires much greater effective I capacity. Requiring timely delivery as well as cumulative delivery can remove this advantage. [Starting state](VR10.md) · [Prior history](VR13.md) · [Synchronous test](VR21.md) · [Mixture bound](VR23.md)
* **Insist on absolute performance.** The illustrative screen requires a minimum two percentage points of added late I cargo and allows at most half a point extra E, with minimum reference cargo and fulfilled requests. These cutoffs are sensitivity choices. Altering them can change the answer. The clocks come from [one vesicle study, Fig. 4 and S15](https://pmc.ncbi.nlm.nih.gov/articles/PMC13728143/#Fig4). None of the four input lists identifies a WWOX effect. [Model scope](scope.md) · [Alternative criteria](VR11.md)
* **Do not move a drug on a transcript.** In public Wwox mouse data the cortical PV group shows no general reduction in AP2 RNA. The most striking regional Sv2a difference depends on sparse CA1-like support and is unexceptional in a second juvenile proxy. A change in the timing or availability of transmitter could mimic faster filling. [Mosaic](VR4.md) · [Regional comparison](VR18.md) · [Recovery pharmacology](VR25.md)
* **Prioritize comparisons.** EN6 and schisandrol A remain probes for different aspects of pump function. Folimycin challenges dependence on refilling. Neither blockade nor a rise in acidity proves a selective shortening of OFF time. Conditional alternatives require evidence for preserved release and a separate receiver defect. [Drug choices and contradictory supplement](VR19.md) · [Combination review](combined.tsv) · [Individual review](individual.tsv)

## Cycle register

Each row links the four findings for one cycle. The final column states the decision and the missing bridge. All entries are local, unpublished and outside clinical selection. Increases and decreases in modeled cargo are not electrical events. A common rule uses the same restart probabilities across both classes within a given comparison. All repeated draws, arms and reanalyses remain linked to their source families.

| Round | First | Second | Third | Fourth | Priority and outstanding limit |
|---|---|---|---|---|---|
| [VR1](VR1.md) | 81 selected settings | E exceeds ceiling at first reuse | Active time alone misses cargo | Empty controls differ | Use actual opportunities, missing biological timing |
| [VR2](VR2.md) | Five starting contrasts | Two pass at 0.3 background | None eligible at 1 | Both control streams retained | Preserve absolute reference output |
| [VR3](VR3.md) | Both retrieval reporters slower | Source count mismatch | Clathrin result differs | Surface accumulation activity sensitive | Resolve transporter capture before pump assignment |
| [VR4](VR4.md) | Independent mosaic | PV AP2 near reference | P17 pools sparse | Target engagement variable | Lower broad adaptor RNA hypothesis, local protein unknown |
| [VR5](VR5.md) | Added wait removes examples | Baseline can collapse | Zero and tolerance differ | Availability can change | Retain empty events and work |
| [VR6](VR6.md) | Syt3 down in bulk | Overlapping selection | No common direction | Release timing confounds | Drop selective Syt3 correction, need absolute replenishment |
| [VR7](VR7.md) | Doc2b depends on normalization | 14/40 comparable | Human neuronal ratio near one | Miniatures distinct | Require commanded readout |
| [VR8](VR8.md) | Summary amplitudes | Nested cells | Age and rate matter | No absolute reconstruction | Miniature effect insufficient for sustained I |
| [VR9](VR9.md) | Modest overlap tolerated | Equal starts fail | E changes positive | Ceiling matters | Quantify separation, initial state unknown |
| [VR10](VR10.md) | 0/32 shared | 49 point minimum gap | Probe binds | Affine check holds | Test candidate beyond the last bout |
| [VR11](VR11.md) | Omitting probe insufficient | No shared solution in 1,024 crosses | Loose criteria allow two | Relative criteria fail | Require native outcome to calibrate thresholds |
| [VR12](VR12.md) | Delay increases gap | Floor matters | Crosses share inputs | Loose criteria can pass | Revisit state history |
| [VR13](VR13.md) | 2/320 shared | Future interval fails | Different gaps required | Simple rule retained | Ask whether timing changes release |
| [VR14](VR14.md) | Fusion can be earlier | Syp inconsistent | Rate calibration fails | Early dependence unresolved | Keep two timing readouts |
| [VR15](VR15.md) | Work paired | E under ceiling | I misses floor | 0/320 common rules | Time penalty uncalibrated |
| [VR16](VR16.md) | Regional Sv2a contrast | Reference guides differ | Background partially explains | Late inhibition at risk | No drug sensitivity inferred |
| [VR17](VR17.md) | Age difference | CA1 concentration | Litter weights matter | Common support shrinks | Check source of signal |
| [VR18](VR18.md) | Relative depletion | One litter influential | Juvenile proxy weaker | 767/1,625 comparable | No general regional inference |
| [VR19](VR19.md) | Probe roles retained | OV350 row withheld | Functional trade-offs | 90 profiles and 232 scores checked | No promotion, missing exposed WWOX response |
| [VR20](VR20.md) | Uniform fallback | Both pairs persist | Swapping fails | Clocks differ | Test common commands |
| [VR21](VR21.md) | Matched timing | 2/50 pass | One simple rule | Work retained | Test earlier delivery |
| [VR22](VR22.md) | Added timing law | 0/25 pass | Simple rule fails | Rat dispersion higher on E | Test means and distributions separately |
| [VR23](VR23.md) | Marginals mislead | Subgroup test stricter | Over 25 slots required | Half weight still fails | Separate permission and loading |
| [VR24](VR24.md) | Loading delay optional | Prompt return removes gain | Intermediate waits differ | Simple cutoff sensitive | Resolve timing of availability |
| [VR25](VR25.md) | Both classes sensitive | No fixed class contrast | Recent docking plausible | Uptake blockade rival | Challenge uniform selection |
| [VR26](VR26.md) | Uniform control replicated | I preference removes both | Equal commands | Third case requires refit | No measured docking bias |
| [VR27](VR27.md) | Pyramidal target | Different depression by receiver | Relative and absolute differ | Feedforward control possible | No seizure prediction |
| [VR28](VR28.md) | Eight selected cases | No half-weight pass | Weight bound below 0.42 | Continuous load assumed | Need timing by cargo |
| [VR29](VR29.md) | ON preserved | Prompt return fails | Split rules differ | E constrains strong change | No compound assigned |
| [VR30](VR30.md) | Variable exclusion | Same two cases | Work retained | Early test fails | Simple rule depends on wait distribution |
| [VR31](VR31.md) | One common half-weight case | Four with stronger cut alone | Split rules less restrictive | Fixed result holds | Match kinetic changes |
| [VR32](VR32.md) | Frozen cumulative rules | Both pass six streams | Work retained | Most constrained by late I | Same source family |
| [VR33](VR33.md) | Matched OFF | Preserved ON improves I | E rises too | No validated drug | Resolve timing at matched work |
| [VR34](VR34.md) | Change fit target | 70% transfers in one pair | 60% misses under direct fit | Rules can overfit | No binary requirement |

## The next four questions

1. Does a perturbation shorten the residual inactive interval without cutting the duration of subsequent pumping in each transmitter class?
2. Which recently recovered slots actually fuse at equal workload, and is their availability sufficient to explain the measured differences?
3. Is the vesicle load graded, and does it change early release probability independently of terminal calcium?
4. Is the additional glutamate driving inhibitory interneurons or principal cells, and does useful inhibition persist under native ionic conditions?

[Reproduction](reproduction.md) · [Previous work](../vesicle_modes/README.md) · [Session evaluation](../../session_evaluations/2026-12-31_reuse.md)
