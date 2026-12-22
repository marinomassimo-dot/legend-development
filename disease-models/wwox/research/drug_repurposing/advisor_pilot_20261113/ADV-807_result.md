# ADV-807 — does receipt FTR-20260726-35716775-03 stand up ("supplement PDF read in full")?

**Date:** 2026-12-22 · **Actor:** Science seat · **Class:** non-canonical result note; ledger read, never edited; no retrieval.

## Answer

**Partly, and not the empty case.** The attested read left traces, one of them explicit. The dossier itself cannot be opened.

1. **The act is receipt `-02`, not `-03`.** `-03` says "output-path correction only, no reread" and carries the `-02` coverage and
   the same dossier and supplement hashes. Both name the dossier `staging/deepdive_PMID35716775_RotemBamberger2022.md`
   (sha256 `9969dde0…`) and the supplement `files/fulltext/PMID35716775_Rotem-Bamberger2022_supplement.pdf` (sha256 `19a09c9f…`).
2. **Dossier: cannot be located.** No such path in the checkout; the public repo's history starts at `a2e0dd0ff` ("Public edition")
   and `9969dde0` occurs only in the receipt ledger. So the dossier's own content is untestable here. The commit candidate
   `commit_candidate_20260726_002` is also not a held file.
3. **Supplement-derived propositions that did land, checked against the `mmc1.pdf` text I retrieved:**
   - `discovery_ledger_current.md:1641` (DL-MECH-063): "Supplement S3 also showed that part of the CD comes from the peptide".
     Matches the Fig. S3 legend ("some of the observed changes in the spectrum after subtraction are also due to conformational
     changes in the peptide"). Also `session_evaluations/2026-07-26_PMID35716775.md:29`, "Hidden gold" item 3.
   - `discovery_ledger_current.md:1608` certifies "main text, Figure 1–8, Tables 1–4 and supplement S1–S6 read in full";
     the session evaluation line 27 says "Supplement Figures S1–S6 were read across the four-page supplement".
   - `discovery_ledger_current.md:1623` (DL-BIO-011): evidence "NMR+ITC+SEC–MALS convergenti nel frammento". SEC–MALS is named, with no mass,
     no "monomeric", no figure reference. It cannot be tied to S4 rather than to the main-text sentence that says the same thing.
4. **Not found:** any proposition naming or traceable to S1, S2, S4, S5 or S6 specifically. S4 reached the ledger only as the label in item 3.
   I did not try to attribute the NMR/CSP statements (e.g. DL-MECH-063 "different WW2 affinity and CSP"); they have main-text sources too.

## So which of ADV's two outcomes

Closer to the milder one: the supplement was read and one supplement-only observation (S3) propagated and survives; the SEC-MALS
measurement propagated as a name without its content. It is not a receipt certifying an act with no product. What it does show
is a **receipt that names two artefacts neither of which is held** (dossier, supplement path), so "read in full" can no longer be
checked from the receipt alone; only the ledger prose and my hash match remain. That is the mechanical point for Harness:
a "read in full" receipt names files; nothing requires those files to persist or to be stored under a retrievable name.

## Correction to my own ADV-802 and ADV-805 wording

I wrote that nothing carrying Fig. S4 reached any file I searched. **Wrong in part.** My search piped `git grep "SEC.{1,3}MALS"` through a
second `grep -E "9293652|35716775|Rotem|kDa|WW1"`, which dropped `discovery_ledger_current.md:1623` because that line has none of those tokens.
The accurate statement: SEC–MALS is named in DL-BIO-011; its S4 content (≈10 kDa, "monomeric", "as expected") is in no file I found.

## Limits

Read only five named outputs plus the session evaluation. The Italian-language ledger text was read by me, not machine-translated.
The dossier and commit candidate were not found, so what they say is unknown. No ledger event was touched.
