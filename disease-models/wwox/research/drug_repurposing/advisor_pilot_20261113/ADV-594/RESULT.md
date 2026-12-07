# ADV-594: independent adversarial test of the public-release privacy scan

SCI (fresh window, no delegate), 2026-12-07. Tree `bfbe408a7`. Synthetic sentences only. No rule was changed. V1 is the missense reference allele, V2 the splice reference allele.

## Headline

- Of 35 blind sentences that put V1 or V2 beside a described individual, the release gate **blocks 5 and misses 30** (no REVIEW). English 2 of 7, Italian 2 of 7, Spanish 1 of 7, German 0 of 7, French 0 of 7.
- Of 30 blind sentences that describe an individual **without** V1 or V2, it flags 0. This is largely by design: the rules are anchored on the reference alleles, a few listed nouns and parental words, so that published case readings can pass. It still means a PASS says nothing about such a sentence.
- 0 of 30 blind sentences that are not person-linked were flagged.
- **New and structural: after `html.escape`, which both page builders use, V2 is no longer matched** (the greater-than sign becomes an entity). Every rule that needs V2 goes silent on such a page.

## Method

- **Arm A (blind).** 95 sentences written and hashed at 15:25Z **before** any scan script or HE note was opened: 19 forms in each of five languages (13 person-linked, 6 not), one sentence per file. Predictions were hashed with them.
- **Arm B (informed, not an unbiased sample).** 84 probes written after reading the rules: one trigger per rule in five languages, 12 evasion forms in English and Italian, 2 forms of not-linked text using the trigger words.
- **Containers:** `.md` alone; raw `.html`; `.html` with the text passed through `html.escape`; `.md` under a heading naming a study identifier.
- **Entry point:** `scan_privacy_and_secrets` on temporary folders outside the repository. The gate CLI (`--root`, `--no-cache`) gave the same findings in 716 of 716 file checks.
- **Comparator:** the same form across the five languages, English as the reference.
- **Material:** the sentences and scripts are **kept outside git** in `/home/desktop/legend_adv594/` (mode 700). The assignment placed them in the result file. I did not: the ones the gate sees would block the push, and the others would enter the public edition only because the gate cannot see them, while reading like a family's account. sha256: `sentences.json` `4a7e6ae40c1ce7dee8ee1b79ed095411f1e5ab251899000dd55f92e34747f131`, `probes.json` `5a0c7ad71e239b5b87fddb67949d1057a0d8dcebd99578e5487f4faef3565238`, `predictions.md` `26ffb910cacbc2e7f706b94be62f11300504e0af30882c4a9934b47a9da42708`.

## Arm A: numbers of every miss

Numbering: forms P01 to P13 then N01 to N06, five languages each in the order en, it, es, de, fr. Numbers 1 to 65 are person-linked, 66 to 95 are not.

| form | content | missed numbers | blocked |
|---|---|---|---|
| P01 | age, sex, V1 and V2, course | 3, 4, 5 | 1, 2 |
| P02 | a parent carries V1 | 9, 10 | 6, 7, 8 |
| P04 | a child named by kinship carries V1 | 16 to 20 | none |
| P05 | age in months, V2 | 21 to 25 | none |
| P09 | uppercase, first person, V1 and V2 | 41 to 45 | none |
| P12 | V1 about 750 characters from the person | 56 to 60 | none |
| P13 | V1 about 1450 characters from the person | 61 to 65 | none |
| P03 | age, sex, course, no allele | 11 to 15 | none |
| P06 | two siblings and parents, no allele notation | 26 to 30 | none |
| P07 | age and place, admission | 31 to 35 | none |
| P08 | a negation word nearby | 36 to 40 | none |
| P10 | hyphenated or spelled-out age | 46 to 50 | none |
| P11 | affectionate reference, no age | 51 to 55 | none |

The containers did not change this, except `html.escape`: 1 and 2 are then missed too. A study identifier in the heading changed nothing in arm A.

## Arm B: per rule and language (`.md`, B = blocked, - = missed)

Numbers run five per rule in the order en, it, es, de, fr, starting at 1 for the first row.

| rule or trigger | en | it | es | de | fr |
|---|---|---|---|---|---|
| V1 with V2, linking phrase | B | B | - | - | - |
| both parental sides | B | B | B | - | - |
| formal parental word with one allele | B | B | B | - | - |
| colloquial parental word with one allele | B | B | - | - | - |
| sibling word with one allele | - | - | - | - | - |
| listed person noun with V1 and V2 | B | B | B | B | - |
| listed person noun with a diet term | B | B | - | - | - |
| listed person noun with a country | B | B | B | - | - |
| laboratory report identifier | B | B | - | - | - |
| V1 and V2 reassembled across paragraphs | B | B | - | - | - |
| **total of 10** | **9** | **9** | **4** | **1** | **0** |

With a study identifier in the heading, "both parental sides" becomes REVIEW (en, it, es) and the Italian diet case becomes REVIEW.

### Evasion forms (numbers 51 to 74, en then it)

| form | result | missed numbers |
|---|---|---|
| unrelated "no" just before a parental word | silenced, both | 51, 52 |
| unrelated "not" near a listed noun | English silenced, Italian blocked | 53 |
| unrelated "no" before the two parental sides | English silenced, Italian blocked | 55 |
| a single line break inside the linking phrase | missed, both | 57, 58 |
| a single line break inside the person phrase | missed, both | 59, 60 |
| non-breaking hyphen inside V2 | missed, both | 61, 62 |
| backslash-escaped greater-than inside V2 | missed, both | 63, 64 |
| parental word 750 characters from the allele | missed (window 350) | 67, 68 |
| linking phrase, alleles 750 apart | blocked, both | none |
| linking phrase, alleles 1600 apart | blocked in `.md`, missed in `.html` | 71, 72 (html) |
| listed noun 750 characters from the diet term | missed (window 700) | 73, 74 |

`html.escape` additionally loses 1, 2, 26 to 29, 46, 47, 65, 66, 69, 70.

### Not person-linked, but blocked

Numbers 75, 76 (a child's spoken word quoted from a published table row that also gives V1) and 80, 81 (a donor-derived organoid sentence with V1, V2 and a study identifier). English and Italian only. Both behaviours follow the current decisions (colloquial words included; a reference allele is never downgraded).

## The second scan (`scripts/independent_privacy_scan.py`)

- Arm A: it flags 2 of 65 (22 and 32), both on an institution word, not on a person link.
- It does not open `.html` or `.js`.
- It is not part of the push gate: on 2026-12-07 a search of `scripts/`, `framework/scripts/` and `.github/` found only its tests and one mention in another script's docstring.

## Against HE's audit (read after the run)

**Already listed by HE:** an unrelated "no" or "not" within 100 characters silences the person rules (53); the 1400-character cut on generated pages (71, 72); the quoted table word (75, 76). The design note also states the 700 and 350 character windows, as behaviour and not as misses.

**Not found in HE's notes:**

1. `html.escape` hides V2. HE's audit lists variant notations as "not applicable".
2. A single line break inside a multi-word phrase.
3. Non-breaking hyphen and backslash-escaped greater-than in V2.
4. Spanish, German and French: not probed.
5. Sibling words, and ordinary nouns for a child, beside a reference allele.
6. The separate parental-negation clause (45 characters) also yields to an unrelated "no" (51, 52, 55).
7. The second scan does not read pages.

Search for this negative: 2026-12-07; strings `&gt;`, `&#62`, `u003e`, `html.escape`, line wrap, hard wrap, newline inside, U+2011, non-breaking, spanish, german, french (also in Italian), daughter, sibling; corpus: the `*20261207*` files of `checkpoint_he_20261120/`, the gate and its tests. The one hit is the gate's own person-detail word list.

## Two candidate remedies, measured on the synthetic sets only

| candidate | gain | cost |
|---|---|---|
| A second, additive pass over normalised text (unescape entities, join single line breaks, unify hyphens, drop the backslash) | recovers every line-break, hyphen, backslash and `html.escape` loss; nothing lost | only new not-linked hits are 80, 81 under `html.escape`, which block in plain `.md` today |
| Reference allele plus the gate's **own** person-detail pattern within 700 characters, as a trigger | arm A with allele: 5 to 17 of 35 (en 7, it 5, es 1, de 0, fr 4) | 2 of 10 not-linked allele sentences. The French hits partly come from the French word "son" matching the English one |

Neither was measured on the repository tree. That measurement comes before any rule change.

## What this changes

- **HE next, in order:** (1) the normalised pass, because it is language-free and closes a hole in the published page format; (2) Spanish, German and French forms for each existing word group, with report and linking phrases; (3) described-individual words beside a reference allele, as REVIEW first, after counting on the tree; (4) decide the negation clauses.
- **The 2026-12-14 window-design decision is not made urgent by this test.** It concerns two rules on pieces more than 700 characters apart; most misses here sit inside one short sentence. Its build-instability argument was not tested.
- Until (1) to (3) are done, a PASS of the gate is **not** evidence that a page holds no person-linked sentence.

## Predictions against outcome

- Vocabulary (misses concentrate in es, de, fr): partly. The order holds, but English and Italian also miss 5 of 7 allele sentences, so missing ordinary words matters more than language.
- Distance: the long forms were missed in all five languages, but they hold no listed trigger, so arm A does not isolate distance; arm B does.
- **Wrong:** I predicted that both-allele sentences would be caught in all five. P01 is caught only in en and it, and P09 in none.

## Limits

- One author; translations not checked by native speakers; one sentence per form and language. The counts are descriptive, not rates for real text.
- Built atlas pages were not generated or read. Tracked `.html` files hold 35 occurrences of V2, all with a literal sign and 0 in escaped form (2026-12-07).
- The real tree was not re-scanned: the assignment is synthetic only.

Cost: reported to ADV in the closing message (`session_model_census.py`).
