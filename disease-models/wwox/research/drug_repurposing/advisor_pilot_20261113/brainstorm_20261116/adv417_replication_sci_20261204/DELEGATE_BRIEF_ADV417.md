# Blind recount brief, ADV-417 (hypothesis level, not medical advice; aggregate counts only)

You recount, from the source texts only, how many patients of two genotype classes show nine outcomes, in a fixed list of papers. You are not given any count. Do not search other papers. Do not use PubMed. Read the files named below (text conversions in `/home/desktop/.claude/jobs/6143ead0/tmp/txt/`; the Weisz-Hubshman file is a PDF text conversion with a table of columns, read it carefully; PDF layout can scramble rows).

## What you write
One file: `/home/desktop/.claude/jobs/6143ead0/tmp/delegate_out_adv417.md`. It must contain ONLY counts and doubts. **No per-patient row, no age, no sex, no family or origin detail, no identifier, no variant name, no dose or treatment.** For single-patient papers do not write one line per paper with outcomes; give pooled totals over all listed papers by class. Where you list a doubt, describe the rule question, not the person.

## Class rule (per patient, by the two alleles as the authors code them)
M = both alleles missense. N = both alleles null (nonsense, frameshift, canonical splice site at +/-1 or 2, start loss, out-of-frame or multi-exon or whole-gene deletion). X = one missense and one null. I = at least one in-frame deletion or duplication. None = genotype not printed, or a class not decidable. Count only the paper's own patients (not patients the paper cites from literature, not the tables of literature cases). Siblings are separate patients (give the number of sibling or cousin units separately).

## Outcome rules (a finding counts only if the paper's text or table NAMES it; "not named" is not "absent" and not "normal": it is `nr`, not reported, and leaves the denominator. An explicit negative ("MRI normal", "walks", "10 words", "good eye contact") counts as assessed, absent.)
C1 corpus callosum thin, hypoplastic, atrophic, dysgenetic or absent, named in the imaging text or figure legend of the patient.
C2 drug-resistant epilepsy (refractory, intractable, pharmacoresistant, resistant to antiseizure drugs; stated for the patient).
C3 profound developmental delay (the word "profound" for the patient's delay or intellectual disability).
C4 not ambulant at the last examination reported (never walked unassisted, or unable to walk).
C5 hypotonia (axial or generalised) named.
C6 no speech (nonverbal, no words, lost speech).
C7 absent or poor eye contact (the phrase eye contact or visual contact; "no visual fixation" alone does not count).
C8 feeding tube (nasogastric tube or gastrostomy named).
C9 atrophy (cerebral or cerebellar atrophy or volume loss named in imaging text of the patient).

## Papers (own patients only)
Expected to carry class M: Johannsen2018 (`PMID29808465_Johannsen2018.txt`), Sunnetci-Akkoyunlu 2025 (`PMID41153369_SunnetciAkkoyunlu2025_PMC.txt`, the WWOX row of its Table 1), Feng2024 (`PMID39416860_Feng2024_PMC_r2.txt`), Sukkar2022 (`PMID35712340_Sukkar2022_PMC.txt`), Teplyshova2024 (`PMID39507621_Teplyshova2024_PMC_r2.txt`).
Expected to carry class N: AbdelSalam2014 (`PMID24456803_AbdelSalam2014_PMC.txt`), Shaukat2018 (`PMID30361190_Shaukat2018_JLE.txt`), TartaArsene2017 (`PMID28721938_TartaArsene2017_JLE.txt`), WeiszHubshman2019 (`PMID30853297_WeiszHubshman2019_fitz.txt`), Elsaadany2016 (`PMID27495153_Elsaadany2016_PMC.txt`), Ehaideb2018 (`PMID30746283_Ehaideb2018_PMC.txt`: its own three patients, not its literature table), Davids2019 (`PMID30362252_Davids2019_PMC_r2.txt`), You2024 (`PMID39101447_You2024_PMC.txt`), Dong2023 (`PMID37974179_Dong2023_PMC.txt`), Riva2022 (`PMID35573960_Riva2022_PMC.txt`), Sapuppo2026 (`PMID42193054_Sapuppo2026_PMC.txt`), Nagarajan2023 (`PMID37583270_Nagarajan2023_PMC.txt`: only the WWOX rows of its variant table), Mori2019 (`PMID31353122_Mori2019_IR.txt`: tell me whether it is biallelic at all).
Expected X or other (classify, do not count outcomes): Bayanova2023 (`PMID37095367_Bayanova2023_PMC.txt`), Burgess2019 (`PMID31618474_Burgess2019_PMC_efetch.txt`), Yang2022 (`PMID35715422_Yang2022_PMC.txt`).
Do NOT use: Mallaret2014 and Hengel2020 (ataxia-phenotype families, excluded by eligibility), Elsaadany's and Ehaideb's literature tables.
If a file does not hold what is expected, say so and stop for that file.

## Report (in your file)
1. Class sizes per paper as counts only (e.g. "paper X: M 0, N 2, X 0, I 0, None 0").
2. Pooled over the listed papers, for each of C1 to C9 and for class M and class N: numerator / assessed / nr. Also the same restricted to the papers with at least 3 own patients that carry a class (list which).
3. Any patient you could not class, any outcome you decided by judgement (name the rule question and the paper's PMID, not the patient), and anything you think I mis-specified.
Do not edit any other file. Keep the report under 120 lines.
