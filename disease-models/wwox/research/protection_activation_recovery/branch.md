# Which signal stops useful activity, and when does stopping help?

27 December 2026 · [Protection, Activation and Recovery Sequencing](README.md) · [Previous analysis](opposed.md) · [Mechanism and delivery](../resilience_combinations/README.md)

**Decision.** Test whether the circuit loses the input that recruits inhibition while the interneuron can still deliver a normal response to direct drive. This can coexist with protection of the principal neuron. Treat intracellular ATP sensing, extracellular adenosine and ketone utilization as separable processes. All comparisons are experimental. No observation here classifies a human event, establishes a therapy or determines a treatment sequence.

## 1. Does SUR1 couple the signal to the current?

**Subfield check.** In [the postnatal mosaic mouse screen, preprint PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), the CA3 class supplies 68.5% of the positive hippocampal Adora1 difference (2458.20/3589.37 weighted CPM units), despite a Wwox RNA ratio of 1.087 there. Dentate profiles contribute 86.8% of the negative Wwox difference (744.10/857.24), with just three target-arm Wwox molecules detected there. These are signed contributions to different totals. Other classes can offset them. Assignment to a guide does not establish effective loss in any one nucleus.

| Hippocampal glutamatergic class | Matched weight per arm | Wwox | Adora1 | Abcc8 |
| --- | ---: | ---: | ---: | ---: |
| All | 100 | 0.759 | 1.158 | 0.789 |
| CA1 and prosubiculum | 16 | 0.478 | 1.185 | 0.595 |
| CA3 | 39 | 1.087 | 1.214 | 0.841 |
| Dentate | 25 | 0.285 | 1.106 | 0.697 |
| Excluding CA1 and prosubiculum | 84 | 0.815 | 1.154 | 0.817 |
| Excluding CA3 | 61 | 0.587 | 1.101 | 0.758 |
| Excluding dentate | 75 | 0.955 | 1.166 | 0.847 |

**Assembly uncertainty.** The signs for Adora1 and Abcc8 survive each omission, comparison with either control, pooled weighted counts and three or ten depth bands. Kcnj11 moves up (1.176), Trpm4 down (0.716) and Kcnj6 stays close to one (0.978). Of 101 targeted hippocampal excitatory profiles, 28 contain Abcc8, Kcnj11 and Adora1 versus 24.86 expected under independent detection within subclass and depth. Kcnj6 and Adora1 overlap in 85 versus 85.5 expected. Abcc8 and Trpm4 overlap in 19 versus 17.88. These comparisons cannot assign pore identity, membrane assembly or coupling. Only 22 targeted profiles share an exact stratum with another targeted profile. The exact-stratum expectation largely reproduces the observed counts by construction. The coarser comparator sacrifices animal matching and serves only as a check on abundance.

**Counterprediction.** If the guide-associated pattern simply tracks lower mitochondrial pyruvate entry, the Mpc1 group might reproduce it. In its own supported hippocampal excitatory strata Mpc1 is 0.909, Adora1 1.067 and Abcc8 1.271. Even the Adk guide shows Adk 1.121. This weakens a simple transcript-level phenocopy. Different support, uncertain editing and lack of flux measurements prevent a test of pathway order. [Earlier deletion data](opposed.md) also challenge transfer across models.

**Current identity.** CA3 bursting during glucose reduction in ketogenic-diet slices depended on A1 signaling and was sensitive to pannexin and KATP blockade ([PMID 25170119](https://pmc.ncbi.nlm.nih.gov/articles/PMC4617128/), Figs. 1–3). In related work tolbutamide reversed a postsynaptic current while presynaptic suppression persisted ([PMID 20237259](https://pmc.ncbi.nlm.nih.gov/articles/PMC2872120/), Figs. 3–5). In another preparation GIRK2 loss largely removed the postsynaptic adenosine current with presynaptic inhibition retained ([PMID 9331358](https://doi.org/10.1016/S0896-6273(00)80381-5), Fig. 1B). Dentate activity also recruits Kir6.2 through a pump-sensitive mechanism ([PMID 21653873](https://pmc.ncbi.nlm.nih.gov/articles/PMC3133530/), Figs. 1–4). A1 blockade alone cannot assign SUR1.

## 2. Is the adenosine signal a protective brake?

**Source and removal.** Hippocampal excitatory Adk 0.658 (40 UMIs), Nt5e 0.625 (10), Slc29a1 1.043 and Slc29a2 0.954 leave the sign of extracellular adenosine open. Lower production from AMP and lower intracellular clearance could oppose one another. Astrocyte ADK and the direction of equilibrative transport remain unknown. In cultured neurons, somatodendritic release was strongly sensitive to combined ENT1 and ENT2 loss and persisted without CD73 ([PMID 36996110](https://pmc.ncbi.nlm.nih.gov/articles/PMC10083574/), Figs. 4, 6). In electrically stimulated slices CD73 loss reduced the signal and shortened decay ([PMID 23713028](https://doi.org/10.1113/jphysiol.2013.253450), Figs. 6–7). Compare onset and tail separately with matched input and local ATP, AMP and adenosine measurements.

**Price of suppression.** In rat CA1 under nominally Mg-free conditions, the ADK inhibitor 5′-iodotubercidin (experimental probe) shortened evoked seizure duration from 18.5 to 4.1 s (n=12) while baseline transmission fell to 9.1% of control (n=4, separate readout, [PMID 18957298](https://pmc.ncbi.nlm.nih.gov/articles/PMC9972962/), Figs. 4–5). This deliberately hyperexcitable preparation supports a trade-off. It gives no estimate of the trade-off in WWOX. Evidence of protection requires reduced downstream injury or durable improvement after recovery at comparable initial burden.

## 3. Could anaplerosis restore use of ketone carbon?

**Compartment test.** Hippocampal excitatory Sirt3, Oxct1, Acat1 and Bdh1 ratios were 0.858, 0.902, 0.840 and 0.906. Cortical PV ratios were 0.993, 1.030, 1.043 and 1.101. Hippocampal Sucla2 0.901, Dlst 1.081 and Ogdh 0.979 cannot specify the succinyl-CoA pool or turnover. Mmut 0.601 rests on 16 target UMIs. [Earlier normalization checks](opposed.md) limit the case for selective ketolytic loss. At low succinyl-CoA, Sirt3-null mouse cortex homogenates produced about one third as much acetyl-CoA from acetoacetate as controls ([PMID 25863253](https://pmc.ncbi.nlm.nih.gov/articles/PMC4393847/), Fig. 5A and S6). ACAT1 also depends on free CoA and acetylation state ([PMID 23864654](https://pmc.ncbi.nlm.nih.gov/articles/PMC3764825/), Fig. 5). Sirt3 deletion and Wwox targeting are different models.

**C7 challenge.** Triheptanoin (prescription drug for molecularly confirmed long-chain fatty acid oxidation disorders, [US label §1](https://www.accessdata.fda.gov/drugsatfda_docs/label/2023/213687Orig1s003lbl.pdf)) supplies odd-chain carbon. After labelled heptanoate, control and glucose transporter deficiency mouse brain showed about 70% M+3 enrichment in propionyl-CoA and only 2.14% and 2.28% in succinyl-CoA ([PMID 23072752](https://pmc.ncbi.nlm.nih.gov/articles/PMC3564188/), Table 1). Those are enrichments in different pools. They cannot be divided to estimate conversion. In pilocarpine mice triheptanoin altered upstream pools without a detected steady-state brain succinyl-CoA increase ([PMID 20691264](https://pmc.ncbi.nlm.nih.gov/articles/PMC2955820/), Fig. 5 and Table 3). Turnover or glial use could account for that result.

**Combination risk.** In glucose transporter deficiency, adding C7 to a ketogenic diet significantly reduced ketosis in four of eight participants starting above 2 mM beta-hydroxybutyrate ([PMID 37268656](https://www.nature.com/articles/s41598-023-36001-x), Results). Neither a D-BHB monoester nor WWOX was tested. Keep C7 plus D-BHB exploratory. Compare the combination with both constituents and vehicle at fixed glucose. Resolve diet or formulation effects on D-BHB exposure first. Then compare at equal delivered D-BHB, tracing each carbon source separately in neurons and glia. Require increased ketone-derived acetyl-CoA and better second responses without greater recurrence. Improvement from C7 carbon alone defeats the proposed rescue of ketolysis. Preserve D-BHB plus creatine as a distinct reserve comparison where ketone use is demonstrated.

## 4. Does the inhibitory cell fail or lose its input?

**Regional control.** In cortical PV profiles (98 targeted across 45 mice), Adora1 0.891, Abcc8 1.012 and Kcnj11 0.961 differ descriptively from hippocampal excitatory profiles. In cortical excitatory profiles (407 targeted) the same ratios were 1.011, 0.980 and 1.120, with Wwox 0.974. The matched hippocampal PV sample has only five targeted profiles from four mice and zero Adora1 UMIs in the targeted arm. An absent transcript call there is uninformative. A cell-class by region effect remains unresolved.

**Recruitment.** In rat cortical layer 4, adenosine depressed excitatory input to interneurons to 36% of control while the reverse inhibitory response retained 93% (19 pairs per direction, [PMID 27522071](https://doi.org/10.1093/cercor/bhw243), Table 2 and Fig. 4). That contrast concerns connection types. It does not isolate PV neurons. Other preparations show direct suppression of inhibitory transmission too ([layer 2/3 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4398524/), Fig. 3C).

**Channel selectivity.** In a juvenile demyelination model AUT00201 (experimental Kv3 modulator) improved firing in 8 of 13 PV cells, worsened it in 2 and left 3 unchanged. The significant curve in Fig. 6E selects responders ([PMID 41026781](https://doi.org/10.1371/journal.pbio.3003421), Figs. 6–8). AUT1 (experimental Kv3 modulator) reduced both spontaneous excitatory and inhibitory event frequency in an auditory circuit ([PMID 34539351](https://pmc.ncbi.nlm.nih.gov/articles/PMC8446535/), Figs. 1, 8). Neither result identifies the Baylor intervention or demonstrates AUT00206 combination efficacy. Kv7 can also depress PV recruitment ([PMID 35691372](https://pmc.ncbi.nlm.nih.gov/articles/PMC9899633/), Figs. 2, 5, 7). The [Mpc1 study, PMID 35188099](https://pmc.ncbi.nlm.nih.gov/articles/PMC8860443/), Fig. 6 and author response, supports a Kv7 route in principal cells while leaving a KATP deficit unestablished.

## The discriminating comparison

**New hypothesis.** Reduced network drive could protect one cell while depriving another of the input needed to maintain inhibition. During recovery the loss of excitatory recruitment could outlast the metabolic change. This predicts a longer deficit in indirectly recruited inhibition than in direct PV output at the same time and place.

| Result at matched initial input and comparable delivered work | Next decision |
| --- | --- |
| Direct PV stimulation restores late inhibition while indirect recruitment fails. A1 dependence localizes to the incoming synapse. | Prioritize the recruitment route. Test whether removing the brake increases pathological activity or injury before claiming benefit. |
| A1-dependent somatic current disappears with Kcnj6 loss and remains after verified loss of Abcc8 or Kcnj11. | Favor GIRK for that component. A separate presynaptic effect can persist. |
| The converse pattern occurs after matched local ATP/ADP, with restoration by the relevant subunits. | Reopen SUR1 and Kir6.2 in that specific cell and state. An A1-independent current following pump demand supports parallel metabolic sensing. |
| Axonal spikes arrive yet inhibitory charge per spike falls. | Separate vesicle supply, release, chloride driving force and timing. A firing increase alone fails. |
| Local ATP drops first and verified substrate oxidation improves direct and recruited responses at equal work. | Prioritize energy recovery. A rise in bulk ATP alone cannot choose the substrate. |

Measure absolute late inhibitory charge per command including failures, charge per successful axonal spike, timing dispersion, native postsynaptic inhibition, a second useful response, abnormal recurrence and delayed damage separately. A short response is compatible with protection, loss of maintenance or both. No timing observation alone discriminates them.

## Reproduction and limits

Run `python3 -B branch.py CACHE OUT` here with Python, NumPy and a writable cache outside the checkout. The script reuses [the pinned inputs](opposed.sha256) through [opposed.py](opposed.py) and checks [extra byte ranges](branch.sha256) from [UCSC](https://cells.ucsc.edu/?ds=whole-brain-perturb). [Profiles](branch_profiles.tsv) · [Subfield contributions](branch_parts.tsv) · [Co-detection](branch_overlap.tsv).

Postnatal P16 and P37/42 mosaic data. For each target and region separately, match source mouse, batch, predicted group and subclass, and pooled depth quantile bands (five primary, three and ten sensitivity). Each stratum contributes its smallest arm size to each of target, non-targeting and safe-targeting (codes 0, 1, 2). Divide weighted target mean CPM by the mean of the two weighted controls. Retain the original supported strata when excluding a class. Hippocampal excitatory support includes 101, 1,921 and 838 profiles respectively, 40 mice from eight litters. Litter omissions retain the original bands. The same study feeds multiple tables and [earlier findings](opposed.md). All splits and gene comparisons are exploratory, with shared controls, sparse counts and no multiplicity-adjusted inference. Public targeted figure, table, abstract and label checks only. No complete article read claimed.
