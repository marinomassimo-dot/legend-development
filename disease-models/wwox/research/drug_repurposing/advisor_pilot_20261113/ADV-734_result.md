# ADV-734 result — was L586 the only "superseded, not false" line that asserts something the source contradicts?

Seat: HE (`plan`). Date: 2026-12-19. Read-only measurement; one dated line added to ADV-728_result.md (section 5). No record of the model was edited: every line that moves class already carries or has been replaced by an ADV-729 dated correction. No dose figure appears in this file; vector arms are LD and HD, and the three arms of the paper's Figure 2 are named by what they are.

## 1. Answer

**Three of 24, not one of nine. Two lines move besides L586, and both are already corrected.** Of the 24 line targets that ADV-728 §3 classed "superseded but not false", 21 stay superseded (an inference or a guardrail that outran the data, but no statement the source contradicts) and 3 move to false: second_pass DOSAGE row (L584 at the commit ADV-728 read, L586 now; already known and corrected by ADV-729), `canonical_impact_and_negative_audit.md` L40, and the first clause of the working-model AAV9 line at L148. The classification is 21/24 = 87.5 % right on lines, 6 of 8 files right (8 files carry a line target; the ninth file in the brief's count, the derived pathograph export, holds two copies that follow their sources and were not classified on their own).

New finding about records: **zero**. L40 carries ADV-729's dated line, which already gives the reason in the right form; WM L148's false clause was replaced by ADV-729 in the same batch. The brief's "89 per cent right" is, for lines, 87.5 per cent, and it is usable, but the two misses were not random: both sit in the one place where a threshold was read across four doses.

## 2. Population and denominator

Rows: `ADV-728/ADV-728_followers.tsv` (432 rows; verdict column present, so the obsolete_if of the brief does not fire). Line targets: the list in ADV-728_result.md §3 "Superseded but not false", as of commit 8831ecd0f, read with `git show` and located by content where ADV-729 had shifted numbers.

| file | line targets (ADV-728 numbering) | n |
|---|---|---|
| working_model_current.md | L103, L148, L152, L179, L251, L255 | 6 |
| claim_registry_current.md | L223, L224, L231, L256, L271, L272 | 6 |
| mechanism_intervention_map.md | L195 (item runs L195-L199), L473, L474 | 3 |
| therapeutic_routing_and_endpoint_hardening.md | L122, L124, L830 | 3 |
| therapeutic_translation_second_pass.md | L584, L786, L851 | 3 |
| dismech_legend_evidence_crosswalk_v2.md | L563 | 1 |
| canonical_impact_and_negative_audit.md | L40 | 1 |
| discovery_ledger_current.md | L3512 | 1 |
| **total** | | **24** |

Not classified separately: `pathograph_export.jsonl` L12 and L2139, derived copies that "follow sources" (ADV-728 §3); they regenerate from the records above.

## 3. Instrument and criterion (fixed before the line-by-line pass)

Held text, from the paper's own manifest (`deepdive_manifests/PMID42422765.json`, Figure 2B entries): three arms. The lower dose without the post-transcriptional element is insufficient to rescue lethality; the vector with the element at the lower dose gives survival comparable to wild type; the higher dose without the element is associated with rescue of lethality and normalisation of growth and glucose. The treated arms are plotted only to about day 27 to 31, so nothing is said on durability.

A line moves to **false** if it asserts a fact about the source that this text contradicts: that no arm survives at the two Figure 2 doses, that four doses form a threshold series, that "none survive" makes the threshold "not an artefact of comparing two doses", or that survival is not rescued at all below HD. A line stays **superseded** if what it asserts is an inference (a threshold, a step, a "refused" lower dose, a floor, a minimum effective dose), a guardrail, or a Figure 3 reading that the held text does not contradict. Search of each line for Figure 2, 2B, "none survive", "no survivors", "four dose", "P40", the Figure 2 dose strings and the WPRE arms, then a read of each hit in its context.

## 4. Line by line

Moves to false (3):

| line | statement the source contradicts | status now |
|---|---|---|
| second_pass DOSAGE row (L584 then, L586 now) | "none survive" at both Figure 2 doses and "not an artefact of comparing two doses" | corrected by ADV-729 (the case that prompted this task) |
| canonical_impact L40 | "threshold real across four doses": two of the four doses are the Figure 2 arms, one of which is reported to rescue lethality over its plotted window | carries ADV-729's dated line that says exactly this; row stays as history |
| working_model L148, first clause | "below HD survival is not rescued at all": contradicted by the higher Figure 2 dose (below HD) and by LD, which postponed death (also listed in ADV-728 §2 for its "followed to P40 only" note) | the bullet was replaced by ADV-729 and its dated note names the earlier wording |

Stay superseded (21), with the reason:
- WM L103, L179, L251: a threshold between LD and HD, and "the low-dose arm does not survive" (its last death at about day 77 holds); Figure 3 reading plus inference. The "followed to P40 only" notes inside L103 and L148 were already false in ADV-728 §2 and were replaced by ADV-729.
- WM L152, L255 and registry L272, L271: a "floor" and "a minimum effective dose is known"; unsupported because nothing between LD and HD was tested, not contradicted (LD fails to reach a plateau; HD does). ADV-729 added the dated lines.
- Registry L224, L231, L256, L223: Figure 3 and the Supplementary Figure 3 expression multipliers (the two lower dose strings there concern expression, not survival); the revival trigger and the status line.
- Mechanism map L195-L199, L473, L474; routing L122, L124, L830; dismech L563; second_pass L786, L851; discovery_ledger L3512: the step reading and the intermediate-arm trigger. "A lower, safer dose is refused by Figure 3B" is an over-reach of two arms, not a statement about the source; ADV-729 added dated lines to most of these.

One line outside this list is worth naming because it is the same family and not in the superseded class: claim_registry's blockquote at the adjudication paragraph (L250-L253 then), "four dose levels across two figures (Fig 2B ... no survivors)", is the CLAIM 011 place ADV-729 already corrected as false.

## 5. What this licenses

- The 85-living figure and the class list of ADV-728 stand except for two moves of class (a dated line was added to ADV-728_result.md §3). The count of false living records does not change, because the three false lines were already among ADV-729's corrections; the superseded group is 21 lines, not 24.
- Reading rule: a "superseded" row whose text counts doses or names arms deserves the same check as a false one; a row that only reasons from the two Figure 3 arms does not need it.

## 6. Adjacent finding, not corrected (outside the question)

The Figure 3B numbers in the old reading differ from the held text: LD's curve reaches zero at about day 77 (the registry's later lines say day 79 and the manifest says 77), not about day 90, and the HD plateau is about 76 to 77 per cent, not about 80. ADV-120 recorded this on 2026-11-20 against the working model's L103. The same "about 90 / about 80" appears in the mechanism map item 1 (current L197-L199) with ADV-729's dated line but no numeric note, and in the dismech, registry and second_pass lines that carry dated notes I did not read one by one. This is a Figure 3 numeric reading, not the Figure 2 question; it is a small discrepancy rather than a contradiction of the finding, and I left it for ADV to assign if wanted.

## 7. Limits
Line numbers are those of commit 8831ecd0f located by content; the classification is a reading of each line, not a scan, and the derived pathograph copies were not classified. The other paper's manifest and the receipt ledger were not touched. Not run: the sweep, the gate on new content, any regeneration. The clinical photographs and Figure 4B were not opened.

Process note: the ADV-734 brief is untracked in the root checkout and is not on main, although ADV's message said it had been verified there.
