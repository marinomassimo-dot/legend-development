# ADV-366 predictions, fixed before any verification value (SCI, 2026-12-02)

Not medical advice. No dose, regimen or exposure figure anywhere. Selection made from the dated notes in
`research_portfolio.tsv` (rows RP-015, RP-024, RP-055 to RP-059), the pilot case A result and the
`roadmap_current.md` clauses. Disclosure: before choosing I had also read the case A result lines on Ldh/ORCS and the
ADV-362 header and section 2 table, because I needed the statistic's definition to brief a recompute; the other packages'
arguments were not read before this file was fixed.

## Choice rule
1. A sentence a successor will copy into a decision: it sits in a portfolio row, a SCI_CODEX mandate or a roadmap clause (more downstream readers first; the RP-015 note is read by RP-057/058/059 and the lever table, a mandate row by SCI_CODEX).
2. Prefer sentences whose truth is a number, a residue range, a figure panel, an identifier or an absence ("never", "none"), because that is where first drafts failed in ADV-346/347.
3. At least one from each of ADV-359, 360, 362, 363, and the Ldh claim.
4. Not chosen: model-level judgements ("may differ per molecule") and anything that needs the outside-git report, except S14.

## The 14 sentences, blind reader, prior P(anything other than REPRODUCED)
| S | Origin | Sentence (short) | Reader | Prior | A (sentence right) / B (overstates) | Predicted observable | Counterexample |
|---|---|---|---|---|---|---|---|
| S1 | ADV-359, RP-015/058 | Gln230 helix packs WWOX 388-407 (exon 9; Phe229, Leu234, Phe237 contacts); Gly137 does not | D2 (AlphaFold model, UniProt, plain request) | 0.45 | A: contacts at 4.5 A. B: depends on cutoff or on low pLDDT at the C-terminus | the three residues within 4.5 A of 388-407; Gly137 none | contacts only below 5 A, or Gly137 also touches |
| S2 | ADV-363 | The two GSK-3beta motifs of PMID 22193544 are at WWOX 187-191 and within 388-407 | SCI | 0.30 | A: the paper prints them. B: the numbers are the note's own mapping | paper states residues | paper gives other numbers |
| S3 | ADV-358/363 | PMID 29808465 holds one Q230P abundance endpoint, soluble lysate only | D1 | 0.30 | A: methods say so. B: an insoluble fraction is also shown | one Western | an insoluble lane exists |
| S4 | ADV-363 | PMID 21476439 is the one WWOX enzymology, lost activity on every purification, no NADP preference | D1 | 0.50 | A: text says it. B: "every" overstated | crude extract only | a purification succeeded |
| S5 | ADV-363 | PMID 41124647 never manipulates LAMP2A | D1 | 0.25 | A: absence holds. B: LAMP2A knockdown in a supplement | no manipulation | LAMP2A siRNA found |
| S6 | ADV-360/355 | PMID 34634460: P13 to P17 slices, bursts NMDAR and gap-junction dependent, d-APV alone abolishes them, 5 slices from 3 animals | D1 (extract first) | 0.45 | A: as written. B: age or n differs | printed values | n or age differs |
| S7 | RP-059 | No subunit-resolved pharmacology (GluN2A versus GluN2B) of Wwox-deficient bursts exists | D1 (search) | 0.25 | A: none. B: an ifenprodil or NVP arm exists | none found | an arm exists |
| S8 | RP-055 | Tyr33 phosphorylation data have opposite sign: cell co-IP inference (2004) versus in-vitro affinity decrease (2020) | D1 | 0.50 | A: both papers say so. B: residue or direction differs | two papers | signs agree |
| S9 | RP-057 | ALDH2*2 with a structural corrector and G6PD with a structural-site activator each raised abundance AND restored measured activity in the same protein | D1 | 0.45 | A: both. B: abundance not measured in one | primary papers | one lacks the abundance readout |
| S10 | ADV-362 | Held GSE156243 KO signature S1: T = +0.036 on the HepG2 axis and +0.005 on Tahoe; all four primary |T| < 0.10 | D2 recompute | 0.20 | A: a third derivation agrees within 0.01. B: universe or percentile choices move T | within 0.01 | differs by more than 0.02 |
| S11 | ADV-362 | GSE156243 is hESC line WiBR3 cerebral organoids, not iPSC | SCI (GEO) | 0.10 | A: GEO says WiBR3. B: otherwise | GEO record | iPSC |
| S12 | ADV-357 | PMID 42909904 Fig 5E shows three genotypes and no Ldh-alone or Wwox-intact Ldh arm | SCI (PMC legend) | 0.15 | A: legend says so. B: a fourth arm elsewhere | legend text | an Ldh-alone arm exists |
| S13 | ADV-357 | The row's "ORCS rows not extracted" blocker is stale: HE extracted BioGRID ORCS on 2026-11-17 and no screen is in a Wwox-deficient background | SCI (repo file, BioGRID by plain request) | 0.25 | A: file says so. B: partial | file contents | partial extraction |
| S14 | ADV-359, roadmap clause 4 | The external report MDT_19 names a GSK-3beta element that is not the one PMID 22193544 maps | SCI (report vs paper, report first) | 0.30 | A: report names other residues. B: report matches the paper | report text vs paper | report matches |

Expected: about 4 of 14 will not be REPRODUCED (ADV-346/347 base rate about half; lowered because the sentences are narrow).
