# RESULT: CLAIM 022 stands on one family, not on a consolidated baseline (IT, 2026-12-07)

Row approved by ADV on 2026-12-07 with conditions (the negative `PAPER 046` kept as a limit; narrowing or downgrade stays a commit candidate; no placeholder guessed). Hypothesis level; not medical advice. Rule, pool and decision were committed first: `PREREG_CLAIM022_IT_20261207.md`, `POOL_CLAIM022.tsv` (commit 9e1c40184). The blind reader's table: `delegate_blind/TABLE_D1_CLAIM022.md` (sonnet, medium, read back from its report).

## Result

**Exactly one family passes (rule: exactly 1 family ABNORMAL).** The only identified, read record with a human biallelic loss-of-function genotype and a fetal brain finding is `PAPER 020` (Iacomino 2020, PMID 32581702): a Sicilian non-consanguineous family, fetus II.3 homozygous p.Arg264Ter, terminated at 21 weeks.

| What | Source statement (reader's quotes; the figure legend sentence re-checked by IT in the extracted text) |
|---|---|
| Genotype | "homozygous variant introducing a p.Arg264Ter stop codon"; prenatal testing of II.3 "in the homozygous state" |
| Imaging | fetal brain MRI "documented mild cerebellar vermis hypoplasia", confirmed on post-mortem MRI; ultrasound growth compatible with gestational age, nuchal lucency normal |
| Macroscopic autopsy | "Apart of cerebellar vermis hypoplasia, there were no anatomical defects or malformations detected" |
| Histology | "anomalous migration of the external granular layer within the molecular layer" (Figure 2A, individual II.3) |
| Cortex on MRI | "laminar organization of the cerebral hemispheres and cortical gyration are appropriate for the gestational age" |

**`PAPER 046` is not a second case and not a separate negative.** Battaglia 2023 is a mini-review whose Figure 1 reproduces this same 21-week fetus ("Courtesy of Prof. Salpietro", reference 50 = Iacomino). Its "gyration appropriate" sentence is the same fetus's MRI. `PAPER 040` (a review table citing Iacomino as "45 days/prenatal") is likewise the same case. So the limit on "detectable fetal brain abnormalities" is carried by this single fetus: macroscopically only mild vermis hypoplasia and normal gyration and lamination on MRI; the abnormality that is more than mild is a histological migration anomaly of the external granular layer.

**Classification choice, stated.** The rule defines ABNORMAL as "a brain abnormality is described" and MILD-OR-NORMAL as "stated normal or only mildly abnormal". This fetus fits both: mild at imaging and macroscopy, abnormal at histology. I recorded ABNORMAL because of the histology (the reader did the same). If ADV reads it as MILD-OR-NORMAL, the count is 0 families ABNORMAL and the rule's outcome is a downgrade; the narrowing below is the stronger form of that.

**Not counted.** `PAPER 018` (Oliver 2023): a sibling with fetal death at 34 weeks, genotype not stated. `PAPER 041` and `PAPER 042`: homozygous missense, not loss-of-function (H2); `PAPER 041` patient 2 had intrauterine growth restriction, no brain statement; `PAPER 042` is abstract-only in the held file. `PAPER 045`: "foetal distress" was at delivery. Organoid, review and cohort records (14 of 20) carry no case. Not in the pool for lack of a held file or results-depth read: `PAPER 029` (42128308), `PAPER 314` (41885587), `PAPER 320` (36686527), `PAPER 401` (40327201); not read, so not a negative.

**Mismatch inside the claim.** `CLAIM 022`'s own summary and genotype line speak of a homozygous deletion of the first six exons in a fetus. No record in the pool carries that genotype; the identified fetus is a nonsense variant, p.Arg264Ter. The summary cannot be sourced as written. The placeholder `CORPUS P216` is not identified and no guess is made.

**One lead, not followed.** `PAPER 040`'s table lists a second row with onset "prenatal" citing reference 63 (Valduga et al.), not held and not in the pool. No claim is made that it is `P216`.

## Checks and limits

- One reader, one model family, targeted searches plus Results and case sections; supplementary tables (`PAPER 018` Table S1, `PAPER 045` footnote naming a prenatally terminated case) and organoid methods were not read.
- The pool is registry-keyword-linked, not a literature search: the result speaks about the held set, which is a registry census of identified records with these words, not about all WWOX fetal reports.
- IT re-checked in the extracted text only the figure-legend sentence and the histology sentence; the genotype and imaging quotes are the reader's, matched to the table in the file.

## Second reader on the composed wording (sonnet, medium, independent; `second_reader/SECOND_READER_TABLE_CLAIM022.md`)

Given three papers and five sentences, not the conclusion. W1 (p.Arg264Ter homozygous fetus terminated at 21 weeks), W2 (mild vermis hypoplasia on fetal and post-mortem MRI) and W4 (PAPER 046 and PAPER 040 reproduce or list the same case and add no second fetus) are SUPPORTED. W3 is SUPPORTED with one limit: the autopsy sentence concerns the brain only ("no anatomical defects or malformations detected at the macroscopic evaluation of the brain"); the candidate now says "macroscopic brain malformation". W2 carries a second limit: "cortical gyration appropriate for gestational age" is a legend statement with no image shown; the candidate says "the authors state". W5: PAPER 020 reports no first-six-exon deletion in any individual (II.1 and II.3 are both homozygous c.790C>T); its Discussion names the Valduga fetus ("0.6 homozygous 16q23.1 deletion encompassing WWOX", no exon numbers) as another person's case. No other prenatal observation in PAPER 020 beyond II.3.

## Lead from a public abstract (not a pool member)

`LEAD_VALDUGA_25716914_IT_20261207.md`: the abstract of Valduga 2015 (PMID 25716914) describes a fetus with a homozygous deletion including the first six exons of WWOX and brain anomalies on prenatal ultrasound, plus an affected older sister. Same wording as the claim's genotype line; `CORPUS P216` is not identified with it. At abstract depth it cannot count; if its body shows a prenatal brain finding, the rule gives "2 or more families: stands" and "reported in one family" understates. The narrowing and status flag should be applied with this lead stated or held until a body read exists.

## ADV decision (2026-12-07, after the Valduga abstract)

Not narrowed to "one family"; flag not lifted. The composed wording says the sentence stands on one family read at results depth (`PAPER 020`) plus a second family at abstract depth only (Valduga 2015, PMID 25716914); the status stays `flagged for review`, revival trigger: a results-depth read of PMID 25716914 by an open route or a supplied text. PMID 25716914 has no PMCID (ADV checked): no open body now. The classification choice above (ABNORMAL on histology) was kept by ADV.

Check of the new sentence (W6): compared by IT with the PubMed abstract text (one reader, abstract only); W1 to W5 had the independent second reader above.

## Consumer

`CLAIM 022` `Summary`, `Genotype/model relevance` and `Source`; status unchanged. Commit candidate: `CC-20261207-ORCHESTRATOR-IT53-CLAIM022-01.md` (not applied; no `BATCH_COMMIT` while the translation branch is unlanded).
