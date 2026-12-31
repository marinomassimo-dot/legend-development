# Cycle 395 · A finite estimate can still fail quality control

**Decision.** The direction of a frequency effect on useful output per command is unresolved. A pattern measured on fully accepted trains cannot be applied to all commands. Preserve tissue associations and the conditional prediction that the first event can overstate readiness. Do not rank drugs by the apparent high-frequency deficit.

[Design and second reading](design395.md). Same healthy mouse r2.1 recordings. The denominator is all available trains on retained inhibitory PV to excitatory connections observed at both 20 and 100 Hz with a 250 ms pause. It does not include absent recordings or excluded connections. Each command is evaluated once per target, so source impulses can recur across targets.

**Support.** All commanded sequences comprise 68 links, 58 sources, 51 slices and 529 versus 418 trains. Conditioning on at least one fully usable 12-event train at each rate leaves 30 links in 23 slices. Requiring each train to pass then leaves 188 and 160 trains. Earlier analyses are conditional on this selection. [Denominators](opportunity395.tsv).

**Failures.** At 100 Hz the three followers have 1,254 opportunities. Of these, 53 recorded no spike, 23 multiple spikes, 55 unknown source count or timing, 585 a single timed spike but rejected fit, and 538 an accepted fit. All 585 rejected fits have finite amplitudes. A model estimate does not overturn its quality flag. At 20 Hz the corresponding counts are 143, 0, 78, 297 and 1,069 of 1,587. The accepted fraction weighted by slice, driver and connection is 71.4% versus 41.2% on followers but 70.0% versus 73.2% at restart. On the 23 common slices, retaining all trials on those selected links, follower availability instead changes from 84.9% to 88.2%.

**Bounds.** At 0.25 mV the selected trains give high minus low frequency changes of −6.6 points late, +7.2 at restart and −2.3 on followers. On all connected opportunities the attainable ranges are −35.5 to +34.5, −13.9 to +28.4 and −34.7 to +35.3 points respectively. All twelve pooled give −32.9 to +33.0. Even among the selected links, restoring missing trials makes the follower range −14.3 to +5.7 points. The all-link follower ranges span zero at both alternative thresholds. [Bounds](selection395.tsv) and [sampling sensitivity](resample395.tsv). Missingness ranges differ from sampling intervals. A multiple spike is a failure of the predefined single-spike code. These are electrical proxies, not observed inhibition of target firing.

**Choice.** Do not treat absence of an accepted current fit as failure of recruitment, refilling or KCC2. Preserve the [conditional metabolic comparisons](rate394.md) at the same positions. Before assigning an increment to a modulator on the recruitment side or a metabolic partner on the output side, establish the command denominator, the source spike and the absolute recipient effect. No new evidence of compound exposure.

**Replay.** Run selection395.py CACHE OUT with the same cache as 394. Source count and timing are observed separately from fitted postsynaptic amplitudes. Unknown responses contribute zero or one in the two bounds. Use the high frequency lower minus the low frequency upper for the lower bound on change, and conversely. No assumption of missing at random. Slice resampling is descriptive. No raw records redistributed.

## Next four

1. Are rejected but finite responses concentrated within particular connections or at short intervals within a connection?
2. Can accounting for quality selection alone change the apparent frequency dependence of late inhibition?
3. Which condition preserves usable coverage of both restart and followers across the same connections?
4. Which research decision can survive removing the high-frequency comparison altogether?
