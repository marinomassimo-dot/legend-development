# Brief: independent coder of 28 papers (ADV-410 second coding)

Hypothesis-level literature coding of rodent brain-slice pharmacology. Not medical advice. You are an independent coder. Read the rule below, then code each listed paper yourself from its own text. You are told nothing about how anyone else coded these papers, and you must not look for it: do not open any file of the repository other than this brief, and do not search the repository.

## Hard limits
- Do not start agents, scripts in the background, tests, gates or LINT. Do not write anywhere except the one output file named at the end.
- **Write no dose, concentration, regimen, mg/kg or exposure figure of any compound anywhere in your output.** If a deciding sentence contains one, replace it with "[...]".
- No individual-level detail is involved (animal slices only).
- If a route (fetch, connector) is refused or shows a challenge page, record it in your output and stop that route; do not retry or work around it.
- Reproduce no abstract: in `fragment` give at most 25 consecutive words from the deciding sentence, quoted, with no compound figure.

## Task
For each PMID in the list below, read the abstract (PubMed connector `get_article_metadata`, then `convert_article_ids` only if you need a PMC id). Read the open full text (PMC) **only where the abstract does not state the outcome of that receptor block**, and then read to the Results sentences of that experiment; record `depth` accordingly. Decide whether the paper holds one or more *study cells* under the rule, and code each cell.

## The rule (the coding rule you apply)

A cell enters if **all** of I1 to I5 hold:

- **I1 Preparation.** Acute slice or organotypic slice culture of mouse or rat neocortex (incl. cingulate, barrel, entorhinal and other cortex, flagged by region) or hippocampus. Thalamus-only, brainstem, spinal cord, retina, dissociated culture and in-vivo recordings are out.
- **I2 Age.** Tier T1: stated age wholly within P7 to P21. Tier T2: range partly overlapping that window, or only "immature", "juvenile", "developing" with no number. Outside the window (adult, or only P0 to P6) = not counted.
- **I3 Activity.** Epileptiform or network bursting in the slice: interictal-like, ictal-like (seizure-like events) or recurrent network bursts (spontaneous, or evoked and recurrent), incl. giant depolarising potentials when the paper treats them as network bursts. A single synaptic response, an Up state not described as epileptiform or as a burst, and non-synaptic bursting (zero-calcium or equivalent) are out.
- **I4 Block.** A block of AMPA/kainate receptors (class label **AMPAR**; a kainate-only selective agent is out), of NMDA receptors (**NMDAR**; competitive, channel, glycine-site; a GluN2B-selective agent alone is subtype-selective and is coded with `subtype_only` in `note`) or of both together (**BOTH**), applied to slices that were already bursting (timing **E**, established). A design in which the block was present before induction (timing **P**, prevention) is coded with timing P.
- **I5 Outcome stated** for that block, in the paper's own words or data. If the abstract does not state the outcome of that block, the cell is "not codable at abstract"; it is coded only if you then read the open full text to the Results sentences for that experiment (depth `body`); otherwise list it with `outcome` = `not_codable` and the reason.

**Counting unit.** One cell per (paper, stratum, block class). Several regions, ages or sub-experiments of one paper under the same stratum and block class are merged by the modal outcome; a tie is coded `reduced`. Keep finer rows only when they differ in stratum or block class. An agent sentence that pools several blocks without separating them gives one row per block class carrying the pooled outcome; say so in `note`.

**Strata.**
- **G** genetic model (knockout, knock-in, transgenic, mutant; spontaneous bursting in the slice).
- **A** acute pharmacological or ionic model (low or zero magnesium, 4-aminopyridine, raised potassium, GABA-A blocker, kainate or other bath convulsant, high-frequency evoked) in a wild-type or naive slice. Sub-label: **A-LowMg** (low or zero magnesium) or **A-other** (the rest).
- **O** other (slices from animals made epileptic or injured in vivo, developmental physiological bursting, spontaneous activity of cultures).

**Outcome categories (per receptor-block class).** `abolished` (authors state bursts eliminated or fully suppressed in the preparation or in all or nearly all slices); `reduced` (a stated decrease in incidence, frequency, amplitude or duration with bursts persisting; a block that abolishes one component, e.g. the ictal-like phase, and spares another is `reduced`, with `component` in note); `unchanged` (no effect, resistant, persisted without stated change); `increased` (a stated rise in burst frequency, duration or incidence, or a new burst form emerging). Depth is `body`, `abstract` or `citation`. Block-verification flag: `V` the paper measured the residual receptor response; `U` unmeasured, class-standard use only.

If a paper, on your reading, yields no eligible cell at all, give one row with `outcome` = `not_eligible` and the rule clause (I1 to I5) that fails, and the deciding fragment.

## The 28 PMIDs (ascending)
1347414, 1687473, 1963215, 2539997, 2575165, 2877418, 2904365, 7901344, 7901349, 7909934, 8064347, 8583396, 8799893, 8964271, 9466430, 9535964, 9658031, 10444662, 10536239, 12020871, 14706872, 16029200, 16490284, 18185849, 19884320, 26763603, 28473802, 36382903

## Output
Write one TSV file (tab-separated, header row) to the path the dispatch names, with columns:
`pmid, species, age_label, tier, region, stratum, stratum_sub, model_label, block, timing, outcome, depth, verified, fragment, note`
(stratum is G, A or O; stratum_sub is A-LowMg, A-other or `-`; `model_label` is a short description of the bursting model in your words, no compound figure). After the table, in the same file below a line `## Route log`, list in at most 10 lines which routes you used, any refusal or non-200 answer, and which PMIDs you read beyond the abstract (with PMC id). Then end with your final message: the file path, the number of rows, and nothing else.
