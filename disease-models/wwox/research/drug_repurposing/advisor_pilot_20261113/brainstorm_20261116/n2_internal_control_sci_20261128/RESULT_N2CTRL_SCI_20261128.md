# Result: N2 at one distance cannot replace a distance series (SCI, 2026-11-28; hypothesis level; reference genotype class only; no consumer file edited; not medical advice)

Pre-registration: `PREREG_N2CTRL_SCI_20261128.md` (sha256 `072bc3cb4b31f3c265f8244c8eda1d4fbe9301ba7a87f82ff2152f61fcbcd62e`),
written before the run but **not blind** (ADV-314 had printed the means). Arithmetic: `n2_control.py`, output
`n2_control_output.txt`. Own computation, not independently checked. No new reading of any source.

## Verdict: NOT DECIDABLE on the held figure; the design choice does move

D (the S-KO minus S-Control difference of mean N2 minus mean N1, in which a common onset offset cancels), Repudi 2021
Fig. 5D(ii), 8 slices per group from 5 control and 6 S-KO mice (slice as unit):

| | value |
|---|---|
| H-offset / H-prop-all / H-prop-N1 predict | 0.00 / +1.30 / -0.74 ms |
| D from means | +0.88 ms |
| D with N2 medians (N1 means) | **-0.19 ms** (the counterexample asked for: the sign changes) |
| approximate 95 percent interval, any within-slice pairing, SD(N1) 0.3 to 1.0 ms swept | at its narrowest -2.2 to +3.9 ms: **all three values inside** |
| slices per group to tell offset from fractional slowing | 76 to 216 |
| slices per group to tell offset from N1-only slowing | 234 to 663 |

* N2 spreads widely between slices (SD 3.0 ms control, 4.5 ms S-KO, from marker readbacks, three or so per group
  approximate). N1 per-slice values are not stored, so its SD is swept, not measured.
* Pairing N1 and N2 within a slice does not rescue the contrast: even the most favourable correlation leaves tens of
  slices per group at the least demanding of the three comparisons.
* For comparison, a slope from four distances (public Rictor deposit, `doi:10.5061/dryad.gk117`, ADV-307 per-slice
  fits; another line and age): between-slice SD 0.15 ms/mm in controls, 0.93 in knockouts, 3 slices each. To see the
  slope difference that would carry the whole 0.74 ms shift if it were fractional slowing (1.08 ms/mm), the normal
  approximation gives about 6 slices per group with the pooled SD, and under 2 (not a meaningful number) with the
  control SD. These are planning values from six slices, with early recruitment not controlled (ADV-307).

## What it changes, and what it does not

* **Design:** do not offer "N1 and N2 at one distance" as a cheaper route to separate onset offset from propagation.
  Keep the distance series in the RP-049 resume condition; record N2 as a second readout, not as the control. A slice is
  not an animal: the animal-level requirement is not computed here.
* **No claim moves.** ADV-314's statement (N2 cannot serve as the internal control) holds; this adds the interval, the
  sample sizes and the comparison with a distance series. No direction for any compound follows.

## Missing observation (route 1, as the brief asks)

A Wwox-deficient recording with earliest-component latency at three or more measured distances, stimulus intensity and
absolute early recruitment, from named animals. Not found: ADV-298 (held sources), ADV-306 (public deposits; not
Wwox), and two PubMed queries on 2026-11-28 by SCI:
`WWOX AND (brainstem response OR evoked potential OR conduction velocity OR nerve conduction)` returned PMID 32000863
(Cheng, whole-path Tc-MEP, already counted) and PMID 35053314 (a Parkinson transcriptome study);
`lde rat AND (hearing OR auditory OR audiogenic)` returned PMID 19500159 only (abstract read: EEG and audiogenic
seizures, no evoked-potential latency stated; full text not held). Two queries are not an exhaustive search. The peak
intervals of evoked potentials would separate an early delay from central conduction, but no held Wwox evoked-potential
row of ADV-298 gives per-peak values.

**Resume:** such a recording appears, or an operator-reserved data request is authorised.
