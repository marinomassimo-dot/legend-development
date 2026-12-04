# Perampanel and radiprodil: reviewed corrections of 2026-12-04 (external reports MDT_31 and MDT_26)

Research use only. Not medical advice. No dose, concentration or exposure figure appears here, and nothing here is guidance for any individual.

**Basis.** An external exploratory report comparing perampanel with radiprodil on triggering and recurrence of WWOX-deficient cortical bursts was checked by Strategy Lead against its sources on 2026-12-04. This note records only the checked corrections. It reads no primary full text of its own and carries no read receipt; the numbers below are carried from that written check, each with the figure, species and replicate unit the source gives. The full report stays private. These corrections extend the earlier perampanel analyses (ADV-355, ADV-360, ADV-396) and the 3+3 cards; they do not replace them.

## 1 · Voltage-clamp intercepts, spontaneous burst and late evoked signal (Bretón 2021, PMID 34634460, Fig. 3, Fig. 4B–C, Fig. S3)

| Item | What the source shows | Limit |
|---|---|---|
| Fig. 3 and Fig. S3, intercepts of +6, −31 and −36 mV | Estimated reversal intercepts of the clamped signal in three time windows of the spontaneous burst (mouse cortical slices). | −31 mV is not the membrane potential during the spontaneous plateau. +6 mV fits an excitation-dominated current in the sampled neuron. A two-term split of the intercept gives 108% glutamatergic and −8% GABAergic, which lies outside the physical range: it cannot fix GABA at zero, and 43–50% cannot be called a measured share of preserved inhibitory recruitment. AMPA, kainate, NMDA and circuit contributions are not separated. |
| d-APV in the same preparation | Reversible suppression of detectable events (51 events, 5 slices, 3 animals). | Does not place the effect in the late phase alone. |
| Fig. S3, evoked late signal | Larger in the S-KO, peak 97 ± 31 ms (SD, 6 animals), sensitive to d-APV. | An NMDA-dependent network change that the external report omitted. Subunit and location stay open. |
| Fig. 4B–C, mEPSC | Larger amplitude in KO, from event distributions with nested events. The frequency test (p = 0.5963) compares KO with heterozygote; WT versus KO is p = 2.41×10⁻⁴ in the same KS test on events. | "Amplitude up, frequency unchanged" does not show a purely postsynaptic origin. |

## 2 · Model sensitivity

With the report's own equation and physiological extracellular Mg, the unblock factor is 1.98% at −79.25 mV and 2.78% at −73.62 mV (Bretón Table 1 resting values, WT and KO). At the S-KO mean threshold of Table 1 (−41.32 mV) it is 17.48%; at −45 mV, the value the report chose, 14.43%. These are relative unblock factors, not measured currents, and they do not exclude a tonic or dendritic triggering component. In the tonic model with R_in 143.03 MΩ, a 50 pA step is 7.15 mV, not 20% of the 5.63 mV resting difference. Required current changes under the report's hypothetical spread are scenarios. A component sensitive to APV does not by itself identify GluN2B or an extrasynaptic site. The sign of an excitation/inhibition ratio depends on the parameters and on each population's change; an unchanged ratio can hide loss of both currents.

## 3 · Perampanel at kainate receptors; radiprodil on native receptors

- **Correction of "neither covers kainate".** The primary paper (PMID 35654603) reports subunit-dependent action on recombinant GluK2/GluK5 versus GluK2 alone, and inhibition of the mossy fibre → CA3 kainate current. Action depends on subunit and preparation. Engagement in Wwox cortex is not shown. UBP310 or ACET alone do not resolve the component of all kainate receptors.
- **Gap junction versus pannexin.** Carbenoxolone is non-selective and recovered incompletely in the primary; BB-FCF changed incidence little. Neither assigns a causal fraction to gap junctions or excludes a pannexin role (PAC changed in 10/25 events).
- **Native radiprodil precedent (Liu and Gibb, DOI 10.1111/bph.70630).** In native neonatal rat substantia nigra dopaminergic neurons the maximal partial inhibition was about 40% and attenuated at higher test levels; the recording solution had no added Mg and the probable native composition includes GluN2B and GluN2D. This is the precedent already held in ADV-355/360. It is not a ceiling that transfers to WWOX cortex and not a measure of occupancy in vivo.

## 4 · Quantities that do not decide

The +4/−6 and the 11.4% depend on overlapping assumptions (assignment of the trigger, preserved inhibition) and are not an empirical distance. The 11 slices per arm rest on the spread of the spontaneous interval and an assumed correlation. Table S1 gives 0.84 bursts/min [0.57–1.53]; the 2.29 is derived from the median interval in the text (26.2 s), and LEGEND had already recorded that the two do not reconcile. Four slices from three animals and the carbenoxolone p-values do not validate the power for another contrast. Age, region, cell type and nesting matter. The GRIN gain-of-function result is a developmental precedent, not a measure of benefit in WWOX.

## 5 · Kainate subunits: mRNA abundance, protein and assembly kept apart (external report MDT_26, verified in ADV-467 against primary records, 2026-12-04)

**Basis.** Every number below was recomputed by the ADV-467 window from the public GEO processed files (series GSE158682, GSE158681, GSE156243, GSE215425; derived tables in `advisor_pilot_20261113/brainstorm_20261116/adv467_mdt26_kainate_verification_sci_20261204/out/`, files `group_means_and_ratios.tsv` and `stouffer_check.tsv`); 40 of 40 values the external report printed were reproduced at one decimal. This note cites those records and that recompute, not the report. The literature records were read at abstract level and their identifiers were resolved again on 2026-12-04 (PubMed): PMID 26448475 = Watanabe-Iida 2016, J Neurochem, DOI 10.1111/jnc.13384; PMID 22509486 = Reiner 2012, Cell Rep, PMC3324185, DOI 10.1016/j.celrep.2012.01.003; PMID 1373632 = Herb 1992, Neuron, DOI 10.1016/0896-6273(92)90098-x; PMID 28235805 = Pressey 2017, J Biol Chem, PMC5391750, DOI 10.1074/jbc.M116.767236; PMID 35654603 = Taniguchi 2022, J Neurosci, PMC9295835, DOI 10.1523/JNEUROSCI.2397-21.2022.

### 5a · Subunit mRNA in the mutant or knockout arm (limited mRNA facts, three limits below)

Values are the mutant or knockout arm mean (control arms give the same hierarchy). Unit: TPM summed to gene for the mouse P17 series; CPM computed from the count table for the organoid and the P47T series. Gene order Grik5 / Grik4 / Grik3 / Grik2 / Grik1.

| Model (series; species, tissue, age) | Unit | Replicate unit, n mutant (n control) | Mean values, five genes | GluK5 over GluK1 (ratio of means) |
|---|---|---|---|---:|
| GSE158682; mouse cortex, Syn-Cre deletion, P17 | TPM | animal, 3 (4) | 182.4 / 8.4 / 11.1 / 5.8 / 4.6 | 39.9 |
| GSE158681; mouse hippocampus, Syn-Cre deletion, P17 | TPM | animal, 3 (2) | 145.2 / 17.4 / 3.5 / 8.1 / 4.4 | 32.9 |
| GSE158681; mouse hippocampus, Nestin-Cre deletion, P17 | TPM | animal, 2 (2) | 161.9 / 19.5 / 3.2 / 9.0 / 4.0 | 40.6 |
| GSE158681; mouse hippocampus, germline knockout, P17 | TPM | animal, 2 (3) | 80.9 / 10.0 / 3.3 / 10.8 / 5.8 | 13.8 |
| GSE156243; human cerebral organoid, WWOX knockout, 15 weeks | CPM | organoid, 4 (2); one parental line | 214.0 / 11.6 / 45.8 / 7.9 / 1.5 | 143.3 (GRIK1: 25 to 82 reads per library) |
| GSE215425; mouse prefrontal cortex, P47T allele, adult | CPM | animal, 5 (5) | 400.8 / 34.6 / 93.3 / 31.5 / 12.3 | 32.6 |
| GSE215425; mouse parietal cortex, P47T, adult | CPM | animal, 5 (5) | 375.2 / 25.2 / 94.2 / 39.5 / 14.5 | 25.9 |
| GSE215425; mouse hippocampus, P47T, adult | CPM | animal, 5 (5) | 323.4 / 66.3 / 31.3 / 50.7 / 15.9 | 20.4 |
| GSE215425; mouse cerebellum, P47T, adult (fourth region of the same series) | CPM | animal, 3 (4) | 89.4 / 21.1 / 87.4 / 90.9 / 25.1 | **3.6** |

- **What may be said.** In bulk mouse tissue at P17 and in adult forebrain of the P47T series, Grik5 mRNA is 13.8 to 40.6 times Grik1 mRNA in the P17 rows and 20.4 to 32.6 times in the three P47T forebrain regions. This is the baseline of these tissues: the same ratio of group means in the control arms is 16.9, 24.3, 25.5 and 40.4 in the four P17 contrasts (about 17 to 40) and 24.0, 26.8 and 27.2 in the three P47T forebrain regions (about 24 to 27). It is not a finding specific to Wwox deficiency. The four P17 contrasts are four knockout or deletion models from two GEO series (GSE158682, GSE158681), not four series; whether they share animals or litters is not stated in any record (limit 3).
- **What may not be said.** "Every model" does not hold: the organoid ratio (143) rests on a GRIK1 denominator of 25 to 82 reads per library (four knockout organoids), the organoid control arm (760) and the P47T cerebellum control arm (3.9) lie outside the band like their mutant arms, and in P47T cerebellum Grik5 is not the top subunit (3.6; Grik2 and Grik3 are of similar size).
- **Contrast signs (knockout over control, log2 fold change with a pseudocount of 0.1; four mouse P17 contrasts; `stouffer_check.tsv`).** Grik3 −0.55 and Grik2 −0.38 (negative in 4 of 4 contrasts), Grik4 −0.29 (4 of 4), Neto2 −0.39 (4 of 4), Slc12a5 −0.35 (3 of 4), Grik5 +0.22 (3 of 4 positive), Grik1 about zero (+0.03). In the three P47T forebrain regions Grik2 −0.26, Grik3 −0.22, Slc12a5 −0.21 and Neto2 −0.13 (3 of 3), effects near −0.2 log2. Signs and means reproduce the external analysis within 0.03; its z, p and q values could not be reproduced (the per-contrast test is not named) and are not carried, except that the Neto2 bulk q = 0.074 printed in its own table is cited as printed and was not recomputed.
- **Single-nucleus data (GSE158684, hippocampal nuclei).** The direction reproduces (for example Wwox detection in excitatory nuclei falls from 30% to 5%); absolute fractions differ by 2 to 11 points with the classifier; detection fraction is not abundance.

**The three limits that travel with every item above.**

1. **mRNA only.** No protein, surface or current was measured in any of these series. Transcript levels do not establish the number, composition or localization of receptor complexes (the circuit analysis already says so).
2. **Age and unit differ.** Mouse series are P17 bulk in TPM; the organoid is 15 weeks, P47T is adult, and both give CPM computed here. TPM and CPM close to different totals, so absolute values are not comparable across series; only the within-series ratio is.
3. **Replicate units.** Two to five animals per arm; whether the four P17 contrasts share animals or litters is not stated in any record. The three P47T forebrain regions are the same ten animals (sample titles repeat across the three columns), so "same sign in three regions" is one set of animals seen three times; treating regions as fully correlated moves the Grik2 z score from −3.9 to −2.2 in a sensitivity analysis. The single-nucleus data are one aggregated pool per arm: nuclei are not replicates and no per-nucleus q-value carries population meaning.

### 5b · Assembly rule and protein hierarchy, beside the mRNA hierarchy

- **Obligate partner (supported; recombinant or adult wild-type mouse; abstract level).** GluK5 (KA-2) alone gives no agonist-sensitive channel and gives currents with GluR5 or GluR6 (PMID 1373632, rat clones). Retention motifs keep GluK5 homomers from the plasma membrane, and GluK2 with GluK5 assembles 2:2 (PMID 22509486). GluK4 and GluK5 are high-affinity subunits that require co-assembly with GluK1 to GluK3 for functional expression (PMID 26448475; this is the background statement of its abstract, whose own measurement is the adult-mouse protein quantification below). Detection of Grik4 and Grik5 mRNA in the same nuclei is therefore compatible with each pairing with a GluK1 to GluK3 subunit and shows no co-assembly with each other.
- **Protein hierarchy (adult wild-type mouse hippocampus and cerebellum, quantitative western blot of P2 and postsynaptic-density fractions; PMID 26448475).** GluK2 and GluK3 are the major subunits, GluK5 is additional, GluK4 is very low and GluK1 is below detection; low-affinity subunits (GluK2 plus GluK3) exceed high-affinity ones (GluK4 plus GluK5) several times. Beside it, P17 Syn-Cre hippocampus mRNA has Grik5 about 18 times Grik2 (145.2 against 8.1 TPM, table above). Age differs and no Wwox deficiency is involved, so this compares orders, not values; it shows by measurement that an mRNA hierarchy is not a receptor hierarchy.
- **Why GluK5 matters for perampanel at all.** In the primary paper (PMID 35654603) negative modulation of kainate receptors needs GluK5 as a channel constituent, and Neto auxiliary subunits make GluK2-containing receptors more sensitive. GluK5-rich mRNA is therefore a necessary-type compatibility at transcript level only: it gives no GluK5-containing receptor fraction, no surface expression and no current in Wwox-deficient neurons.

### 5c · Neto: hypothesis only

Neto1 and Neto2 are auxiliary subunits of kainate receptors. PPHY is an instance of the PPxY pattern (x = H); on NETO it is a candidate motif, not a demonstrated binding.

- **Sequence (UniProt entries fetched 2026-12-04; scan `ppxy_scan.tsv` in the ADV-467 folder).** No PPxY or LPxY motif in human GRIK1 to GRIK5 (918, 908, 919, 956 and 980 residues). NETO1 (533 residues) has PPHY at position 390 and NETO2 (525 residues) has PPHY at position 395.
- **No record of WWOX with NETO.** Negative: PubMed title and abstract search `WWOX AND (NETO1 OR NETO2)`, no date limit, 2026-12-04, 0 records; the interaction databases STRING and IntAct held no NETO1 or NETO2 link to WWOX on 2026-11-19. Absence of evidence, not evidence of absence.
- **What the motif argument covers.** Absence of the canonical motif removes one direct route to the pore-forming subunits. It does not exclude another WW-domain ligand class, a second WW domain or an adaptor; PPHY on NETO is a candidate motif, not a demonstrated binding.
- **Neto2 fall.** Bulk Neto2 is lower in 4 of 4 mouse contrasts and 3 of 3 P47T regions (shared animals), with q = 0.074 as printed; the single-nucleus fall is one pool per arm. It is a small mRNA sign.
- **Chain from Neto to KCC2 to chloride (not carried as supported).** In cultured mouse hippocampal neurons (PMID 28235805) GluK2 and Neto2 each raised total KCC2, only GluK2 raised surface KCC2, and GluK2 shifted E_GABA. The record says nothing about WWOX or loss of function.

## What this does to the decision, and what it does not change

- **Does:** keeps two coherent comparisons. Perampanel on early recruitment with an AMPA reference that separates the kainate contribution. Radiprodil against partial NMDA block at comparable NMDA charge, with physiological Mg. Initial recruitment is held common and recurrence is measured separately; currents and inhibitory recruitment are reported in absolute terms beside their ratio. Radiprodil moves up if it reduces recurrence with initial recruitment and inhibition preserved beyond the partial-NMDA comparator. Perampanel moves up if it reduces pathological triggering while preserving physiological recruitment and the inhibitory response, with an attributable AMPA/kainate share. Existing traces with the needed resolution are looked for first.
- **Does (section 5):** states the kainate-subunit mRNA facts with their limits, so that a GluK5-rich transcript hierarchy is not read as a receptor hierarchy, and marks Neto as a hypothesis with its missing record. A comparison of protein and surface level of GluK2, GluK5 and Neto2 in Wwox-deficient and control cortex at P17 is the readout that separates "mRNA moved" from "receptor moved".
- **Does not change:** the order of the two comparisons, the ranking, the 3+3 count, any combined proposal or any outside commitment. Without a measured separation the reports justify none of these. The existing verdict also stays: transcript levels do not establish receptor complexes, and the RNA sign does not establish a functional drug effect.
- **Not claimed:** efficacy of either compound, any exposure or regimen, any transfer from rat dopaminergic or recombinant systems to WWOX cortex, any perampanel effect at kainate receptors in Wwox-deficient tissue, any WWOX–NETO or WWOX–GluK interaction.

## Not integrated here, with the reason

- **Kainate-subunit report (MDT_26).** Integrated in section 5 after its verification (ADV-467). An earlier version of this note had stopped it for lack of a readable verdict.
- **Left out on purpose:** the wording that GluK5 assembles with GluK4 (no record read supports it; both need a GluK1 to GluK3 partner); the sentence that a conserved receptor repertoire keeps kainate receptors available as a target (mRNA is not evidence of that); the report's explanation of the Grik4 bulk-versus-nucleus discrepancy by cell composition (the closure argument gives the opposite sign and glial classes also change, so the discrepancy stays open); the nucleus-level q-values (one pool per arm); anything the report states about perampanel efficacy; the Neto-to-KCC2 chain as a supported mechanism.
- **Not checkable, so not carried:** the external analysis's own test implementation, its knowledge-base counts, its tissue-atlas baseline, and whether the cortex and hippocampus libraries of the P17 series share animals.
