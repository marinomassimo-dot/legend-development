# WOREE | When to compare nicotinamide, pyruvate and a third component

**Decision for research.** Start with nicotinamide (NAM) and pyruvate separately and together only if initial recruitment is comparable, the next response fails, and pyruvate entry and use can be measured. Preserve glucose in the comparison. Look for an additional mechanism before adding coenzyme Q10 (CoQ10). A low starting phosphocreatine pool calls for a different creatine comparison. [Underlying read check](reads.md) · [Matrix NAD](resilience.md) · [Decision framework](decisions.md) · [Overview](README.md)

## 1. What the strongest combination result actually compares

**An axonal result.** [PMID 43099300, Figs. 5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC13812237/) reports primary mouse retinal ganglion cells from postnatal days 2–3. The mixture was present for 24 hours before axotomy. The [Fig. 6B panel](https://pmc-oa-opendata.s3.amazonaws.com/PMC13812237.1/BIOF-52-0-g005.webp) labels the following median differences in an axonal ATP reporter. Values are mixture minus vehicle in YFP/CFP ratio units.

| State | Vehicle / mixture observations | Difference | Reported p |
|---|---:|---:|---:|
| Before injury | 143 / 133 | +0.06 | 0.2529 |
| Immediately after injury | 246 / 201 | +0.35 | 0.0026 |
| Day 1, surviving | 89 / 71 | +0.74 | 0.0329 |
| Day 1, regenerating | 48 / 66 | +0.83 | 0.0003 |

The legend reports four independent experiments. Counts within the graph should not be read as independent animals. The groups differ in size and day-one comparisons condition on survival or regeneration. The panel does not measure ATP production rate, phosphocreatine refill or evoked transmission. A significant contrast after injury and a non-significant baseline do not test the treatment-by-injury interaction.

**The missing comparison.** The neural experiment compares the mixture with vehicle. Single-agent metabolic experiments in the same paper use astrocytoma cells. They cannot establish that the third component improves axonal recovery beyond the pair. The product is reported as CoQ10. Neither a reduced ubiquinol formulation nor a route through FSP1 can be assigned from this result. The earlier [mouse optic nerve comparison, PMID 33318177, supplementary Fig. S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC7776900.1/pnas.2014213117.sapp.pdf#page=8) includes separate NAM and pyruvate arms. Approximate injury fractions 0.71, 0.50, 0.44 and 0.30 yield a multiplicative reference of 0.50 × 0.44 / 0.71 = 0.31. This rough reconstruction provides little reason to invoke synergy. It is not a formal interaction test.

**Counterexample to using survival.** During severe mitochondrial depolarization in sensory neurons, ATP fell below 15% of control within four to six hours in both wild type and Sarm1-null cells [PMID 25009267, Figs. 1 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4087211/). Survival with residual glycolysis can coexist with severe ATP depletion. Conversely, cutting axons can place ATP loss downstream of SARM1 [PMID 34779400, ATP loss and mitochondrial stalling](https://pmc.ncbi.nlm.nih.gov/articles/PMC8612704/). The order depends on the insult. [PMID 25594179, Fig. 5C–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC4306654/) used methyl pyruvate after axotomy. That ester and injury endpoint cannot establish that ordinary pyruvate will enter intact WWOX terminals.

## 2. A more discriminating alternative to adding extra fuel

**Three edges with different support.** Reduced Slc25a51 caused lower mitochondrial NAD and impaired SIRT3-related deacetylation in a hepatic model [PMID 35932995, Figs. 4–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC10080998/). [PMID 39546604, Figs. 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC11567002/) links SIRT3 to mitochondrial pyruvate accumulation in HEK293 cells and to MPC1 acetylation in mouse brain. In hippocampal terminals, wild-type MPC1 restored vesicle retrieval after MPC1 knockdown, while a K45/K46 acetylation mimic did not. The uptake panels in 4B and 5B share controls. A substitution is an imperfect mimic. No one experiment establishes the full SLC25A51 to SIRT3 to MPC1 sequence in a WWOX interneuron.

**Substrate challenge.** [PMID 37988067, Fig. 4F–I and statistical tables](https://pmc.ncbi.nlm.nih.gov/articles/PMC10660140/). In hippocampal terminals after 100 impulses at 10 Hz, larger fractional retrieval block means poorer vesicle recovery. Reported means ± SEM are from a vGLUT1 reporter. This does not resolve inhibitory output.

| Substrate | Control | Sirt3 knockdown | Observation |
|---|---:|---:|---|
| Lactate plus pyruvate | 0.14 ± 0.02 | 0.40 ± 0.05 | Sirt3 re-expression gave 0.19 ± 0.01 |
| β-hydroxybutyrate | 0.13 ± 0.03 | 0.36 ± 0.05 | Providing a fuel downstream of MPC did not eliminate the deficit |
| Glucose | No matched value used here | 0.18 ± 0.04 | A glucose condition reduced the block versus lactate plus pyruvate under knockdown |

The first comparison used 13 control neurons from seven cultures, 11 knockdown neurons from five cultures and six rescue neurons from two cultures. Glucose knockdown used ten neurons from three cultures. Ketone conditions had 19 neurons each from seven and five cultures. The excess block is 0.26 and 0.23 in the two oxidative conditions. Their difference of 0.03 is descriptive. These groups cannot establish equivalence between fuels, and the glucose observation is not a full interaction. The paper and the later MPC1 study share investigators and complementary assays.

**Discriminating prediction.** If the only restriction is mitochondrial pyruvate entry and ketone uptake and oxidation are intact, a ketone should bypass it. If both fuels fail despite verified delivery and glucose can still support retrieval, consider broader oxidative dependence, including SIRT3. A failed ketone test is uninformative if the cellular transporter is limiting. Conversely, pyruvate can promote cytosolic NADH oxidation through lactate dehydrogenase without entering mitochondria. A neuronal soma study used this property to restore the baseline redox ratio [PMID 35999055, discussion and Fig. 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC9525167/). Therefore separate cytosolic redox, matrix uptake, labelled oxidation and terminal output. Under glucose, pharmacological MPC blockade spared basal presynaptic ATP in the reported control of PMID 39546604, Fig. S2B as described in Results. Basal ATP alone may miss impaired transport.

## 3. Which probes change the decision?

**NAM has two plausible effects.** A recombinant assay found NAM can inhibit human SIRT3 [PMID 25221980, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164625/). Broad sirtuin inhibition in a high-exposure cardiac cell system lowered pyruvate dehydrogenase and ATP synthase activity [PMID 29330215, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6449058/). Neither establishes the free NAM concentration or the net effect in neuronal mitochondria. NAM can also supply NAD. In deficient human ALS motor neurons it increased mitochondrial NAD and respiratory capacity [PMID 33184465, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8027637/). In rotenone-stressed cortical cultures NAM pretreatment raised ATP-linked respiration from 73.1% to 94.86% of control without fully restoring maximal respiration [PMID 41639284, Fig. 2C–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC12921318/). None tests the present combination in WOREE. Compare NAM with another precursor at matched restoration of matrix NAD only if precursor conversion is safe in the model. A selective fall of MPC function, pyruvate oxidation and repeat performance with NAM would change the choice.

**C12 as a neuronal probe.** The coumarin called C12 in [PMID 28711502, abstract](https://pubmed.ncbi.nlm.nih.gov/28711502/) was identified with an acetylated MnSOD substrate. In the ALS study [PMID 33184465, Fig. 6 and supplementary Fig. 5 as described in Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8027637/), it increased thermal stability of SIRT3 relative to a SIRT1 control and reduced mitochondrial acetylation. A higher exposure was cytotoxic. This offers an independent chemical comparison with NAM. Neither an MnSOD readout nor global deacetylation proves improved MPC1 transport. Do not equate this research probe with a clinical candidate.

**SKLB-11A as an orthogonal probe.** [PMID 40454347, Figs. 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12123458/) adds a mass-spectrometric deacetylation readout, direct binding and a co-crystal to a fluorimetric screen. Functional work is mainly cardiac. Demonstrate neuronal target engagement and loss of the relevant effect when SIRT3 function is absent. If the two probe classes change generic acetylation but neither restores mitochondrial pyruvate use, stop attributing the transport defect to reversible SIRT3 control.

**Honokiol can mislead.** In isolated patches honokiol prolonged GABA receptor current deactivation from 77.1 to 113.5 ms, about a 47% increase, three patches [PMID 22445602, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3652012/). The final value is 147% of baseline. A larger inhibitory charge could therefore arise postsynaptically. [PMID 41354028, Fig. 2C](https://pmc.ncbi.nlm.nih.gov/articles/PMC12757017/) also reports an auditory threshold benefit in male Sirt3-null mice. A separate [amyloid model, PMID 34752757, abstract](https://pubmed.ncbi.nlm.nih.gov/34752757/) supports a SIRT3-dependent component. Neither establishes MPC1 mediation. Measure direct GABA responses separately if retaining this mixed comparator.

## 4. Smallest informative comparison

| Observation before intervention | Next comparison | Result that changes direction |
|---|---|---|
| Initial PCr low, fractional refill preserved | Creatine versus control with verified loading | PCr increases without a better next response, or pathological recruitment increases |
| First response and initial PCr preserved, slow refill with intact pyruvate use | Vehicle, NAM, pyruvate and pair on equal glucose | Pair fails to improve repeat output over the better constituent at comparable initial workload |
| Matrix NAD low despite available cytosolic NAD | Test transport and membrane potential separately | Correcting the driving force suffices, or increased import does not improve function |
| Oxidative substrates fail and SIRT3 activity appears limited | Compare C12 and SKLB-11A as mechanistic probes, with genetic attribution | Improvement persists without SIRT3 or is confined to the reporter |
| Pair helps but a residual CoQ limitation is measured | Compare pair versus pair plus chemically defined CoQ10, with vehicle and CoQ10 alone | No added repeat response, or benefit explained by greater survival alone |

The last comparison asks whether CoQ10 adds value on top of the pair. A three-way interaction requires the other pairs and individual components in a complete factorial comparison. If the primary defect is established local SARM1-dependent NAD consumption, first use the [target-controlled comparison](README.md). Preserve physiological output and test pathological activity separately. All choices remain preclinical hypotheses.
