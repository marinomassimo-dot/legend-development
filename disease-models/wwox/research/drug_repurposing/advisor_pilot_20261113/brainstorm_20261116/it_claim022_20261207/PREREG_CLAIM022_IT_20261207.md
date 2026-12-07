# Pre-registration: does CLAIM 022 have identified support? (IT, 2026-12-07)

ADV approved the row on 2026-12-07 (conditions: the negative `PAPER 046` is kept as a limit, not excluded; a downgrade or narrowing stays a commit candidate; no placeholder is guessed). Hypothesis level; not medical advice.

**Question.** `CLAIM 022` ("Severe WWOX-null phenotypes can begin prenatally and may include detectable fetal brain abnormalities", status `consolidated baseline`) cites only `paper 216` = `CORPUS P216`, `Identifier: PENDING`. Do identified, read records carry that statement?

**Seen before this rule was fixed** (not blind): the `CLAIM 022` block (title, status, source, summary); the heading numbers of a first keyword hit list (`PAPER 019, 020, 029, 046, 094, 401`, then a narrower one); for `PAPER 046` one sentence: a fetus at 21 weeks with mild cerebellar vermis hypoplasia and normal gyration and lamination; `CLAIM 014`'s 2026-11-28 pointer that only PMID 32581702 observes development before birth in its own material.

## Pool (mechanical, closed before reading)

Every `PAPER`/`CORPUS` record in `registries/paper_registry_current.md`, plus every record cited in the blocks of `CLAIM 014`, `CLAIM 022`, `CLAIM 030` and `CLAIM 031`, whose registry block matches (case-insensitive) one of: `fetus`, `fetal`, `fetale`, `fetali`, `foetal`, `prenatal`, `prenatale`, `antenatal`, `in utero`, `intrauterine`, `autopsy`, `autopsia`, `ultrasound`, `ecograf`, `stillbirth`, `termination of pregnancy`, `hydrops`. The list is written to `POOL_CLAIM022.tsv` before any record is read for content. No placeholder (`CORPUS P216` or other `PENDING`) is identified or matched by topic.

## Criteria

A record is a CASE INSTANCE only if all hold.

- **H1, identified and read:** PMID or DOI, and a full-text read at results depth in the ledger (or the case text held).
- **H2, human genotype:** the source states a WWOX homozygous or compound-heterozygous deletion, or a biallelic loss-of-function genotype, in the individual (fetus, child or family member).
- **H3, prenatal observation:** a fetal or prenatal imaging finding or an autopsy/neuropathology of a fetus or terminated pregnancy, with a brain statement.

Each case instance is classified **ABNORMAL** (a brain abnormality is described), **MILD-OR-NORMAL** (the brain is stated normal or only mildly abnormal) or **NO BRAIN STATEMENT**. Instances from one family count once. Mouse and organoid records are listed separately and never counted for the human sentence.

## Decision, fixed now

- **2 or more independent families ABNORMAL:** the sentence stands on named sources; the status stays; any MILD-OR-NORMAL case is added as a limit on "detectable".
- **Exactly 1 family ABNORMAL:** propose narrowing to "reported in one family" and flag the `consolidated baseline` status for review; MILD-OR-NORMAL cases added as a limit.
- **0 families ABNORMAL:** propose a downgrade (the refuting outcome), reported plainly.

A MILD-OR-NORMAL case never turns an ABNORMAL one into a failure: it limits the word "detectable" and "all".

## Reader

One blind delegate (sonnet, medium) receives the pool files and H1 to H3 without the claim, the decision or the expected answer; it returns one row per record. IT assigns family identity and the decision. Starts after the CLAIM 028 second reader has finished (one delegate active).
