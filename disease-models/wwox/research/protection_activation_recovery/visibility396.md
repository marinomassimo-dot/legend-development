# Cycle 396 · When an assay loses visibility

**Decision.** Keep the distinction between the first return and sustained useful inhibition. Prefer a moderate-frequency comparison for the next analysis because more of the relevant output remains observable. Retain the high-frequency result as a sensitivity check only. No optimal physiological frequency or treatment response follows.

[First view and alternative](design396.md). These are additional checks of the same Allen r2.1 healthy mouse data as 395. Eligibility here requires one recorded timed spike per stimulus on all four final commands. The first eight need not all pass. Per connection, average within each rate then give equal weight to connections within driver, drivers within slice and slices.

**Position.** [Common support](visibility396.tsv) for 20 versus 100 Hz includes 61 links in 45 slices. At 100 Hz, 82.24% of restart and 50.76% of follower estimates pass. The 31.48 point difference remains between 29.92 and 32.34 after dropping any one slice. Twenty-eight links have no accepted follower and 26 have all followers accepted. At 20 Hz only four links lack an accepted follower. A count of all missing responses as synaptic failure would therefore create an apparent frequency effect.

**Intervals.** [Within-link comparison](timing396.tsv). At 100 Hz, 60 links give observations on either side of 10 ms. Mean acceptance below and at or above the nominal spacing is 50.64% and 49.89%, respectively. With a 0.1 ms margin only six links remain, with zero accepted on either side. Similarity inside this narrow band cannot account for selection between protocols.

**Rejected fits.** [All opportunities from 395](split396.tsv). At 100 Hz, 54 of 585 rejected follower estimates pass the other sign's quality flag, versus 163 of 297 at 20 Hz. Do not substitute that flag. Of 567 rejected follower events at 100 Hz with finite preceding spike interval, none was below 8 ms. Recording-level voltage was outside −60 to −50 mV in 199 of 585. This baseline does not capture local voltage around every pulse. In the subset with four timed arrivals, the pooled median fitted voltage is 0.127 mV rejected versus 0.128 accepted, an illustration of why rejection and absence differ. [Diagnostic summary](flags396.tsv). The [public quality code](https://github.com/AllenInstitute/aisynphys/blob/master/aisynphys/qc.py#L112-L151) also considers adjacent pulses, noise and voltage. Reference code SHA256 27cdf2753740d860ccd5e94b0f8745b7bce7288a914c0be43575280c14da887a. The exact processing revision and rejection reason for each database row were not verified. The local medium database was unavailable for a fresh metadata audit. Derived events and the small database suffice for the flag comparison.

**Comparator.** On the separate 20 versus 50 Hz common support (65 links in 47 slices), acceptance at 50 Hz is 86.80% on restart and 86.82% on followers. On [all commands](moderate_selection396.tsv) with the broader cycle 395 inclusion rule (54 slices), the 0.25 mV follower difference spans −19.2 to +18.8 points. Complete trains (45 slices) give +3.47 points at restart, −1.71 on followers. Coverage improves but the direction remains unresolved.

**Priorities.** Removing 100 Hz entirely preserves the [50 Hz checks](return387.md), the [RNA-independent substrate comparison](rate394.md) and the [disagreement between removal and release](uptake392.md). Glutamine plus pyruvate remains a research comparison for late output when arrivals persist. Separate energy buffering from redox rescue. Do not advance AUT00206 plus OV350 without two localized deficits and net benefit beyond each agent. These are selection principles, not evidence for administration. No new support for joint CNS exposure, safety or clinical benefit in WOREE.

**Replay.** Run visibility396.py, split396.py and moderate396.py with CACHE OUT as in 395. The latter reuses selection395 scoring with a different high rate. The diagnostic flags use the original single-arrival denominator, not only complete final bursts. All comparisons are exploratory. Some targets share the same source, and none measures target spike suppression under a joint intervention.

## Next four

1. Can raw event quality and local voltage be recovered for the same links to explain rejection without imputing a biological failure?
2. At 20 and 50 Hz, can a fixed early electrical workload and an independent output window identify preservation of late inhibitory action?
3. What evidence in Wwox connects presynaptic Kv2 organization to mobilization and GABA uptake in the same terminal rather than in mixed tissue?
4. Which functional data could distinguish glutamine plus pyruvate from creatine plus pyruvate while preserving weak recruitment, timing and network stability?
