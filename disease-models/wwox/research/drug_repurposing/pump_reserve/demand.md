# P6 · Falsifying a recovery readout

## Independent checks in the literature

[GLT-1 stoichiometry, PMID 9822723](https://pubmed.ncbi.nlm.nih.gov/9822723/), abstract. Current reversal in a heterologous system supports inward movement of three sodium ions and a proton with each glutamate, coupled to one K exported. Less uptake may reduce both the Na entering astrocytes and a component of K entering extracellular space. The mass balance by itself cannot predict net K clearance in a circuit.

**Opposite pressure.** [Rat hippocampal slices, Fig. 2A–B and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC5108912/), the same paper used for Na kinetics in P3. Brief broad glutamate transport inhibition increased peak extracellular K to 138 ± 15% of control (P = 0.004) and the first eight seconds of K burden to 140 ± 9.6% (P = 0.0043), eight slices from seven rats. Field potential amplitude fell to 70.9 ± 10.9% while duration rose from 10.8 ± 1.2 to 27.7 ± 6.4 seconds (n = 7). The simple prediction of a smaller K transient due to less K exported is inadequate for that preparation. Lower Na recruitment of the pump, extended receptor activity and different circuit work can all contribute. The concentration in the slice interior was uncertain. This is a separate endpoint, not an independent replication of the paper. Electrical input alone does not ensure matched release, response or work.

**Phase matters.** [Rodent hippocampal slices, PMID 40387502](https://pmc.ncbi.nlm.nih.gov/articles/PMC12313005/), Fig. 3A–C and associated decay analysis. Partial inhibition biased toward α2β2 raised the peak to 116 ± 5% of control (P < 0.05), with the reported post-stimulus decay rate at 96 ± 6% (P = 0.52). Broader inhibition yielded 143 ± 13% and 57 ± 8%, respectively (both P < 0.05), four slices per condition. The decay rates differed between inhibitor levels (P < 0.01). Preferential inhibition is not cell specificity. Basal K can also shift under the broader perturbation. No equivalence follows from the first decay test. This is a warning against assigning the entire post-train tail to glia. These targeted primary results are outside WWOX.

## Replay

Run [P3](kinetics.md) and [P4](fixed.md) first in the same scratch folder. Then use the same Python environment.

```bash
python3 -B mimics.py "$D"
python3 -B mimics_compare.py "$D"
```

[Design](P6-design.md). The reference for the improvement test is the unsupported lesion with full workload. The healthy resting concentrations remain the common origins for absolute burdens. The new negative controls change only stimulus-dependent inputs. In global conditions the direct ATP expense and both ionic loads scale. In the Na-only alternatives the other ATP expense and K input do not change. In the coupled alternative the missing charge is assigned to reduced forward glutamate transport. K input falls by one third of the Na decrement multiplied by the volume conversion factor. These proportional changes are illustrative, not estimates of actual transporter fractions. The program checks the imposed charge differences. It neither models glutamate levels nor simulates neuronal suppression. The labels designate scenarios that could produce such loads.

[Mimic table](mimics.tsv). The column Na_ATPok_Kworse counts any positive Na gain, no lower ATP nadir within tolerance, and unchanged or greater K burden, irrespective of the threshold. The pass column requires the prespecified joint response. The next two columns count discordance against paired support at full work in each direction. The final column counts parameter blocks in which the current contrast passes more often. [Counterflux table](mimic_switch.tsv) switches from the Na-only to coupled 80% Na arm. [Increment over both singles](mimic_single.tsv) requires beating the stronger single per endpoint, using an additional burden floor for both singles. Repeated profiles are technical scenarios only. The computed fractions are not estimated rates of confounding in a real experiment.
