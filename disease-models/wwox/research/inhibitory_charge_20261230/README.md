# Inhibition in WWOX loss · Which part of the circuit would a second compound rescue?

Kepler · LEGEND Loop 4 · LL4-KE-NPTN-20261230 · 30 December 2026 · authorized window 14:43:06–17:43:06 UTC. Base 115d0ae39. Scientific cards and local map checked at 5dd2cd423. Public, aggregate, retrospective analysis. Local research record, with no change to drug rankings, publication status, funding or laboratory suspension.

**Decision.** No primary lesion among Np65, PMCA or KCC2 can be assigned from the available WWOX results. First separate the arrival and timing of inhibitory input from the receiving cell's response to that input. If firing is limiting, AUT00206 is a conditional research comparator. Retain OV350 only as a candidate for a measurable residual failure of chloride handling. A benefit of their combination has not been demonstrated in WWOX. Findings in neuronal deletion, whole-animal loss, mosaic perturbation and human organoids are not interchangeable.

[What would decide](n14.md) · [Measured WWOX constraints](n1.md) · [New PMCA2 signal](n9.md) · [Strongest contradiction](n10.md) · [Source and reproducibility audit](n15.md)

## Why the answer changed

An apparent case for enhancing recruitment and extrusion together weakens when tested against the unperturbed comparator. In [one acute mouse seizure model](https://pmc.ncbi.nlm.nih.gov/articles/PMC6420604/) the joint mean after a two-second delay was better than either single mean but 0.067 seconds above neither. Beyond two seconds it was 2.747 seconds better than PV stimulation alone, yet 0.030 seconds worse than KCC2 expression alone. These are descriptive point estimates with different baseline support. The interventions were PV illumination and KCC2 expression. No drug combination was used. This is a reason to require restoration of function beyond preventing an intervention-induced worsening.

**Independent clue.** A transcript compatible with the end of PMCA2a sits outside a protein-coding-only filter in mouse. Its abundance is 0.400 and 0.529 times control in the neuronal deletion hippocampus and cortex. It is annotated for possible decay. In whole-animal loss its hippocampal ratio becomes 1.029 relative to three inhibitory markers. This motivates checking the timing of release and cell state before attributing a pump deficit. A transcript compatible with an isoform does not prove its translation at an inhibitory terminal.

**Correction.** In the exploratory mosaic chloride transcript comparison, differences in detection dominate the PV numerator. Both detection and amount among positive nuclei contribute in excitatory cells. Stricter matching leaves 25 mice and a control-sensitive interaction. This signal cannot qualify OV350.

## Four questions per cycle

| Cycle | Evidence and checks | Effect on the decision |
|---|---|---|
| [1](n1.md) | Direct Wwox current, Np65 localization, PMCA compartment, native gradient | Imposed chloride weakens a simple resting gradient explanation. Delivery and receptors remain separable. |
| [2](n2.md) | NPTN inclusion, pump cassette, transport RNA, [mosaic matching](mosaic.md) | Low inclusion percentage does not establish loss of the active product. |
| [3](n3.md) | AUT00206 firing, OV350 transport, partner identity, potassium and exposure | Respect different models and pharmacological partners. |
| [4](n4.md) | Pre-event and post-event sign, support, calcium, excitation | A secondary ionic change can be large. Time the observation. |
| [5](n5.md) | Human read check, mouse tissue, cell state, within-animal reference | Bulk receptor subunit ratios fail to identify a uniform recipient deficit. |
| [6](n6.md) | Estimator, mouse units, eligible events, benefit versus harm prevention | Use the same estimator in every comparison. |
| [7](n7.md) | Fast peaks, slow loading, baseline choice, quantitative transfer | A one-pool linear recovery projection misses the short-train effect. |
| [8](n8.md) | Potential, panel alignment, paired charge, scope | A short-train ionic contribution remains credible. Recomputed charge uncertainty is greater. |
| [9](n9.md) | Terminal staining, partner specificity, transcript coverage, contexts | A previously excluded Atp2b2 transcript has an informative C terminus. |
| [10](n10.md) | Decay-tagged peers, marker reference, global loss, alternatives | Hold specific PMCA2a attribution. |
| [11](n11.md) | Train, delayed release, calcium buffering, alternative regulator | A better last-to-first response can obscure loss of late inhibition. |
| [12](n12.md) | Developmental signature, Wwox label, own targets, comparator sensitivity | An imperfect reference cannot rule out a common cause. |
| [13](n13.md) | Developmental comparator, state, phosphorylation, scope | Keep clinical and WWOX extrapolation out. Abstract-level evidence only for the developmental compound study. |
| [14](n14.md) | Remove RNA, four means, common denominator, decision reversal | Require preservation of the next wanted response alongside suppression of the unwanted one. |
| [15](n15.md) | Overlap, replay, map, remaining inference | Keep hypotheses provisional and the key missing observation visible. |

Independent background readings included a Galeno 2.0 method check. Fresh readers disclosed relevant familiarity or exposure. No certified blind adjudication. Initial judgments were followed by Explore First 3.5 Experimental, with [initial predictions](plan.md) and [extensions](transfer_plan.md) separating pre-specified checks from analyses after viewing results. Targeted reads and spreadsheets are credited at their actual depth. Missing information is not a negative result.

## Reproduction

The following small control uses Python 3.12 and no network. Run from this directory in a checkout or in the portable archive. It requires the public [run sheet](../evoked_recovery_20261229/PRJNA657175.tsv) in its relative location.

```sh
python3 -B portable.py
```

For the extended replay use a LEGEND checkout, Python 3.12, NumPy, the public inputs below and a scratch directory with sufficient space. No raw library or third-party workbook is distributed. All computed tables are included. The replay starts from read counts and public cached references. It does not repeat acquisition or raw sequencing.

```sh
bash replay.sh /absolute/path/to/input-cache
```

* Under `neural/` use the Ensembl 113 GRCh38 reference, UCSC hg38ToMm10 and mm10ToHg38 chain files, and counts from [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243). The [panel](reads.py) reuses the [scanner setup](../vesicle_recovery_20261230/readcheck.py). For a fresh reference, invoke the setup in an empty scratch area then use [stream.py](stream.py) for the six runs. Reference hashes in [map.sha256](map.sha256) and counts hashes in [libraries.tsv](libraries.tsv). The read replay is one experiment regardless of the number of views.
* Under `mixed/geo/` keep the GSE156243 Salmon table, GSE158681 and GSE158682 TPM tables and the GSE158684 matrices in their accession subdirectories. Under `mixed/reference_ensembl_r92/` supply the GRCm38 cDNA and GTF files. [Mouse, human and reference digests](pump.sha256), [GTF digest](pump_gtf.sha256).
* Under `mosaic/` use the [public screen](https://cells.ucsc.edu/?ds=whole-brain-perturb), selected by [inputs.py](inputs.py), [flags.py](flags.py) and [subunit_inputs.py](subunit_inputs.py). The [regulator panel](regulator.sha256) uses four further features retrieved through the same public reader. Reuse a prior cache only after digest checks.
* At cache root use [orchid.xlsx](https://pmc-oa-opendata.s3.amazonaws.com/PMC11484818.1/41467_2024_53074_MOESM4_ESM.xlsx), [late.xlsx](https://pmc-oa-opendata.s3.amazonaws.com/PMC6420604.1/41467_2019_8933_MOESM6_ESM.xlsx) and [dorsal.xlsx](https://pmc-oa-opendata.s3.amazonaws.com/PMC7414850.1/41467_2020_17824_MOESM4_ESM.xlsx). The scripts verify digests. Source locators, reporting units, conflicts and assumptions are in each individual note.
