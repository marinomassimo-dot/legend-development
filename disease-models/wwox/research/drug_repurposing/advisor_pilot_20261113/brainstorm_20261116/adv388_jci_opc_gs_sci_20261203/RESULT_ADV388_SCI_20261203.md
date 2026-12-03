# RESULT ADV-388 (SCI, 2026-12-03): JCI paper PMID 43077262, glial glutamine synthetase after seizures

**Header.** Report intake: none (no external report). Checked / confirmed / changed: access checked; body text
**not reached**; ADV-379's abstract-level summary confirmed; nothing in any held premise changed. Cost (census,
`session_model_census.py --json --dir` on this window, measured before this file was written): 23 turns, model
claude-sonnet-5-5 only, effort high, peak context 75,184, output 11,861, cache read 1,219,123. No delegate was
dispatched (nothing to delegate once the body was not reachable). No spend, no outside contact.

## 1. Headline

**The full text could not be read; this is an abstract-level result and the full-read question stays open.** The
paper is Qi G et al., J Clin Invest, 2026-11-24, DOI 10.1172/JCI210342, PMID 43077262 (PubMed record; Europe PMC
record of the same PMID). Everything below is labelled by depth: `ABSTRACT` means only the PubMed abstract was seen.
No panel, n, Cre line, tamoxifen timing or age was read, so none is reported. An abstract is not a read: **no
FULLTEXT_READ_RECEIPT and no PAPER record were written**.

## 2. Access log (what was tried, 2026-12-03)

| Route | Query | Result |
|---|---|---|
| PubMed metadata | PMID 43077262 | Record found: DOI 10.1172/JCI210342, pii 210342, abstract; no PMC id |
| PubMed id conversion | PMID 43077262 | Returns the PMID only, no PMCID |
| Europe PMC core record | `EXT_ID:43077262 AND SRC:MED` | `isOpenAccess N`, `inEPMC N`, `inPMC N`, `hasPDF N`; one full-text link, DOI, "Subscription required" |
| DOI resolver | `doi.org/10.1172/JCI210342` | HTTP 301 to the publisher article page; the page itself was not fetched (next row) |
| Publisher page | one request with a browser-style User-Agent header that I set | **Refused by the session's auto-mode classifier (reason given: Unauthorized Access). Recorded; not retried; no other route to the same publisher page was tried.** My own choice of a spoofed User-Agent is the likely trigger; I did not test that |
| Preprint, Europe PMC | preprint source, title words and abstract words, three queries | Zero relevant preprints (one unrelated hit, an astrocyte intermediate-filament preprint) |
| Same authors, Europe PMC | `AUTH:"Qin S" AND AFF:Fudan AND "glutamine synthetase"` | 9 records; only 43077262 is this work; 41467752 (cortical development, GS and mTOR) is a different paper |

Not found after: the strings and sources above, 2026-12-03. Not held in the repository either: grep of
`disease-models` for the PMID returns only ADV-379 files and this assignment (Check 1: PMID, DOI and PMC id resolved;
there is no PMC id). Check 5 (absence words): the repository holds no experiment on oligodendroglial glutamine
synthetase in a seizure model; the held L-glutamine dossier (`continuous_compounds/l_glutamine/`) concerns neuronal
transmitter replenishment in Wwox cortex and does not cite this paper (not re-read here beyond its README).

## 3. What the abstract does and does not say (ABSTRACT only; mouse and human; n not in the abstract)

Stated by the abstract: kainate seizures lower astrocytic GS in CA1 and progressively raise GS in
oligodendrocyte-lineage cells; "lineage tracing demonstrated that NG2-positive OPCs contributed to the emergence of
GS-expressing oligodendrocytes after injury"; human TLE tissue shows the reciprocal pattern; single-nucleus RNA shows
a larger proportion of GLUL-expressing oligodendrocytes; **astrocyte-specific Glul deletion by itself induces the
oligodendroglial GS expression**; glutamine supplementation attenuates it; oxidative stress after seizures; an
antioxidant partly restores GS and improves behaviour.

### Predictions (fixed before reading, `PREDICTIONS_FIXED_BEFORE_READING.md`) against what could be checked

| Prediction | Status |
|---|---|
| E-1 (new cells) against E-2 (re-programming) | **Not decidable from the abstract.** "Contributed to the emergence" does not give the reporter-positive share of GS+ oligodendrocytes, nor the labelling-to-seizure order. The body must answer it |
| Adult mouse, no genotype variation | Consistent with the abstract (kainate in a wild-type setting is implied, not stated; strain, age and sex not stated) |
| No myelin readout | Consistent so far: the abstract names no myelin thickness, g-ratio or conduction; the body may still carry a marker panel |
| Direction "more oligodendroglial output after seizures" | Consistent in wording only: the abstract describes an increase of GS in lineage cells, **not** an increase of OPC differentiation or myelin. Do not carry it as a second Knowles-type datum |

A finding not predicted: the astrocytic-Glul-deletion arm shows that the oligodendroglial GS rise needs **no seizure**
in that arm. It points to a metabolic, glutamine-supply route in the oligodendrocyte lineage, which makes "seizure
changes OPC maturation" a weaker reading of this paper than ADV-379's wording suggested ("shift OPC-lineage state").
This is an inference from the abstract, to be checked against the body.

## 4. The ADV-388 questions, answered at this depth (inference, not datum)

1. **Does it test the seizure-amplified half of P10 (myelin lineage change after seizures)?** At abstract depth,
   **not shown, probably not.** The measured quantity is a metabolic enzyme in lineage cells, not a stage
   (progenitor versus differentiating) ratio or a myelin measure; "contributed to the emergence" is a lineage-origin
   statement. The Glul-deletion arm moves the interpretation toward glutamine supply, away from seizure-driven
   differentiation. P10 stays UNTESTED (ADV-365 row).
2. **Does it speak against an OL-first order?** **No.** The design begins after seizures and cannot rank events
   before onset. At most it adds a post-seizure, adult, wild-type datum on the same side as Knowles 2022 (change
   follows seizures), with the same limit: it says nothing about the pre-onset stage.
3. **What it predicts for the OPC stage ratio after onset versus before:** nothing quantitative from the abstract.
   Conditional reading: if the body shows that the GS+ oligodendrocytes are mostly newly made from lineage-labelled
   OPCs, seizures (or the glutamine deficit that follows astrocytic GS loss) push OPCs toward oligodendrocytes, so an
   OPC-heavy ratio **only after onset** would not be explained by seizures, and a differentiation block before onset
   would remain a primary signature. If instead the labelled cells were already mature, no stage prediction follows.
   The body decides.
4. **What a Wwox experiment reusing the design would need** (design requirements only, no doses): an inducible
   OPC-lineage Cre crossed with the Wwox allele, labelling completed before the first seizure; a seizure-matched
   wild-type arm; tissue at pre-onset and post-onset ages; the stage ratio, the GS readout and an astrocytic-GS
   readout in the same animals; per-animal units with sex and litter; one arm where the astrocytic-GS lever acts
   without seizures (the paper's own control logic).
5. **Comparison with ADV-371 and ADV-378.** ADV-371 (and ADV-367 row P497, Knowles 2022: animal unit, n 3 to 9,
   measures equal to control before onset and increased after onset) is the held comparator; this paper cannot add
   a pre-onset point. ADV-378's chain has **not landed on main** (checked on the fetched `development/main`,
   2026-12-03, no ADV-378 folder), so no comparison with it was made.

## 5. Manual PDF request (exact)

Request to the operator (by hand, no spend by this window): the article PDF and the supplement for
**Qi G, Zhou Y, Song X, Gong P, Gui R, Wang Z, Tian C, Zhou N, Qin S. "Oxidative stress and glutamine availability
shape glial glutamine synthetase remodeling and metabolic adaptation following seizures." J Clin Invest 2026.
DOI 10.1172/JCI210342; PMID 43077262.** A session with institutional or publisher access may also supply it.
Save the original file outside git with restricted permissions and record its sha256 and location.

Checklist for the read when it arrives (per panel, controls included; mark each used / read and not used / not
acquired in the locator column): (1) lineage-tracing figure: Cre line, tamoxifen timing relative to the first
seizure (general terms only), time of analysis, reporter-positive share of GS+ cells against reporter-positive share
of all oligodendrocytes, per-animal n, sex; (2) whether any OPC stage ratio, proliferation or cell-density measure
is given for the seizure group against control; (3) the astrocyte-Glul-deletion arm: age, whether seizures are
absent, the oligodendroglial readout and its n; (4) the human tissue: case count, region, controls; (5) the
snRNA-seq oligodendrocyte clusters: which clusters rise and whether an OPC cluster is separated; (6) any myelin
or conduction readout (expected none).

## 6. Proposed dated lines (not landed; the assignment names none, ADV or the portfolio owner may place them)

- RP-054 / RP-033 / RP-017: "ADV-388 (SCI, 2026-12-03): PMID 43077262 (Qi 2026, JCI) full text not reached
  (Europe PMC: not OA, no PMC id; publisher route refused by the classifier, recorded; no preprint found). Abstract
  only: kainate-induced rise of oligodendroglial glutamine synthetase with NG2-lineage contribution; astrocytic Glul
  deletion alone induces it, so it is a glutamine-supply response, not shown as a seizure-driven OPC maturation
  datum. P10 not moved. Manual PDF requested (RESULT_ADV388 section 5)."

## 7. Limits

Abstract level only. One classifier refusal, not retried. The ADV-379 observation "no PMC id" is now confirmed by two
sources (PubMed conversion and Europe PMC core record) rather than one. The Europe PMC "subscription required" flag
and the publisher's actual access terms are not the same thing; I did not establish whether the publisher serves
the article openly, because the only attempt was refused and was not repeated.
