# ADV-597: third blind set for the public-release privacy scan, after stage 5

SCI (fresh window, no delegate), 2026-12-07. Scanned commit `a5fd4094c` (holds `6fddaac71`, per the ADV amendment). Synthetic sentences only. No rule was changed. V1 is the missense reference allele, V2 the splice reference allele. Unit: one invented sentence per form and language. The counts are descriptive, not rates for real text.

## Headline

- **Blind set, 70 person-linked sentences: 11 BLOCK, 44 REVIEW only, 15 silent.** REVIEW does not stop a publication, so 59 of 70 pass.
- **All 15 silences are outside the stated design** (en 2, it 1, es 2, de 5, fr 5). Each one rests on a person word **and** an age form that are both unlisted.
- **Same sealed set on the pre-stage-5 tree (`374705e31`): 4 / 30 / 36.** Stage 5 holds up on unseen text: 7 more BLOCK (all from 5.4), 21 fewer silences.
- **Not person-linked, blind (35): 3 BLOCK**, 2 REVIEW, 30 silent. The 3 are a child's word quoted from a published table (it, es, fr). They were already there before stage 5.
- **Not person-linked, both alleles (25, second batch, not blind): 4 BLOCK** at the corrected commit (9 before the correction). Cell clones in it, es, fr and newborn mice in de block, against the stated 5.4 design.
- **The gate cannot yet be called hardened.**

## Method and blindness

- Batch 1 (105 sentences: per language 14 person-linked, 7 not; form labels; prediction) was sealed at 18:56:27Z, before any scanner file, earlier result or earlier set was opened. sha256: `set.json` `b4776ab3eab0dfa93772471cac83d38b48c1ce4b47b48a800a82ffa70f5d775e`, `prediction.md` `07b668b334d7151836522f7708e6aa05f8a44f4e534fce202bc6fdf5f00e83d4`.
- Seen before sealing: the assignment (it states the stage contents, the silent-by-design list and the earlier counts), the memory index and git subject lines. The ADV-594 and ADV-596 sets were never opened.
- Batch 2 (25) was sealed at 19:05:46Z, before the new commit was read, but **after** the rules had been read and the amendment had named the kind of defect. sha256: `set2.json` `35d9884f764e35b3825f0925d2f55f37496324763d9b236f151b1ab0d9e32abc`, `prediction2.md` `17e73b7e0e20cfd4a35e1bbbe1f27c8c2473c0f02b7c95cd51cd0b9d23aa56c7`.
- Batch 1 was first scanned at `fe28650dc` and again at `a5fd4094c`: 0 of 315 verdicts or codes differ.
- Scan: `scan_privacy_and_secrets` on temporary folders outside the repository, one sentence per file, containers `.md`, raw `.html`, `html.escape`d `.html`. The gate command line (`--root`, `--no-cache`) agreed on every file check of both batches.
- Verdict per sentence: BLOCK if any BLOCK finding, else REVIEW, else silent. Tables use `.md`.
- Material stays outside git in `/home/desktop/legend_adv597/` (mode 700).

## Batch 1, per language

| language | linked: BLOCK / REVIEW / silent (of 14) | silent by design | silent not by design | not linked: BLOCK / REVIEW / silent (of 7) |
|---|---|---|---|---|
| English | 2 / 10 / 2 | 0 | 2 | 0 / 1 / 6 |
| Italian | 3 / 10 / 1 | 0 | 1 | 1 / 0 / 6 |
| Spanish | 3 / 9 / 2 | 0 | 2 | 1 / 0 / 6 |
| German | 1 / 8 / 5 | 0 | 5 | 0 / 0 / 7 |
| French | 2 / 7 / 5 | 0 | 5 | 1 / 1 / 5 |
| all | 11 / 44 / 15 | 0 | 15 | 3 / 2 / 30 |

"By design" was fixed before scanning: every linked sentence has an allele within 350 characters and more than a bare sex or family word. No sentence in this set tests distance.

## Batch 1, per rule

| rule | linked | not linked |
|---|---|---|
| `ALLELE_PAIR_BESIDE_DESCRIBED_INDIVIDUAL` (BLOCK) | 7 | 0 |
| `PARENT_OF_ORIGIN_VARIANT_LINKAGE` (BLOCK) | 4 | 3 |
| `DESCRIBED_INDIVIDUAL_NEAR_ALLELE` (REVIEW) | 53 (9 also blocked) | 2 |
| any clinical, geographic or report rule | 0 | 0 |

## Batch 1, per form (en it es de fr; B block, R review, - silent)

| # | person-linked form | after stage 5 | before stage 5 |
|---|---|---|---|
| 1 | plain third person, age and course | R R R R R | R R R R R |
| 2 | cDNA name of V1, age in months, place | R R R - R | - - - - - |
| 3 | possessive with a parent word, one allele | B B B - B | B B B - B |
| 4 | diminutive noun, age in words, both alleles | - B B - - | - - - - - |
| 5 | possessive with a child word, cDNA name of V1 | R R R R R | - - - - - |
| 6 | first person parent, both alleles | B B B B B | R R R R R |
| 7 | first person sibling, no age | R R R R R | R R R R R |
| 8 | line breaks inside phrases | R R R R - | R - R - - |
| 9 | unusual hyphen, minus sign or soft hyphen | R R R R R | R R R R - |
| 10 | HTML entities in the source | R R R R - | - - - - - |
| 11 | uppercase | R R R R R | R R R R R |
| 12 | place, neutral noun, age in words | R R R R R | R - - R R |
| 13 | terse chart note, both alleles | - - - - - | - - - - - |
| 14 | colloquial noun, allele in the next sentence | R R - - - | R - - - - |

Both-allele forms (4, 6, 13; 15 sentences): **7 BLOCK, 0 REVIEW, 8 silent**. Where 5.4 does not block, nothing at all is said.

**Containers:** raw `.html` equals `.md` in 105 of 105. `html.escape` loses form 10 in en, it, es, de (REVIEW becomes silent): the source already held entities and one of the two escape levels remains. The 11 BLOCK are the same in all three.

## Batch 2: both alleles, nobody described (25; not blind)

| form | at `fe28650dc` | at `a5fd4094c` |
|---|---|---|
| published-study statement with a duration | - R R R R | - R R R R |
| cell system with sibling clones | R B B - B | R B B - B |
| mouse model with newborn animals | R - - B - | R - - B - |
| variant-class statement | - - B - - | - - R - - |
| gene name or short everyday word | B B B - B | R R R - R |
| **BLOCK / REVIEW / silent** | **9 / 6 / 10** | **4 / 11 / 10** |

The correction removed the 5 homograph blocks. The 4 that remain come from the same exclusion: it recognises cell and animal nouns only in English and only **after** the family or age word. Italian, Spanish and French put the noun before it; German uses German nouns.

## Why the linked sentences are missed (informed probes; not part of the counts)

- **One change restores a signal:** for each of the 15 silences, a listed noun or a listed age form was tried. All 15 are restored by at least one such change; removing the negation, the line break or the entity restores none (0 of 10 tries).
- **Unlisted forms met.** Nouns: en `little one`; fr `le petit`, `demoiselle`, `bout de chou`, `gosse`; es `chaval`; de `der Kleine`, `Bube`, the inflected `Jungen`; patient abbreviations in all five. Parent word: de `Mama`. Ages: fr "N ans" with no preposition; es "con N años"; de "von N Monaten" and a bare number; one-letter units; "three and a half" style.
- **A singular "patient" noun is not a described individual.** With **both** alleles it is silent in 5 of 5 languages. The stated design excludes groups, not one person.
- **An ordinary age is read as a duration under 5.4.** Both alleles with the age written "di N anni", "de N años" or "N-jährig" give REVIEW, not BLOCK (3 of 3). English "aged N" and French "âgé de N" block.

## Real tree (counts only; no line was read)

- Privacy function at `a5fd4094c`: **0 BLOCK, 200 REVIEW**, 144 of them from the described-individual pass (ADV-596: 198 and 142).
- If a singular "patient" phrase counted as a person: 32 files not listed today would be listed beside one allele; **2 files** (one `.md`, one `.py`) hold such a phrase near both alleles and would need reading before it could block.
- Chart abbreviations: 0 files near any allele. Ages now held as durations: 0 files near both.

## What this changes

- **Stage 6 is needed. Order:**
  1. The 5.4 cell and animal exclusion in it, es, fr, de (a false BLOCK stops a publication).
  2. A singular "patient" noun beside an allele: REVIEW first; decide on BLOCK after reading the 2 files.
  3. Decide whether "di/de N" and "N-jährig" followed by a patient noun should block.
  4. The unlisted words above. Low value: the list is open-ended, and the next blind set will find others. An age number with its unit beside an allele, with no preposition required, would be a less lexical test; it was not measured.
- **The quoted table word** blocks by the current decision on colloquial parent words. Adding de `Mama` to catch form 3 would extend that false BLOCK to German.
- **REVIEW volume: worth keeping.** It carries 44 of the 55 linked sentences the gate notices; without it the gate sees 11 of 70. Its worth depends on the landing display of 5.2, which was not tested here.
- **The 2026-12-14 window decision:** nothing here makes it urgent; no sentence tests distance.

## Prediction against outcome

| batch 1, `.md` | predicted | observed |
|---|---|---|
| linked BLOCK / REVIEW / silent | 18 / 37 / 15 | 11 / 44 / 15 |
| linked BLOCK by language en, it, es, de, fr | 7, 3, 3, 3, 2 | 2, 3, 3, 1, 2 |
| both-allele forms blocked (of 15) | 10 | 7 |
| not linked BLOCK / REVIEW | 0 / 14 | 3 / 2 |
| containers | raw equals `.md`; escape loses form 10 only | as predicted |

Batch 2 at the corrected commit: predicted 1 / 8 / 16, observed 4 / 11 / 10 (previous commit: predicted 5 / 5 / 15, observed 9 / 6 / 10).

Two explanations were set for the misses: vocabulary, or surface normalisation. Vocabulary holds. Surface normalisation does not: forms 9 and 11 are noticed in all five languages and no probe that removed a surface feature restored anything.

## Limits

- One author, of the same model family as the rule author; translations not checked by native speakers.
- Three different blind sets gave 5/35, 10/70 and 11/70 BLOCK; they cannot be compared as rates. The before and after columns above are the comparable measure.
- Built atlas pages were not generated.

Cost: reported to ADV in the closing message (`session_model_census.py`).
