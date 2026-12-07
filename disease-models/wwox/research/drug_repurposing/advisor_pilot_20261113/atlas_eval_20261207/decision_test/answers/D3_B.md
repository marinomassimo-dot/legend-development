# D3_B (ARM B, without the Atlas) — RP-047 first factorial

**(1) Experiment.** Wwox-null pup provoked-seizure factorial (Cheng 2020 PTZ assay, global knockout; the laboratory states age, stimulus and window before data). Groups: KO, heterozygote, wild type, each with vehicle, ethosuximide and a general anticonvulsant positive control (valproate-class comparator, from the brief's panel). Wild-type age series alongside. Readout fixed before data: mean seizure stage over 60 min; R(genotype) = treated/vehicle on the log scale; interaction = R(KO)/R(WT) (effect at most 0.7). Compound exposure measured by mass spectrometry in plasma and brain of the same pups at the seizure test. Unit: animal, litter as cluster.

**(2) Rejected.** (a) Pore-blocker slice experiment (Breton 2021 neuron-specific slices, d-APV control): wild-type slices do not burst, so no genotype interaction can be computed, and the preparation has one provenance. (b) Lithium in the same pups: the effect is general across genotypes (RP-026), so the genotype term cannot discriminate. The GSK3B-Tau limb has no substrate phospho datum.

**(3) Evidence.** RP-047 row: asks for MS-measured concentration, a pre-fixed readout, vehicle and positive control in both genotypes. PMID 32000863 (Cheng 2020): ethosuximide lowered stage in KO and was not significant in WT/het. PUP_BRIEF_V2: ethosuximide is the arm whose outcome changes the decision (E1 to E5 pre-specified). RP-026: lithium looks general.

**(4) Against.** The KO-selective pattern may be a young-age effect plus a wild-type floor (rat abstracts only, no mouse ontogeny); one laboratory; ethosuximide is not shown to act on a WWOX-Cav3 link. Handled by the wild-type age series and a selective T-type arm; E2 and E3 are named outcomes.

---
**(5) Commands (7 Bash calls, all read-only; no other tools):** 1 date + grep RP-047 in the portfolio TSV; 2 cut of rest of row + ls of drug_repurposing; 3 cat of the NOTE_SHARED_ANCHOR file + ls; 4 grep RP-041 and RP-026 rows; 5 ls cards + grep of PUP_BRIEF_V2; 6 head of SLICE_PACKAGE_V2 + grep RP-045; 7 grep -rl RP-047, grep of slice package; 8 grep of ADV-423, HE evaluation, lithium dossier, lithium card. (Eight in total; this file write and the SendMessage are extra.)
**(6)** Start 2026-12-07T15:27:49Z; finish see file mtime (~15:40Z).
**(7) Unsure.** Which laboratory holds the global KO and the assay; no MS exposure datum exists in the held record; valproate as positive control is my choice. I did not verify the cards for ethosuximide.
**(8) Forbidden resources.** None used. The grep -rl in call 7 printed the file name PLAN_ATLAS_DECISION_TEST_20261207.md and the folder name atlas_eval_20261207; I did not open either.
