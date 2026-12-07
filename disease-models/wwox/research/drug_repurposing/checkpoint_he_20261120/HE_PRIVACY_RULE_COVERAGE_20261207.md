# Re-identification rules of the release gate: Italian wording and the suppression clause (HE, 2026-12-07)

Asked by ADV on a gap seen by IT. Measured with synthetic sentences. V1 and V2 stand for the two reference alleles. No repository sentence is quoted here.

## Measured on the rule as it was
- **Italian:** 10 of 10 synthetic sentences passed where the English form blocks. The linkage list held a few Italian forms of compound heterozygosity and "biallelic" in the singular; the list of person words and the cross-paragraph closing phrases held none.
- **English too, and worse:** the clause that suppresses the person rules matched the negation "no" inside a word. A nearby `genotype`, `phenotype`, `diagnosis` or `known` silenced all four rules (5 of 5 synthetic sentences passed). A gate PASS before this date is not evidence that no such sentence exists.

## Landed (stage 1)
- The two VARIANT rules (two-allele combination, parent of origin) now ask for the negation as a whole word. Clinical and geographic rules are unchanged.
- 8 planted cases are missed by the old rule and caught by the new one; 93 gate tests pass; the privacy scan of main with the new rule blocks nothing.

## Not landed, and why
- **Whole word for the clinical and geographic rules:** newly blocks 15 lines of main (12 clinical, 3 geographic). All were read: published studies or method text, none about V1, V2 or a private person. One is in the hash-chained read ledger and cannot be reworded.
- **Italian forms** (local branch `he/privacy-italian-forms-20261207`): newly blocks 5 lines of main. All were read; none names a private person. Their locations and classes went to ADV. Lands after those passages are translated or repaired.
- **Still open after stage 1:** an unrelated real "no" or "not" within 100 characters also silences the rules (2 of 2). Closing it means binding the negation to the person word, which changes what policy sentences may say: a decision, not a patch.

## Other branches
Every file that differs from main on 178 refs was scanned with the full fix: no finding on any branch published to the remote. Local branches hold copies of the main lines and a few published-case readings.

## The two passages ADV named
Neither attaches V1 or V2 to a person. No further person-level read is needed before they are translated; the English wording has to avoid the linking phrase, or the rule will block it.

## Update, later on 2026-12-07: stages 2 and 3 landed

- **Stage 2** (Italian forms) landed at `965b766d0` after IT_49 reworded the lines that would have blocked.
- **Stage 3:** the clinical and geographic rules are silenced only by a whole-word negation. A hit that only the old substring reading silenced is REVIEW when (a) the attribution window names a study, or (b) the person word is "patient-derived" (or the Italian phrase) and the 700-character window holds no variant notation, allele or genotype word, age, sex, family, index person or pronoun; in both cases no reference allele or genotype may be near. Everything else blocks. (b) was approved by ADV on these conditions.
- Words that only describe an engineered model (knockout, null, KO, engineered) do not count as variant notation when they stand alone; "mutant", "mutation", "variant" and "carrier" do (ADV, same day; measured: no REVIEW line moves back to BLOCK).
- Measured over one tree, old rule against new: no earlier finding lost or changed; 15 newly surfaced findings, of which 8 REVIEW and 7 BLOCK on six lines. Five of those lines were reworded in our own prose and one section heading now names its study (which makes it REVIEW). Final gate: 0 BLOCK, 49 REVIEW (40 before).
- The known limit above (an unrelated real "no" or "not" nearby silences a rule) is unchanged.
