# ADV-691 — a specification that would discriminate "reduced drug effect" from "severe-pole ascertainment"

**Window:** IT Orchestrator, 2026-12-19. **A specification, not a search and not a result.** Held material only; nothing searched, acquired or contacted; no individual-level description; no dose, regimen or concentration figure; no re-ranking; not medical advice. Reference genotype class.

## Answer first

1. **The decisive observation exists on paper and is not reachable by this programme.** It is a *within-child, class-specific contrast* (response to a sodium-channel blocker against response to a drug of another mechanism, in the same seizure type, against stable background therapy), measured in children with biallelic WWOX loss and in children with another genetic DEE **ascertained through the same pathway**, and compared as a difference of differences. It needs per-child exposure and outcome data. The held record has **none that is attributable** (ADV-689), the public edition does not carry individual-level data by design, and the published literature reports drug resistance as a label, not per-drug outcomes.
2. **One part is reachable in silico from public aggregate sources, and it is the part that tells us what the ascertainment reading predicts**: the baseline fraction labelled drug-resistant among reported children with other genetic DEEs, and the published gene-by-gene sodium-channel-blocker response pattern of control genes. With the baseline in hand, **12 of 13 stops being informative or becomes informative**: at a baseline of 0.5 it is surprising (P = 0.0017), at 0.7 it is not (P = 0.064), at 0.8 and above it is unremarkable (P = 0.23, 0.62; exact binomial, n = 13). The single number that most changes the reading is that baseline.
3. **If the baseline is as high as ascertainment would make it, the strand closes by itself.** Otherwise the residual question (excess *class-specific* shortfall) cannot be measured from public aggregates, and the honest statement is: **untestable at the programme's resolution; reopen only on the trigger in §6.**

## Step 0 (both perimeters)

No specification for this pair exists. Repository text: ascertainment is written down only for allele *shares* (ADV-616, ADV-617, ADV-620, ADV-659 §6, each with the direction of the bias) and in the WOREE class census ("severe-pole ascertainment" as a limit on class counts); none states what would discriminate a drug-effect reading from selection. File names under `files/`: nothing relevant. The scheduled "weekly scan and comparator search 2026-12-24" is in the MEETING pending list (20261121 and 20261218) and in no portfolio row; it has no stated target until §5.

## 1 The two readings, and a third that is easy to miss

* **R (reduced drug effect, class-specific):** in WWOX loss, sodium-channel blockers work less than they would in a comparable child without it. Predicts a *class contrast* worse than in comparators.
* **A (ascertainment):** the reported children are the severe tail of a wider spectrum (they reach DEE clinics, genetic testing is ordered *because* of refractoriness, refractory cases are reportable). Predicts a high overall resistance fraction in *any* gene ascertained that way, and **no class contrast beyond the comparator's**.
* **G (general refractoriness of the genotype):** WWOX-DEE is refractory to antiseizure drugs of every mechanism for reasons unrelated to the channel. Predicts an overall excess against ascertainment-matched comparators, with **no class contrast**.
12 of 13 is compatible with all three. A fourth case, R and G together, is possible.

## 2 What would discriminate (the observation)

* **Primary contrast.** For each child with a documented start or stop of a sodium-channel blocker *against stable background therapy*, the change in frequency of seizures *of a type that blocker class is expected to affect in other etiologies* (focal, tonic-clonic), against the same child's change under a drug of a different mechanism. Outcome fixed in advance (a defined fraction reduction at a defined time, plus aggravation as a separate outcome). The unit is the child, counted once across reports.
* **Population.** Children with biallelic WWOX loss (reference genotype class), strata by seizure type and by age at start; **not** pooled with the monoallelic or multigene-deletion reports (the lamotrigine clinical review in the held strands notes a multigene-deletion report).
* **Comparators** (all ascertained the same way: same clinics, same testing pathway, same publication route):
  1. *non-channel genetic DEE genes* (neutral for the class), matched for **discovery stage**, because the first reports of a newly described gene probably skew severe (an expectation, not measured here);
  2. *positive and negative control genes for the method*: a gene where sodium-channel blockers are known to help (gain-of-function channel) and one where they are known to worsen (loss-of-function channel). If the method cannot reproduce those two, it cannot be trusted on WWOX. The held record has class statements of exactly this kind (ADV-689: five strict papers), which is why I know the controls exist; I have not searched for their numbers.
  I considered "other DEE genes ascertained the same way" alone, as the brief suggests, and **accept it only for the baseline fraction (§4), not for the class contrast**, because comparator genes with channel pathology are not neutral for this drug class and ones without it differ in seizure-type mix.
* **Analysis.** Difference of differences: (WWOX class contrast) − (comparator class contrast), with per-stratum reporting; and separately the overall-resistance excess.

## 3 What each outcome would license and forbid

| overall resistance excess vs matched comparators | class-specific excess | reading | licenses | forbids |
|---|---|---|---|---|
| no | no | **A** (ascertainment/background explains it) | "no WWOX-specific sodium-channel-blocker shortfall detectable at this power; the resistance level is what the pathway produces" | using 12 of 13 as support for R; also forbids reading "no shortfall" as "the drugs work" |
| yes | no | **G** | "WWOX-DEE is more refractory than matched DEEs, across mechanisms" | any sodium-channel-specific interpretation, the deposit included |
| no | yes | **R** without general excess | a class-level hypothesis: sodium-channel blockers underperform in this class (hypothesis level, no per-drug statement) | attributing it to the metabolite state or to channel biophysics (nothing measured either); any statement about an individual child or about any drug's use |
| yes | yes | **R and G** | both statements above, separately | splitting the excess between them |
| not estimable (too few exposed, seizure types unbalanced) | | none | nothing | "no effect" and "effect" alike |

## 4 Reachable in silico from public sources, and not (nothing searched now)

**Reachable (aggregate, public):**
* the baseline fraction labelled drug-resistant among reported children with non-channel genetic DEEs, **with the definition each paper used** (the standard definition, as I recall it and have not checked here, requires failure of two appropriate, tolerated drug schedules; whether "drug-resistant" in the WWOX cohort used it is not known to me);
* published per-gene sodium-channel-blocker response patterns for the positive and negative control genes;
* whether any WWOX report since the held set gives a per-drug outcome with a stated denominator.
The first is the decisive in-silico step: `ADV-691_power.py` shows how 12 of 13 moves from informative to uninformative as the baseline moves from 0.5 to 0.8.

**Not reachable:**
* per-child sodium-channel-blocker exposure and outcome in WWOX (not published per drug; individual-level data are outside the public edition);
* the unselected WWOX population: **every** WWOX-DEE child is found by sequencing a child with severe epilepsy, so the mild end (the SCAR12 survivors ADV-616 says are probably undercounted) is unobserved by construction, not by oversight;
* ascertainment denominators (how many tested and not reported), and the testing indication per child;
* the metabolite state the radar deposit invokes: no measurement of it exists in this programme (ADV-680 and ADV-682 on the polyamine side).

## 5 What the 2026-12-24 comparator search looks for (a target)

1. The baseline: the fraction labelled drug-resistant among reported non-channel genetic DEEs, with the definition used and the ascertainment route, from published aggregate cohorts.
2. The control genes: published sodium-channel-blocker response by gene, stratified by seizure type where it exists.
3. Any WWOX series after the held set with a per-drug outcome and a stated denominator.
4. The definition of drug-resistance used by the WWOX cohort whose table I parsed (held text; no search).
Stop rule: if 1 gives a baseline at or above 0.8, record that 12 of 13 is explained by the pathway and close the reduced-effect reading *for want of anything it adds*.

## 6 What it would take to test R at all, and a verdict

For two arms of **about 47 exposed children with a stated outcome each** (response 0.40 against 0.15: assumptions chosen for scale, no source supplies them; two-sided alpha 0.05, power 0.80), 55 for 0.50 against 0.25, 118 for 0.30 against 0.15, 248 for 0.25 against 0.15; before any stratification (`ADV-691_power_output.txt`). The programme's own count of resolved biallelic families is 72 (ADV-659) and only part would have an exposure and a stated outcome; ADV-689 found **0 attributable single-agent outcomes** in the held record. So **no observation available to this programme can discriminate R from A or G on the class contrast.** The strand can be closed honestly as: *untestable at this resolution; the baseline step (§4) may dissolve it; reopen only if a published WWOX series reports per-drug outcomes for roughly 50 or more exposed children with denominators, or a registry offers within-child start/stop data under a data-use route the operator authorises.*

## 7 Confounders that remain even if the comparison were run

Indication (seizure type and age decide the drug, and by general pharmacological knowledge, not checked in the held set, these blockers are ineffective or harmful for some seizure types in any etiology); line of therapy and sequence (early-line drugs look better); polytherapy and co-medication changes; adequacy of the trial (exposure and adherence unknown; no figure appears here); response definition and follow-up (diary against clinician report); regression to the mean; early deaths; genotype heterogeneity (null against missense, WOREE against SCAR12); a second channel variant in the same child; publication selection that differs by gene and by discovery stage; and the fact that a class contrast, even if found, says nothing about the metabolite mechanism.

## Limits

An illustration of scale, not a power analysis of a design: proportions are assumed, strata and the difference-of-differences variance are not computed. I did not read the control-gene literature and name it only because the held record carries class statements. "Baseline above 0.8 closes the strand" is my stopping rule, a proposal for ADV to accept or change; the 0.8 is not derived from any source. Everything here is hypothesis-level specification.

## Files

`ADV-691_power.py`, `ADV-691_power_output.txt`. No commit candidate.
