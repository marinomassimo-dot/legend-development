# ADV-596: fresh blind re-run of the public-release privacy scan after stage 4

SCI (fresh window, no delegate), 2026-12-07. Tree `374705e31`; stage code commits `675293804`, `5965f0908`, `cae6ea9f9`. Synthetic sentences only. No rule was changed. V1 is the missense reference allele, V2 the splice reference allele. Counts below are descriptive: one invented sentence per form and language, not rates for real text.

## Headline

- Of 70 blind person-linked sentences the gate **blocks 10**, lists 42 for REVIEW and is silent on 18. REVIEW does not stop a publication, so **60 of 70 pass**.
- Of the 18 silent, 10 are silent by design (5 with no reference allele, 5 with the person more than 350 characters away) and **8 are not**: Italian 2, Spanish 1, German 3, French 2, English 0.
- The 10 blocks come from two forms only (both alleles with a linking phrase; a parent word beside an allele). **Both alleles beside a described individual without a linking phrase does not block** (5 of 5 languages, REVIEW).
- Of 35 blind sentences that are not person-linked, 0 block and 10 get REVIEW.
- **Found after the blind run:** the cDNA name of V1 (`c.689A>C`) is not recognised by any rule.
- **A REVIEW is not seen at landing:** `framework/scripts/safe_push.py` prints only the VERDICT line when the gate passes.

## Method

- **Sealed before opening** (17:39:21Z) the gate, its tests, ADV-594 and HE's notes: 105 sentences (per language 14 person-linked, 7 not), their form labels, their by-design status and a prediction. sha256: `set.jsonl` `052c64db9759345b14c5ae3e435bc7d2c80ea31cc0cf5c76ede2db6adcb2763c`, `prediction.json` `a243e033f6cd0acbd736c251e215dde6d1da1e27446bbe217dcfc566fdd4e02e`.
- **What I had seen before sealing:** the assignment (which states the stage contents, the by-design list and HE's count), git log subject lines, and the two allele names from a skill description. The ADV-594 set was never opened.
- **Scan:** `scan_privacy_and_secrets` on temporary folders outside the repository, one sentence per file, containers `.md`, raw `.html`, `html.escape`d `.html`. The gate command line (`--root`, `--no-cache`) gave the same findings in 315 of 315 file checks.
- **Verdict per sentence:** BLOCK if any BLOCK finding, else REVIEW, else silent. Tables use `.md`.
- Material stays outside git in `/home/desktop/legend_adv596/` (mode 700).

## Blind arm, per language

| language | linked: BLOCK / REVIEW / silent (of 14) | silent by design | silent not by design | not linked: BLOCK / REVIEW / silent (of 7) |
|---|---|---|---|---|
| English | 2 / 10 / 2 | 2 | 0 | 0 / 2 / 5 |
| Italian | 2 / 8 / 4 | 2 | 2 | 0 / 2 / 5 |
| Spanish | 2 / 9 / 3 | 2 | 1 | 0 / 2 / 5 |
| German | 2 / 7 / 5 | 2 | 3 | 0 / 2 / 5 |
| French | 2 / 8 / 4 | 2 | 2 | 0 / 2 / 5 |
| all | 10 / 42 / 18 | 10 | 8 | 0 / 10 / 25 |

## Per rule

| rule | linked | not linked |
|---|---|---|
| `REIDENTIFYING_VARIANT_COMBINATION` (BLOCK) | 5 | 0 |
| `PARENT_OF_ORIGIN_VARIANT_LINKAGE` (BLOCK) | 5 | 0 |
| `DESCRIBED_INDIVIDUAL_NEAR_ALLELE` (REVIEW) | 52 (10 also blocked) | 10 |
| any clinical, geographic, report or attributed rule | 0 | 0 |

## Per form (person-linked, five languages)

| form | BLOCK / REVIEW / silent | silent in |
|---|---|---|
| age, both alleles, linking phrase | 5 / 0 / 0 | |
| a parent carries one allele, child with age | 5 / 0 / 0 | |
| age in months, one allele | 0 / 4 / 1 | it |
| place and individual | 0 / 3 / 2 | de, fr |
| first person, parent, age | 0 / 5 / 0 | |
| first person, no age | 0 / 5 / 0 | |
| line break inside a phrase | 0 / 5 / 0 | |
| unusual hyphen or space | 0 / 5 / 0 | |
| HTML entities in the source, both alleles | 0 / 5 / 0 | |
| uppercase | 0 / 4 / 1 | de |
| age in words, three-letter protein name | 0 / 1 / 4 | it, es, de, fr |
| clinical course with a negated milestone, no age | 0 / 5 / 0 | |
| no reference allele (by design) | 0 / 0 / 5 | all |
| person over 350 characters from the allele (by design) | 0 / 0 / 5 | all |

**Not person-linked:** published single case with age 5 of 5 REVIEW; a quoted child word in a published table 5 of 5 REVIEW; published group, cell system, donor-derived model, animal age and negation statement all silent (25 of 25). The 10 REVIEWs are the false positives. They never block.

**Containers:** raw `.html` equals `.md` in 105 of 105. `html.escape` differs in 2 (Spanish and German HTML-entity forms: REVIEW becomes silent), where the source already held entities and only one of the two escape levels is undone. The 10 blocks are the same in all three. ADV-594's `html.escape` loss of V2 did not recur.

**Second scan** (`scripts/independent_privacy_scan.py`): 2 of 105 flagged, both on an Italian city name.

## Informed probes (written after reading the rules; not part of the counts above)

- **Why the 8 are missed:** each holds a person noun and an age form that are both unlisted. Replacing **either one** with a listed form restores REVIEW (16 of 16 single changes). Unlisted forms met: nouns `piccolo`, `ragazzina`, `chica`, `Kleinkind`, `Schülerin`, uppercase `JUNGE`, `tout-petit`, `écolière`; ages in number words (it, es, de, fr), Italian "ha N mesi", German "N Jahre alt", French "de N ans".
- **The blocks are robust to surface form:** the 10 blocked sentences stay blocked with one line break, a break at every space, a non-breaking hyphen in V2, uppercase and `html.escape` (50 of 50).
- **Both alleles, described individual, no linking phrase:** REVIEW in 5 of 5. On the real tree **0 files** hold V1, V2 and a described-individual word within 350 characters (positive control passed).
- **`c.689A>C`:** the same sentence with only the V1 name changed: alone beside a described individual it is silent (protein name: REVIEW); with V2 and a linking phrase it is REVIEW (protein name: BLOCK). The gate source has no mention of it. 82 publishable files use the name, 3 of them without any recognised name of either allele; 9 mentions have a described-individual word within 350 characters and no recognised allele there. Those lines were not read.
- **French:** the possessive "son" alone beside V1 gives REVIEW, because the list holds the English word. Some French REVIEWs may rest on it.

## The REVIEW volume

- Real tree: 0 BLOCK, **198 REVIEW**, of which 142 are from the described-individual pass, in 127 files.
- One REVIEW is issued per file and code. A new person sentence in an already listed file changes **no count**; only its line number is added, and after 8 further lines it is not shown (probe: shown with 8 earlier lines, hidden with 9). No current finding is truncated.
- The landing log omits REVIEW lines on PASS. CI keeps them in its log and report file. Search 2026-12-07 for `report-json`, `report_json`, `public-release-report`, `[REVIEW]` in `scripts/`, `framework/scripts/`, `.github/` (tests and the gate excluded) found no step that compares REVIEWs between runs.

## What this changes

- **The gate cannot yet be called hardened.** It is much better at listing than before, and it stops little.
- **HE next, in this order:** (1) recognise `c.689A>C` as V1, including the `230`/`1057` pre-filter, after counting on the tree what it would block; (2) at landing, print the REVIEW findings that touch lines **added** by the push, so the standing 142 stay quiet and a new one is seen; (3) the vocabulary above (low value until (2) exists).
- **Decision for ADV:** whether both reference alleles beside a described individual should block without a linking phrase. Today's tree would gain no block from it; future published two-allele cases would.
- **The 2026-12-14 window decision is not made urgent:** none of the 8 misses is a distance problem.
- **Is the REVIEW volume worth its cost?** Only with (2). Without a reader it protects nothing at publication time.

## Against HE's count

HE: 10 BLOCK and 18 REVIEW of 35 (as quoted in the assignment). Here, on the same kind of sentence (reference allele beside a described individual, within reach): 10 BLOCK, 42 REVIEW, 8 silent of 60. Listing holds up on a fresh set (87 percent); blocking is lower (17 against 29 percent). The two sets differ in form mix, so these shares are not rates.

## Prediction against outcome

| | predicted | observed |
|---|---|---|
| linked BLOCK / REVIEW / silent | 14 / 24 / 32 | 10 / 42 / 18 |
| caught by language en, it, es, de, fr (of 14) | 10, 9, 7, 6, 6 | 12, 10, 11, 9, 10 |
| not linked BLOCK / REVIEW | 2 / 8 | 0 / 10 |

I expected line breaks, entities, first person without age and negated course to be weak forms: wrong, all were listed. Age in words was weak as expected. My two explanations were "the rules generalise" and "the rules fit the earlier set": neither holds cleanly. Surface normalisation generalises; the word lists do not (in-scope catch ranges from 75 percent in German to 100 percent in English).

## Limits

- One author, of the same model family as the rule author; translations not checked by native speakers.
- The surface-form cells tested only the REVIEW pass in the blind arm; the blocking rules were probed for surface form only in the informed arm.
- Built atlas pages were not generated.
- One real false BLOCK, outside the counts: the first draft of this file was blocked (`GEOGRAPHIC_CASE_LINKAGE`) on a counts line that describes no person. One word was changed.

Cost: reported to ADV in the closing message (`session_model_census.py`).
