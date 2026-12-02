# Delegate brief D1 (ADV-363): primary-source check of 14 PubMed records and 7 PAH variant classes

Dispatch: legend-delegate, model sonnet, effort medium. Blind producer: you have not seen, and will not be told, any report or conclusion. Work only from PubMed and open-access full text through the tools you have (PubMed search/metadata/full text, plain web requests). No spend, no outside contact beyond plain public requests with a generic client name. If any page returns a 403 or a challenge page, record it as a result and do not work around it.

Hard limits: write NO dose, regimen, concentration, exposure, CSF or plasma figure of any drug anywhere in your output (if a paper gives one, write "an exposure figure is given" and nothing else). No medical advice. Nothing about any individual patient.

Output: ONE markdown file, `TABLE_D1_ADV363_AS_DELIVERED.md`, in `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv363_q230p_chaperones_sci_20261202/`. Do not edit any other file.

## Part A. For each PMID below, one row

Columns: PMID | DOI | PMC id (or "none") | first author, year, journal | species and preparation (e.g. human fibroblasts, mouse, cell-free) | design and replicate unit as printed (n of what) | depth you actually read (abstract only / full text, which sections) | the phrase check (below) | what the paper establishes in one sentence of your own | anything in the paper that limits transfer to another protein.

PMIDs and the phrase to look for (check whether it appears, in the abstract or text, verbatim or near-verbatim; write FOUND-VERBATIM, FOUND-PARAPHRASE, or NOT-FOUND and give the nearest sentence you found):

1. 29808465: "normal levels of WWOX transcripts but absence of WWOX protein"; also whether the Gln230 patients were homozygous or compound heterozygous, and which cell type was tested.
2. 41124647: "accelerated degradation via HSC70 chaperone-mediated autophagy in the lysosome" for p.P252A; does the paper test p.P282A the same way; which inhibitors were used and in which cell line.
3. 11058590: "mainly located in the mitochondria" and a mitochondrial targeting sequence "mapped within the ADH domain"; which residues, which method.
4. 14695174: "Accumulation of truncated proteins was observed by inhibiting proteasomal degradation with MG-132"; which cells, which truncated forms.
5. 34747138: neonatal intracerebroventricular AAV9 delivery of WWOX under a neuronal promoter in Wwox-null mice; which outcomes were rescued (seizures, hyperexcitability, myelination, survival); n per group.
6. 30232818: "ETF:QO protein increased in proportion to elevated FAD concentrations, but not related to mRNA levels".
7. 22013910: ETFDH variants A84T and F128S "located within the flavin adenine dinucleotide (FAD) binding domain; however, the two residues do not have direct interactions with the FAD ligand".
8. 22611163: "Decreased thermal stability of the variants showed that FAD does not completely correct the structural defects".
9. 16504182: "increased BH4 levels result in an enhancement of PAH activity and PAH protein, due to longer turnover rates, while PAH mRNA levels remain unchanged".
10. 15459954: "BH4 prevents the degradation of the proteins of folding variants p.A309V, p.V388M, and p.Y414C, acting as a chemical chaperone".
11. 22246293: "benzylhydantoin was twice as effective as tetrahydrobiopterin"; in what system (cells, mouse, purified enzyme), what readout.
12. 42250073: sepiapterin "acts as an independent chaperone for PAH, stabilizing misfolded enzyme variants" and an approval statement; what type of article it is (research, review, drug profile), and whether the record exists as cited.
13. 31036492: migalastat amenability, "approximately one-third of GLA variants"; the amenability rule (absolute increase and relative fold) and the assay (cell line, enzyme activity); is the rule printed as in the quoted words.
14. 28012176: a brain-penetrant 11beta-HSD1 inhibitor in human subjects; study design (healthy volunteers, phase, n), whether a CSF measurement was made, and the safety statement. Do NOT copy any CSF, plasma or exposure number.

If a PMID does not resolve to the described subject at all, say so first and say what it does resolve to.

## Part B. PAH variant response classes

For each of p.R158Q, p.R252W, p.P281L, p.A300S, p.V388M, p.Y414C and p.A309V of phenylalanine hydroxylase: from published cohort or database papers (PubMed), state whether BH4 responsiveness is reported (responsive, not responsive, mixed or disputed), the metabolic phenotype class commonly assigned (classical PKU, mild PKU, mild hyperphenylalaninaemia), and give 1 to 2 PMIDs per variant with the sentence you rely on. Mark "disputed" if sources disagree. Do not give any dosing.

## Part C. Two short checks

1. Search PubMed for human or mouse studies of purine-like or adenosine-receptor-active compounds (caffeine, adenine analogues, xanthines) and seizure threshold in the developing brain; list up to 5 PMIDs with the species and one sentence each. No exposure numbers.
2. Search PubMed and the public RCSB PDB text search (plain requests) for any experimental structure or cofactor-binding measurement of the WWOX SDR domain (UniProt Q9NZC7, residues 120-414). Report the queries, dates and counts, even when the answer is zero.

Report the exact queries and counts of every search in a final section "Queries".
