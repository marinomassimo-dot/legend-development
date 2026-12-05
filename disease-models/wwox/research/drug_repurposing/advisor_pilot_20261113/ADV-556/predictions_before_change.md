# ADV-556 — predictions fixed before the generator is changed

Base: main e728ecdf2 (build outside the repository; section hash and card list in `LOG_base_build.txt`). Facts already read before this file: the base build shows sultiame, sodium dichloroacetate and clemastine as "Targeted comparison" cards with no Decision box; a scan of the register (`scan_bare_verb_labels.py`, run on the base) finds **seven** bare-verb labels, not two: sultiame and sodium dichloroacetate (group "comparison") and ascorbic acid, glycine, carnosine, taurine, creatine (group "deferred"); `git log -S` dates the clemastine line that says "parked for trial prioritization" to 2026-11-23 (dc7635dfb) and the line the card is built from ("Completed targeted follow-up: clemastine.") to 2026-11-27 (30f6b33b7).

## Rule (a) — bare-verb label

Two explanations for why sultiame and DCA show no Decision box:
- E1: `decision_phrase()` returns "" for a one-word phrase by design (ADV-539), so the box is empty by construction; the lead's first sentence already holds the decision.
- E2: the first sentence is not a decision statement, so the empty box is correct.

Predicted observable (E1 true for these two, E2 true for some of the other five): a rule written exactly as "when the label is a bare verb, show the lead's first sentence" changes **seven** cards, not two, and the five deferred cards would get a first sentence that is a finding ("All six human libraries passed input integrity checks.", glycine) labelled Decision. Therefore the rule needs a scope the order does not state: (i) the card group "comparison" (the tag of a deferred card already says "Follow-up deferred", which is why ADV-539 found the bare verb adds nothing there) and (ii) a first sentence that itself states a trial decision. With both, exactly two cards change.

Counterexample that would refute the scoped rule: a comparison-group card with a bare-verb label whose first sentence is a finding. None exists now (scan); a test builds one and expects no box.

Sultiame has no `why` box, so its found box begins with the same sentence; the existing skip-when-restated rule would hide the new box and change nothing. Prediction: to fix sultiame the sentence must **move** from the found box to the Decision box (no copy, no new text). DCA has a comparison-table `why`, so it gains a box and keeps the sentence in the collapsed block as every card does.

## Rule (b) — slug with several checkpoint lines

Two explanations for clemastine:
- E1: the generator reads the first line of the slug and uses later lines only for links, so a decision on a later line is lost.
- E2: the first line is the newer and supersedes the older "parked" statement, so the card is correct.

Predicted observable: E1 holds. The 2026-11-27 line says "Clemastine stays a preclinical comparator" and its Reopen sentence does not withdraw the older parked decision, so E2 is not supported; the Decision box gains "Parked for trial prioritization." and nothing else on the card changes (tag, strand, role, title, links, boxes). Building the whole card from the second line would change more (group and tag to deferred, found text, collapsed block): measured and reported, not applied.

Counterexample: if the second line were the one with Reopen conditions that are met, or the register said "supersedes", the older phrase would be wrong; grep finds none (roadmap, ledger and portfolio name no clemastine decision).

## Build

- Section differs only on sultiame, sodium_dichloroacetate, clemastine (3 changed, 0 added, 0 removed), tag/title/strand/role/links identical on all three.
- Only the Decision box is added to DCA and clemastine; sultiame gains Decision and loses the same sentence from "What the analysis found".
- No internal text (ADV-\d+, IT/SCI/HE numbers, research slot, portfolio reconciliation, Codex, mandate, repository record): 0 hits; 0 unreviewed dosing hits.
- New tests fail on the base generator.
