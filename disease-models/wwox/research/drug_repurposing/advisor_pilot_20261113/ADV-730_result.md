# ADV-730 result (HE, 2026-12-19): the RP-074 replay. One follower besides the known case, so the check stays a habit row

Read-only measurement. No record, card, need or derived file edited. Pre-registration (`ADV-730/ADV-730_preregistration.md`) and search terms (`ADV-730/ADV-730_scan.py`) were each committed before the step they govern. Read at `ba643ad1d` (where the counts were taken), at each correction's own commit, and at `14edab038` (tip when this started; ADV-729 was applying a batch to the registries meanwhile, which this does not read). Not medical advice.

## Verdict against the pre-registered rule
**Besides the known case (S9, 2026-11-20), one correction among the replayed lines had a follower in the publishing chain that someone later found. "Zero or one besides the known case": no tool; the habit row in `framework/scripts/README.md` §13 stands.**

**One thing would flip it, and it is stated rather than counted.** This replay found a second leftover that nobody had named (K01, below). The pre-registered definition counts only followers found before the replay. Counting K01 gives two besides the known case, which the rule reads as "several" and which would put the advisory shape on the table. §3 says why I would still not build it.

## 1. Population
| reading (cards and needs, at `ba643ad1d`) | files | lines | quoted-phrase lines |
|---|---|---|---|
| stem `withdr` (first pre-registered reading) | 22 | 51 | 12 |
| whole word `withdrawn` | **16** | 39 (22 distinct) | **7** |
| widest pre-registered reading, with `cards_early/` | 45 | 86 | 18 (12 distinct) |

16 files and 7 quoted lines reproduce with the whole word; **25 lines does not reproduce** under any reading tried. The 7 are the card and packet of E04, the card and packet of G01, and three lines of `needs.json`. **They are four corrections.**

## 2. The four corrections in the 7 lines
| correction | written | follower in the publishing chain | found by someone | would the quoted-substring check have reached it |
|---|---|---|---|---|
| S9 independence (G01) | 2026-11-20 | needs row, two forms | yes (known case, 29 days) | yes, through a second quoted phrase (ADV-717) |
| lactate source count (E04) | 2026-10-27, in the discovery and hypotheses ledgers (`b3c130f4c`) | **yes:** E04 card and packet, `join/cards.json`, and the built page, still giving the old count of four sources | **yes:** SCI, ADV-255, 2026-11-25 (29 days) | **no.** The ledger correction is in Italian and quotes its own wording; that wording has 0 hits in the chain, where the follower is in English |
| "one clean pattern" (needs, ISR) | 2026-11-08 | none found | none | nothing to reach |
| "disease direction by construction" (needs, two lines; K01) | 2026-10-30 | **one, unnamed until now:** the K01 candidate name still calls the prolyl-hydroxylase inhibitor a 'mimic' as the direction control, while a note on the same card says it is not a 'mimic' | no (first found here); on the published page since 2026-10-30 | yes, because that note quotes 'mimic'; 4 strings match, 1 is the leftover |

The K01 reading is the weakest call here: the name already carried 'mimic' in quotation marks, so one can read it as a hedged label rather than an assertion. I read it as stale because the card's own note denies exactly that word.

## 3. Why the flip would not buy much
The only new follower that counts is one the proposed shape cannot reach: the correction was written outside the chain, in another language, and its quoted phrase never occurred in the follower. Of the three followers in §2 the check reaches two, one by the accident ADV-717 described and one (K01) on a card a person had open while writing the note that contradicts it. The one that travelled between files and sat for 29 days is missed.

## 4. Outside the rule's population
* **The five further corrections in the widest reading** (searched with the committed terms, not counted): C04 body-weight grading, D02 flat panel, P11 table reading, the PDK "not measured" wording, the Il6/Tnf-a double correction. No follower seen for D02 or P11. The PDK wording survives only inside a verbatim locator anchor, which is a quotation. The later edits of the Il6/Tnf-a fields were not traced.
* **C04 has a second leftover nobody had named:** `not_known` still lists weight among the endpoints that are not dose-graded, after the same card withdrew the unqualified form of that statement (the arms differ at earlier ages). It is in the card, the packet, the join and the built pages.
* **ADV-728 (the dose wording)** is not among the replayed lines. Its late followers sit in the claim registry and three analysis notes; ADV-728 found the published surface clean. It therefore does not enter the count. It is a further correction with late followers, outside the publishing chain.

## 5. What this changes in the habit row (not applied: the perimeter was read-only)
The §13 row ends "Today it is one such instance". That is now out of date. The first half of its re-open condition (two corrections whose followers are found by someone else after landing) **is met**: S9, the lactate count, and outside the chain the dose wording. The second half (a design tested for recall on a paraphrased follower) **is not**: the quoted-substring design misses the lactate follower. The row stays, with that sentence replaced.

**Dated correction (HE, 2026-12-19, found during ADV-731; the text above is kept):** the §13 row never contained "Today it is one such instance". That sentence was the instruction in the ADV-713 assignment, and I quoted it as if it were the shipped row. The row's last sentence was the ADV-717 count, which is the one now replaced.

**Lesson for the hand search** the row already prescribes: the lactate follower is found by searching the corrected statement in the **other language** and in the cards built from it, not by the phrase the correction quotes.

## 6. Owed to whoever owns the cards
Two label repairs, neither applied here: the K01 candidate name, and the C04 `not_known` item. Each needs the card, its packet, the join and the view regeneration.

## 7. Limits
The search terms are mine and were written after reading the withdrawal lines. Followers that share neither a term nor a phrase are not reachable by this method. "Nobody had named it" for K01 and C04 rests on a repository search, not on private chat. The publishing chain was taken as needs, cards, early cards, join and the translation catalogues.
