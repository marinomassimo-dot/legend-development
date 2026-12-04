#!/usr/bin/env python3
"""ADV-446: apply the repairs that follow the blind reading (BLIND_READER_REPORT.md) to the map. Each replacement must match exactly once."""
import sys

p = sys.argv[1]
s = open(p).read()


def rep(a, b):
    global s
    assert s.count(a) == 1, ("not unique or absent", a[:60], s.count(a))
    s = s.replace(a, b)


rep("Keys. **Depth:**", """Terms. **B1 to B7**: the seven briefs of section 1 (B7 is carried inside B3). **ADD**: the RNA decay-arm addendum (file named in section 1); **PUP**, **MYE**, **REP**, **INT**, **SLICE**, **RNA**: the pup, myelin, replacement, interference, slice and RNA briefs. **Decisions 3 and 4**: items 3 and 4 of the operator page of synthesis v2 (ADV-439): (3) which kind of laboratory to approach first (one that runs RNA splicing reporters, or one that measures protein amount and stability in cells), (4) where the floxed mouse line and one null line come from. **COI**: a conflict of interest shown by the record, here only "this group holds a published claim on the same question as the brief". **PQ1**: the first partner question of the joint plan (the null share of a litter). **METADATA**: title and authors only, no abstract read. **E1 / E2**: the two explanations of the predictions file (concentrated versus dispersed capability); they are not the brief explanations E1 to E3 of ADV-387/ADV-405. **A1 to A8**: absence sentences of section 4. **Wwox<tm1Mald>** etc.: MGI allele symbols. A "group" is the last author of a cited record with the affiliation printed on it; nothing is said of the present membership of any group.

Keys. **Depth:**""")
rep("| per-animal weight and glucose already collected; optic-nerve", "| per-animal weight and glucose (collected per animal in the pup brief design, ADV-422 item 2); optic-nerve")
rep("weight and glucose already in Repudi 2021 (held, EMBO Mol Med PMID 34747138 glucose plots per the brief's source list)", "weight and glucose are collected per animal in the pup brief design (ADV-422 item 2); the pup brief's source list cites glucose plots in the germline-null paper (PMID 34747138, held), not re-read today")
rep("(Hamburg: Santer, Kortuem; ABSTRACT; the record's MeSH list includes HEK293 and RNA stability) | patient fibroblasts, one missense allele (Q230P class); transcripts by quantitative PCR normal, protein absent by Western blot",
    "(Hamburg: Santer, Kortuem; ABSTRACT; the record's MeSH list includes HEK293 and RNA stability) | patient fibroblasts, one missense variant at Gln230 (the abstract does not print the substituting residue; the interference brief's source row S4 labels this allele Q230P); transcripts normal, protein absent (`receipts/abstract_quotes_20261204.md`)")
rep("| Q230P class: transcripts normal, protein absent in patient fibroblasts |", "| Gln230 variant (S4 labels it Q230P; see B1): transcripts normal, protein absent in patient fibroblasts |")
rep("fit: shows the programme's own allele class read at RNA and protein level.", "fit: a Gln230 SDR-domain missense variant read at RNA and protein level.")
rep("the group that holds the allele and colonies also published the neuron-targeted epilepsy and myelin claims (B3, B4) and the replacement claim (B5)", "the records name this group as source of the allele and colonies (2013 to 2021 records) and as author of the neuron-targeted epilepsy and myelin claims (B3, B4) and the replacement claim (B5)")
rep("| the group also holds the only catalogued floxed allele (below) |", "| the same group is named as source of the one catalogued floxed allele (next row) |")
rep("holds a competing line and competing claims on interneurons |", "named as source of a competing line; the 2019 record argues interneuron loss |")
rep("| holds the allele and the abundance claim |", "| named as source of the allele (MGI) and author of the abundance claim |")
rep("3 results, none a mini-gene; two are bacterial expression plasmids of WW domains 1 and 2 (plasmid ids 104235, 104236; depositors Sidhu and Sudol; record text \"Bacterial expression of WW domain\")", "3 results, none a mini-gene: two bacterial expression plasmids of WWOX WW domains 1 and 2 (plasmid ids 104235, 104236; depositors Sidhu and Sudol) and one KIBRA WW-domain plasmid (104229); words in `receipts/page_words_20261204.md`")
rep("| IMSR gene-level: GPT:T026095 and GPT:T035455, state sperm | listed as sperm only |", "| IMSR gene-level: GPT:T026095 and GPT:T035455, state sperm; the link of GPT:T026095 to Wwox<em2Gpt> rests on an MGI synonym only (ADV-393 section 2; not resolved) | listed as sperm only |")
rep("(last author Nguyen; held in ADD A9) | knock-in mouse of a nonsense allele in another gene; NMD factor deletion and agents did not raise the transcript in brain", "(last author Nguyen; cited in ADD section A9, which is the source of the next clause; title read today) | knock-in mouse of a nonsense allele in another gene (progranulin); per ADD A9, none of eight agents and an NMD-factor deletion raised the transcript in brain")
rep("### Summary of who recurs (counts are rows above, not laboratories' capacity)", "### Summary of who recurs in the cited records (not a ranking and not a statement of capacity)")
rep("| **MET with a limit:** the Aqeilan or Aldaz groups appear in B2, B3, B5, B6 (4 of 6), and are absent in B1 and B4 |", "| **MET:** the Aqeilan or Aldaz groups appear among the Wwox-specific leads of B2, B3, B4 (Wwox side only), B5 and B6: 5 of 6; counting only briefs where such a group is the single closest lead overall (B4's closest is a generic group): 4 of 6; absent from B1 |")
rep("| **MET** (most is four) |", "| **MISSED:** B6 names six groups (Koenig and Mandel, Santer and Kortuem, Aldaz, Chang NS, Chen ST, Aqeilan); B3 names five. The ceiling of five does not hold |")
rep("**PARTLY MET:** two groups (Koenig and Bedford WW1 peptide assay; Santer and Kortuem fibroblast and MeSH-HEK293 work) plus Steinberg organoids; neither is a co-expression design", "**PARTLY MET:** two groups (Koenig, Bedford and Aldaz WW1 peptide-interaction result in Mallaret 2014; Santer and Kortuem patient-fibroblast work with a HEK293 MeSH tag) plus the Aqeilan organoids; none is a co-expression design (abstract sentences in `receipts/abstract_quotes_20261204.md`)")

i = s.index("## 7. Validation rule")
s = s[:i] + """## 7. Validation rule (research decision only)

- **Decisions named** (items 3 and 4 of the operator page of synthesis v2): decision 3, which kind of laboratory to approach first (RNA splicing reporters, brief B1, or protein amount and stability in cells, brief B6; both are cell work with no animals); decision 4, where the floxed mouse line and one null line come from (needed first by B2, B3 and B5; B4 uses wild-type pups only). The map answers neither; it offers the types and sources below with the facts the record shows about each, so the operator can choose without asking what to look for.
- **Offer for decision 3 (types, with what the record shows):**
  - *Human-genetics or RNA-processing laboratory with cell-line splicing and decay assays* (B1). Record: no WWOX splicing reporter paper found (A1); the nearest WWOX transcript-level records are from groups that do not hold a mouse line (Davids 2019; Johannsen 2018); no COI shown.
  - *Protein-biochemistry laboratory with WWOX variant-protein work* (B6). Record: nearest are the Mallaret 2014 WW1 result, the P47T mouse and the Y33R construct; COI shown: the groups that authored the P47T and dominant-negative claims.
  - Not decidable from the map: which of the two to approach first. The record shows only the difference above (COI and what is already done); the choice is the operator's.
- **Offer for decision 4 (sources, with what the record shows):**
  - *Repository-listed floxed allele* (JAX 028057, cryorecovery; a different allele from the platform's, so a bridging arm is needed; ADV-393). The same JAX page text (ADV-393 section 2) describes making a null by crossing this stock with a germline Cre (EIIA-Cre, JAX 003724): the null-line route from a catalogue, with the null share of the cross as PQ1.
  - *Laboratory colony of an allele's originating group* (platform allele and null lines: no strain in MGI or IMSR; Wwox<tm2Ria>, <tm1Ria>, <tm1.1Lhsu>, <tm2.1Lhsu>, <em1Mald> all 0 strains available). Record: COI shown for the Aqeilan group on B2 to B5 and for the Hsu group on the seizure-mechanism claim.
  - *Commercial sperm or ES-cell stocks* (GemPharmatech floxed and null sperm; SMOC null sperm; MMRRC/KOMP and TIGM ES cells): listed, uncharacterized for these questions; no live mouse listed.
  - Brief types B2, B3, B5 also need a mouse-neurophysiology or neurodevelopment laboratory able to run the line; the map names the records of the groups that have done it (Toronto slice platform; Aqeilan, Hsu and Aldaz pup work) and no other group.
- **Minimum useful result:** the operator can state, for each of the two decisions, which type or source he takes first and why, from the facts in the offer; and a blind reader can trace each map row to a cited record.
- **GO action:** record the chosen types and sources by a dated line in the portfolio rows RP-040, RP-041 and RP-015 (done by ADV or the owner of those rows, not here).
- **NO-GO consequence:** the briefs go out without a stated laboratory type or line source; decisions 3 and 4 stay open; nothing else is lost.
- **Inconclusive use:** if a reader finds a row that is a recommendation, an availability claim or untraceable, repair it and re-read; the repository table stands on its own.
"""
open(p, "w").write(s)
print("ok")
