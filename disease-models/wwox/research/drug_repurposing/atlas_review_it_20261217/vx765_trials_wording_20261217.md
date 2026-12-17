# VX-765 (belnacasan) epilepsy trials: wording correction, 2026-12-17

Order: ADV, after Strategy's check of the two adult trials (STRATEGY-67-20261217). Public sources only. No dose, regimen or exposure figure appears here or in the changed text.

## What was checked against the primary pages (IT, 2026-12-17)

| Item | Source read | Result |
|---|---|---|
| NCT01048255: 60 enrolled, completed, primary = safety and tolerability, efficacy secondary, no results posted | ClinicalTrials.gov API v2 record | reproduced |
| NCT01501383: 55 enrolled, terminated, "Terminated by Sponsor", efficacy and safety primaries, no results posted | ClinicalTrials.gov API v2 record | reproduced |
| 401: 48 drug and 12 placebo; efficacy differences not significant; seizure-free in the last two treatment weeks 12.5% vs 0% (p 0.333); post hoc window of the final two treatment weeks plus two post-treatment weeks, responders 31.3% vs 8.3% (p 0.153); authors say a possible effect "may occur after 4 weeks" | AES 2011 abstract 3.187 (J. French and colleagues, Vertex-sponsored), full abstract page | reproduced; 15/48 vs 1/12 recomputed, Fisher p 0.153 |
| 402: late-period Jonckheere-Terpstra p 0.5223 and Cochran-Armitage p 0.8147, 51 analysed, both labelled "Post-hoc"; late responders 2/10 (placebo), 2/9, 3/11, 0/10, 4/11 over the four ascending drug arms; "administrative decision" by the sponsor to stop enrolment and postpone development for epilepsy; ended prematurely: yes; several analyses "not performed due to early study termination" | EU Clinical Trials Register results page of 2011-004156-19 | reproduced |
| Pooled drug arms 9/41 vs placebo 2/10, p 1.0; 0/10 vs 2/10, p 0.47 | recomputed (Fisher) | reproduced |

## Not reproduced, so not written into any file

* "The arm nominally matching trial 401's regimen is the 0/10 arm": left out of the card text because the figure rule forbids stating the amounts, not because it is unsupported. Correction (2026-12-17, after ADV's re-read): the EU results page does state the schedule for every Part A arm (tablet three times daily up to Week 13) and the AES 3.187 abstract gives the 401 regimen as three times daily, so a nominal amount-and-frequency match with the 0/10 late-responder arm is supportable from EU plus AES. My first statement here, that the pages give no dosing frequency, was wrong.
* Six-week responder 9/48 vs 1/12 and the Vertex press release: not opened (HTTP 403 in ADV's check; not retried here).
* Seizure freedom 1/9 in the lowest arm (Kepler): not re-extracted.

## Changed wording (live consumers)

* `cards/J01_glial_reactivity_modulation.{card,packet}.json`: the evidence item that read "VX-765 phase II did not meet its primary efficacy endpoint" now states the two trials at registry/EU-register/sponsor-abstract level (588 characters); the two limit texts and the adjacent-context line no longer say "unverifiable at trial level"; a dated update sentence is appended to the 2026-10-29 `search_record` (the original sentence stays). Card input hash recomputed.
* `needs/needs.json` and `pharmacological_comparison_it7_p5_20261029/comparison.tsv` (CMP-09): same replacement of "unverifiable at trial level".
* `qualification_it9_p4b_b_20261030/qualification_b.tsv` (P3-08 `unverified`), hence the ranking limit text: "reason for termination of NCT01501383" now carries "administrative sponsor decision, no clinical reason stated".
* Frozen: `partial_benefit_it6_p10_20261029/*` (card, packet, needs patch, README body), `evaluation_it17_p3_20261101/freeze_20261101/*`, the P3-08 record body and locator audits are not rewritten; each gets or has a dated pointer.

## Reading

Neither trial establishes efficacy, a delayed or persistent effect, or futility (small arms, early stop, post hoc labelled tests, no maintenance design). No ranking, tier or role changes; only the wording of an open item narrows.
