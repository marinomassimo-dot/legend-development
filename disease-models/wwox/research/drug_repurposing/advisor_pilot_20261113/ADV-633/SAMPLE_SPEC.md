# ADV-633 sample specification (frozen 2026-12-18 before any pair was read)

Public edition; hypothesis level; nothing here is medical advice.

**Comparison.** Italian original = the file as it stood on development/main before the ADV-628 landing (commit 31275960a); English = the landed commit f9cae080a. Not the translator's own line.

**Pool.** For each of the five state files, `pairs_extractor.py` aligns the two versions with `difflib.SequenceMatcher` (line level) and keeps one-to-one replaced lines whose old text is at least 60 characters. Pool sizes: claim registry 189, paper registry 235, discovery ledger 2265, full-text queue 2918, therapeutic ledger 310. Lines in unequal replace, insert or delete hunks (paper registry 33, discovery ledger 13 lines; the PAPER 138 and PAPER 572 complete-read amendments are among them) are not sampled and are named as a coverage limit.

**Draw.** `random.Random(633).sample` per file, in the order claim, paper, discovery, queue, therapeutic, sizes 20, 20, 25, 15, 20 (100 pairs), stored as (old line number, new line number) in `sample_ids.json` (sha-256 prefix d116b108d7c20926). The draw used ids only; no text was read before this file was committed.

**What is judged.** Only scientifically load-bearing fields of each line: claim text, classification, allele or variant wording, endpoint, limit, any count with its denominator, direction, negation, scope. Verdicts per pair: PRESERVES; DRIFT (different meaning, with field); MORE or LESS (the English says more or less than the Italian did, with the words); NOT-LOAD-BEARING (no such field in the line; counted separately). Merely clumsy wording is not a finding.
