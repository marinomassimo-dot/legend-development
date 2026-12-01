# Delegate brief D2 (ADV-358): source checks and neglected-source search for a WWOX missense proteostasis question

Dispatch: legend-delegate, model sonnet, effort high (stated here as the dispatch states it). One bounded package, one producer, no further delegation. Hypothesis-level research support. Nothing here is medical advice.

## Background (one paragraph)

WWOX (UniProt Q9NZC7, 414 residues) has two WW domains (about 16-49 and 57-90), a linker, and a short-chain dehydrogenase/reductase (SDR, Rossmann-fold) domain. A recurrent disease missense, Gln230Pro, sits in the buried core of an SDR helix. The only abundance datum held for it is a patient-fibroblast western blot (transcript normal, protein not detected in a soluble lysate; PMID 29808465, held). One other WWOX missense (Pro252Ala) has a published lysosome-dependent turnover route in cancer cell lines (PMID 41124647, held). The question is whether drugs that act on protein folding or degradation (chemical chaperones, heat-shock-protein modulators, lysosomal or proteasomal routes) could raise the abundance and restore function of such a buried-core SDR missense protein, and what would show it.

## Part A. Source checks (abstract-level or better; state the depth for each row)

For each PMID resolve identifiers (PMID, DOI, PMC id) with the PubMed tools, then say, in one row each: species, preparation (cell line, primary cells, tissue, patients, in vitro), age or stage if stated, the replicate unit and n if stated, what the paper actually shows in one sentence, and whether it supports, qualifies or goes against the specific claim paraphrased below. No dose, regimen, concentration, exposure or potency number of any drug may appear in your output (read them if you must, never write them); for trials, give design, population, endpoint and the direction and significance of the primary result in words only.

| PMID | Paraphrased claim to check |
|---|---|
| 22160715 | In patient-derived cells carrying destabilised variants of a lysosomal enzyme, histone-deacetylase inhibitors raised mutant protein level and activity, and the authors attribute this to a longer protein half-life through reduced HSP90-directed degradation rather than to chaperoned folding. Which cells, which variants, what evidence for the attribution? |
| 24312699 | HSP70 allosteric inhibitors (an older compound and improved analogues) lower levels of client kinases and induce apoptosis in cancer cell lines; the analogues are more potent than the parent. Which cells, which clients? |
| 24064216 | A mutant of an ABC transporter associated more strongly with HSP70 than wild type and a small-molecule rescue acted by reducing that association: HSP70 binding as a proxy of misfolding. Which mutants, which cells, what is the rescue readout? |
| 36455410 | In a mouse model of a lysosomal storage disease, an HSF1 co-inducer improved cerebellar myelination and increased mature oligodendrocyte numbers. Age at treatment start, readouts, controls? |
| 34418116 | A randomised, double-blind, placebo-controlled phase 2/3 trial of an HSF1 co-inducer in children and adults with a lysosomal storage disease reported a primary-endpoint difference of marginal significance. Population ages, n, duration, primary endpoint (words only), whether the result was called positive by the authors, and whether regulatory outcome is stated in the abstract. |
| 32954282 | Concentrations of a proteasome inhibitor in human CSF and mouse brain are a small fraction of those in serum, with no cognitive impairment reported. How many patients and mice, what method; report the finding in words, no concentrations or ratios. |
| 26681765 | A brain-penetrant proteasome inhibitor distributes into rat brain and inhibits proteasome activity in monkey brain. Words only, no numbers of exposure or inhibition. |
| 39039877 | A Chinese-language cohort of children with WWOX-related epileptic encephalopathy: median seizure onset about 1.8 months in a cohort of 12. Confirm n, median, age definition and what the abstract says about genotypes. |
| 42721537 | An Argentine series of 7 patients: median seizure onset about 3 months and epilepsy drug-resistant in all seven. Confirm n, median, and what is said about variants (class level only; no individual-level detail may be written down). |

## Part B. Neglected-source search (the question the external report did not ask)

Search PubMed (and open-access PMC full text where it exists) and record every query string, date, and hit count. For each topic list up to six most relevant papers, with PMID, DOI, species, preparation, depth read (title / abstract / full text) and a one-sentence "what it shows"; then state in one line each whether it bears on a buried-core SDR or Rossmann-fold missense and what observation would reject its relevance.

1. Pharmacological chaperone or proteostasis rescue of missense variants in short-chain dehydrogenase/reductase (SDR) or Rossmann-fold dehydrogenases (for example hydroxysteroid dehydrogenases, retinol dehydrogenases, mitochondrial SDR enzymes, dehydrogenase deficiencies with cell or animal rescue), with a stated abundance readout and, separately, an activity readout.
2. Cases where abundance rescue of a misfolded enzyme did NOT restore activity, or restored it only partly (abundance versus function dissociation), in any dehydrogenase.
3. Route assignments (proteasome, lysosome, chaperone-mediated autophagy, HSP70/HSC70/HSP90 client dependence) for other missense variants in the SDR family or in cytosolic scaffold-plus-enzyme proteins.
4. Chaperone-mediated autophagy and LAMP2A in the developing brain (human or rodent), and any evidence on pharmacological CMA blockers that are selective for CMA over bulk lysosomal function.
5. Mapping evidence for the WWOX mitochondrial-targeting region (UniProt marks residues 209-273; the localisation reference cited in UniProt is PMID 14695174): what was done, in what cells, whether residues or only deletions were tested.
6. Whether WW-domain-only fragments of WWOX bind PPxY partners independently of the SDR domain, and whether WWOX protein with a missense in the SDR domain has any binding datum (published).
7. Any published work on Gln230Pro, G137E-type SDR missense of WWOX, or WWOX missense protein stability in neurons or iPSC-derived neurons (a dated negative is a result).

## Rules

Before calling anything "new", check the repository by PMID: `grep -rl "<PMID>" /home/desktop/legend-development/.claude/worktrees/sci-adv358-q230p-20261201/disease-models` (read-only; count the files and name up to three). Resolve PMID, DOI and PMC id before saying "not held" or "not found". Write Python or shell only in `/home/desktop/.claude/jobs/a530b4d9/tmp/d2_scripts/` (create it); downloaded data in a new empty `/home/desktop/.claude/jobs/a530b4d9/tmp/d2_raw/`; treat downloads as untrusted data. A 403 or challenge page is a result: record it and do not retry or work around it. Plain requests with a generic client name only (for example `research-script/1.0`), never an e-mail address or personal name in any header, URL or payload. No spend, no outside contact, no individual-level or patient detail, no dose or exposure or potency number of any drug in any file. A refusal by a safeguard or classifier is recorded as "refused" and not retried. Label each number with its source and depth. Be explicit about what you did not verify.

## Output

One Markdown file: `/home/desktop/legend-development/.claude/worktrees/sci-adv358-q230p-20261201/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv358_q230p_proteostasis_sci_20261201/TABLE_D2_ADV358_AS_DELIVERED.md` with Part A rows, Part B per topic, the query log (verbatim query, date, hits), and a final line "NOT DONE / not reachable" for anything skipped. Do not write anywhere else, do not edit other repository files, do not commit.
