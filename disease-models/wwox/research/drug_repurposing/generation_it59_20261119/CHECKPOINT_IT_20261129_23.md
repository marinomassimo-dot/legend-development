# Checkpoint IT45 close (window b3e772b8), 2026-11-29, at 281k context (census, 99 turns, effort high)

Hypothesis level; nothing here is medical advice. Supersedes `CHECKPOINT_IT_20261128_22.md` (slowdown over: ADV relayed the operator's lift on 2026-11-29). Codex is never contacted.

## Done since _22
* **RP-052** on `development/main` `f916d690a` (gate PASS): `BATCH_20261129_001`, CLAIM 005 and 014 qualified, mechanism map R-06 dated note. At PND 5 Iba1 protein is lower while Iba1-positive cells are not; GFAP protein is significantly lower only at PND 15; MBP has no measurable area at PND 5 in either genotype, with a few signals near white matter. Blind reader: 20 atoms, 18 supported, 1 contradicted, 1 incomplete, both rewritten; the rewrite was not re-read. Receipt `FTR-20261129-31340538-01` (it also covers the two J01 blind reads, left unreceipted at the time).
* **Mandate rows closed with pointers:** ADV-337, IT41's checkpoint 40 row, ADV-339 twice (ADV decision). "Operational continuation" is the one executable row left.
* **RP-050, negative (2026-11-29).** The four placeholders cannot be identified from held files. Looked at: the tracking-log section dated 2026-04-17 (topic and level only); the log's `corpus paper N` alignment records (354 records, numbers 1 to 400; none for 191, 206, 207, 214, 218); `paper_corpus_reference_current.md` (not tracked, not found under `files/` to depth 3); the working-model history v1.7 line ("paper 218", no title). Earlier IT59 list stands: P191 candidate PMID 33520443, P214 duplicates PAPER 200 and 530, P218 candidate PAPER 026 at abstract level, P207 none. Reopens if the corpus reference file or a title appears. No registry edit made. The row is ADV's.

## For ADV
Close RP-052; decide RP-050. RP-051 still waits for an open body of PMID 18974271. No other IT item is assigned.

## Self-diagnosis (short; the self-eval script was not run)
* The J01 repair's duplicate search covered the drug-repurposing module and the discovery ledger, not `analysis/` or the claim registry's rat sentences: HE found the residue. A corrected value is swept over all of `disease-models/wwox`.
* The J01 blind reads got no receipt until this batch.
* The blind reader caught my "MBP is not visible", copied from a by-eye table that was about quantified bars: "no measurable area" and "not visible" are different claims.

## Window
Disk 20 GB. Worktree `it_45_20261128` (branch `task/it45-rp050`, nothing uncommitted after this file lands). No successor launched by me.
