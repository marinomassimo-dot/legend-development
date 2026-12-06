context_policy: SOURCE_FIRST

# Reading notes, P318: Tsuruwaka, Konishi, Shimada 2015, PeerJ 3:e727 (PMID 25649963, PMC4312067)

Hypothesis level; nothing here is medical advice. Public edition: no individual-level data.
Producer delegate (sonnet, medium requested), ADV-566 triage, 2026-12-06. Re-read reason: `inadequate_prior_coverage`; prior receipt `FTR-20261029-25649963-01`.

Disclosure on the context. `fulltext_receipts.py status --pmid 25649963` is allowed before the source and I ran it; its output carries the earlier receipts' `evidence_basis` text, so I saw prior readers' conclusions before opening the XML. I did not let them set what I looked for (I read the XML and all four images first, and the observations below come from the article), but a reader cannot prove it did not anchor. The registry, claim registry, working model, ledger and open-questions map were not opened before the transition line.

Sources read: JATS XML `files/fulltext/PMID25649963_Tsuruwaka2015_PMC.xml` (SHA-256 6988f5167e213d7b6b48372699cd672db740914c388bde38c63a5b2c2b8d8146); figures `files/fulltext/PMID25649963_assets/peerj-03-727-g001..g004.jpg`, all four opened as images.

| Image | SHA-256 |
|---|---|
| g001.jpg (Fig 1) | 493dcd7cd8a43f30e2a8a1386a0a4d620ec87066d68501920e1ad9038bd6fbbd |
| g002.jpg (Fig 2) | 9e3503b093db43b960f0b71937ec6e13bac4041b11ce2c8d901756bc9edf5c4a |
| g003.jpg (Fig 3) | 425d109649fbc881b95a1a29084df4fa6f9f5a6ac3419a8ef2fc08a77222a686 |
| g004.jpg (Fig 4) | e315dc45cd8d0de92c0d890bb0643c327290ce637c42ffc94e166c6e57c41262 |

## A. First pass (source only)

### A1. Coverage map

| Section | State | Note |
|---|---|---|
| Abstract | read | |
| Introduction | read | one paragraph |
| Methods | read | Materials, RNA, PCR/cloning, MO/siRNA, microinjection, Ca imaging, DIG tailing, ISH |
| Results | read | four subsections |
| Figures | read | 4 of 4 inspected as images |
| Tables | not_present | JATS has no `table-wrap` |
| Discussion | read | plus Conclusion |
| Limitations | not_present | no such section; the authors' own caveats are in the Discussion (below) |
| References | read | 24 entries enumerated and read as entries; none opened; JATS carries no PMID element on them |
| Supplementary | not_present | no `supplementary-material` element in the XML; an earlier route recorded the PMC supplementary listing as images only |

### A2. What the paper does (labels on every number)

Species and stage: zebrafish (Danio rerio) embryos from a pet-store wild-type stock, injected at the single-cell stage; read at prim-5 (24 hpf), prim-15 (30 hpf), prim-25 (36 hpf), long-pec (48 hpf).

Design. wwox knockdown by (i) a translation-blocking MO, 3 nL at 1 mM, 3'-fluorescein, plus a 5-mismatch control MO and a "standard" control MO; (ii) a siRNA aimed at the N-terminal WW-domain sequence (3 nL at 50 uM). Rescue: co-injection of a "target gene RNA (ADH domain)" that "does not bind MO or siRNA". Readouts: edema (images, penetrance), eye diameter and body length (Fig 2E), RT-PCR (Fig 1B), fluorescence ISH (Fig 3), yellow-cameleon YC2.12 FRET ratio images (Fig 4).

Numbers carried:

| Number | Source (panel / row) | Unit and sample |
|---|---|---|
| 72% amino-acid identity | Results text; Fig 1A | protein, human AF187014 vs zebrafish BC044560 |
| WW 18-47 and 59-87, NLS 50-55, ADH 121-330, Tyr33 | Fig 1A legend and image | human numbering; human 414 aa, zebrafish 412 aa at the alignment ends |
| wwox/beta-actin about 0.87 (4-cell), 0.5 (1k-cell), 0.49 (Shield), 0.70 (90%-epiboly), 0.72 (9-somite), 0.58 (25-somite), 0.68 (Prim-5), 0.53 (Prim-25), 0.44 (long-pec) | Fig 1B bar chart (by eye) | unitless band-intensity ratio; whole embryos; "experiments repeated six times" (Methods), mean +- SEM |
| 56% and 62% edema penetrance | Results text only (no panel) | MO and siRNA, 48 hpf; denominator not stated |
| 2460 / 2590 / 770 | Methods, Microinjection | eggs injected (MO / siRNA / rescue), not embryos scored |
| body length about 3.4 (WT), 3.45 (control), 3.0 (phenotype), 3.35 (rescue) | Fig 2E left (by eye, +-0.1) | mm; long-pec embryos |
| eye diameter about 270 (WT), 265 (control), 205 (phenotype), 280 (rescue) | Fig 2E right (by eye, +-10) | micrometres, longest eyeball diameter |
| n = 30 in three independent experiments | Fig 2 legend; Methods | embryos; per experiment or in total is not stated |
| p < 0.01, Student's t-test | Methods | ** brackets WT vs phenotype and phenotype vs rescue only |
| Ca2+ "maximal at the boundary between the edema and yolk" | Fig 4B; Results text | one embryo per condition, 30 hpf; no number |

### A3. Figure-by-figure inspection

Fig 1 (g001). A: two-line species alignment, WW domains (two red boxes), NLS (yellow bar under the first WW region), ADH (blue box, from line 2 to about residue 330), asterisk at Tyr33. B: gel (wwox 1419 bp, No-RT lane empty, beta-actin 463 bp) over a bar chart with SEM bars, nine stages. Text and panel agree that wwox is detected at all stages. Observation: the bar chart falls from 4-cell (about 0.87, which is a maternal-stage value) to long-pec (about 0.44); the 1k-cell lane looks faintest on the gel but its bar is about 0.5, equal to Shield; the text does not discuss the pattern.

Fig 2 (g002). A: three embryos (i) wild type, (ii) 5-mismatch control MO, (iii) wwox MO with a red arrow on the pericardial edema; the lower fluorescence image shows green in all three, the uninjected wild type (i) included (autofluorescence or uptake is not discussed). B: one siRNA embryo with edema, bright-field only. C: rescued MO embryo, bright-field and fluorescence. D: rescued siRNA embryo, bright-field only. E: two bar charts, WT, Control, Phenotype, Rescue; Phenotype lowest in both; the eye-size Phenotype bar has a long error bar. Panels A-D are single embryos with no count or percentage. Panel E carries no reagent label, so MO versus siRNA versus pooled is not shown. Rescue is quantified only through morphometry in E, not through edema rate; edema rate under rescue is not given anywhere. Text and panel agree on direction (smaller eyes and body, restored by rescue). Whether "Phenotype" means all injected embryos or only edema-bearing ones is not stated.

Fig 3 (g003). A: heart (arrow, ventricle region) and tail (arrowheads, "putative digestive organs") at long-pec. B: tissue section with right eye, left eye, atrium, ventricle labelled and arrowheads near the eyes ("optic nerves"). C: whole embryos at prim-5 and prim-25 with arrows at the "putative ventricle". All fluorescence ISH. No sense-probe or no-probe panel, no knockdown comparison, no quantification. The text says sections were also analysed by "immunocytochemical staining"; no antibody method is in the Methods (except the anti-DIG Fab used for the ISH read-out) and no panel shows one. The pectoral tail panel's arrowheads sit along the trunk, which the text calls digestive organs; I could not confirm that identity from the image.

Fig 4 (g004). Wild type (A) and knockdown (B), one embryo each, bright-field above and colour-coded FRET ratio below, H-to-L colour bar without numbers. B is labelled for edema, heart, common cardinal vein, supraintestinal artery, dorsal aorta and posterior cardinal vein, pronephric duct, yolk. The whitest signal in B is at the edema-yolk border (agrees with the text), and the whole B embryo, yolk included, is warmer than A, which the text does not mention. No n, no scale, no statistic, no control-siRNA embryo, no rescue embryo. The "rates" in the text cannot come from a still ratio image.

### A4. Text versus panel

| Statement | Panel | Result |
|---|---|---|
| wwox expressed at every stage (Fig 1B) | Fig 1B | agrees; pattern not discussed |
| rescue in MO and siRNA embryos (Figs 2C, 2D) | 2C, 2D images | agrees by image; no quantification for the siRNA rescue is identified |
| smaller eyes and body, restored (Fig 2E) | 2E | agrees |
| ICC staining of sections | Fig 3 | no panel and no method: unsupported by this deposit |
| Ca2+ maximal at edema-yolk boundary (Fig 4) | 4B | agrees; the whole-embryo shift is not described |
| "relatively high rates" of Ca2+ dynamics | Fig 4 | a still image cannot give a rate |
| the standard control MO "was used as a positive control" | Fig 2A (ii) shows the mismatch control only | mislabel; no outcome of the standard MO is shown |
| rescue mRNA dose and identity | Methods "0.5 ng/mL" (as printed), "ADH domain" three times; Results "wwox mRNA" | Methods consistently say ADH domain; the Results wording is shorter; no sentence says full-length was used |

### A5. Limitations

Stated by the authors: the zebrafish edema may or may not reflect a carcinogenic process ("further studies are required"); the knockdown "could have pointed a non-cell-autonomous phenotype"; Ca2+ imaging is impossible after 33 hpf because of pigment.

Seen by the reader (not stated by the authors): no second non-overlapping MO and no p53-MO control; no protein-level check of knockdown or of the rescue protein (the YFP mentioned for mRNA-injected embryos is the YC2.12 reporter); the rescue construct is a fragment, so reagent resistance and domain identity cannot be separated, and there is no full-length arm and no dose; rescue penetrance is not given; denominators of 56% and 62% unstated; n = 30 ambiguity; no per-reagent breakdown in Fig 2E; a multiple-group comparison by t-test; no reagent-matched control in the Ca2+ imaging (wild type only, siRNA only); one embryo per condition for Ca2+; calcium measured after the edema (downstream of circulation failure, which the authors partly acknowledge); the only CNS-adjacent item is weak optic-nerve ISH signal; the abstract's "similarities to conditions observed in human breast cancer" against the Discussion's closing caveat; the Methods call the standard control MO a positive control; the rescue mRNA concentration is printed as ng/mL; the reference list shows an identifier error (Ludes-Meyers 2009 and Salah 2013 carry `e727`, this paper's own article number, in the printed citation).

FIRST-PASS OBSERVATIONS COMPLETE -> PRIOR KNOWLEDGE ADMITTED FOR COMPARISON

Admitted next: `registry_records.py get --pmid 25649963 --hops 1` (CORPUS P318, LIT-0318, DL-MECH-021, DL-METH-114, DL-MECH-020 by link); then by grep on content, `open_questions_map.tsv`, `cards/`, and the files those records cite.

## B. What LEGEND held (after the line)

- CORPUS P318: placeholder plus an IT6 note (2026-10-29): rescue RNA is the ADH-domain region "stated three times", Results say "wwox mRNA", prevented by co-injection, non-neural.
- DL-MECH-021 (open, belief lowered 2026-09-21 from medio to basso): says the rescue is "one unquantified sentence" and that penetrance is not reported for rescue; reads the Ca2+ result as an adjective; counts 2460/2590/770 as eggs; keeps the platform idea.
- DL-METH-114 (2026-10-03): ranks eye diameter about 265 to 205 to 270 micrometres as a rescue readout; Fig 4 rejected as a readout.
- `recovery_contrasts_it13_p3b.tsv` row RC5 (25649963): "NOT USABLE for a human neural readout; construct identity unresolved"; "relayed from IT6 function reference", the IT13 README states it was not re-read.
- Card `C02_splice_aso`: names the paper only as a morpholino knockdown that is not a splice-switching correction arm.

## C. What the paper changes

Method: I took the open-question rows by content (grep for zebrafish, morpholino, ADH, SDR, domain-sufficiency, truncation, edema, calcium, cameleon, rescue, full-length) in `open_questions_map.tsv` (237 data rows), and the 62 card files (grep by PMID and author; one hit, C02).

1. **Open-question rows.** No row in the map names this paper or asks about a domain-sufficiency, truncated-rescue or zebrafish-Ca2+ question. The rows that touch the neighbouring ground are: WO-01 (restoration after phenotype onset, the window-by-endpoint question), WO-03 (missense protein rescue, Q230P), RS-R6 (any suppressor or rescue of a Wwox-null phenotype in fly, zebrafish, mouse or organoid), RS-NP3B1 (compound arm with Ca2+ or MEA readout in human WWOX-deficient organoid), WO-24 (T-type calcium, Wwox neurons). The paper shifts none of them:
   - WO-01 and the RC5 row: the paper adds a rescue timing fact that is already in CORPUS P318 (co-injection at the one-cell stage with the MO or siRNA, so prevention, not rescue after onset). My reading confirms it and adds that no post-onset arm exists and that the rescue is shown for eye size and body length by one bar group of unstated reagent, and for edema by single images in 2C and 2D. Prevention, a non-neural endpoint, in a knockdown: no window evidence.
   - RS-R6: the paper's rescue is the re-supply of wwox sequence, not a second-gene suppressor; the row's bounded null (the 2026-11-06 search used the abstract) is consistent with it. Nothing to change.
   - RS-NP3B1, WO-24: the Ca2+ readout is one still ratio image after the edema, no compound; it does not answer a compound-arm or T-type question.
   - WO-03: the rescuing species is a fragment lacking the WW domains and NLS (Fig 1A coordinates); it says nothing about a missense-bearing full-length protein.
2. **RC5 row ("construct identity unresolved").** This reading narrows it: the Methods name the ADH-domain region in three separate places (cDNA cloning, mRNA vector, MO/siRNA co-injection) and no sentence anywhere says full-length was used; the Results' "wwox mRNA" is the short form. The remaining open points are the start codon/tag of the fragment and the lack of any protein-level check; the row's text "relayed, not re-read" can now cite this read. That is an edit to a held TSV (not done here).
3. **DL-MECH-021 text.** Two statements in its 2026-09-21 update do not survive this article, both already corrected by the 2026-10-03 reading but not in the lead itself: "the rescue is one unquantified sentence" (Fig 2E quantifies eye size and body length with ** brackets) and "penetrance is reported for knockdown and not for rescue" (still true). It also says Ca2+ was measured "only in siRNA embryos": confirmed (Results and Methods). Two additions from this read: Fig 2E does not label reagent, so which reagent the quantified rescue refers to is not shown; and Fig 2A's fluorescence panel shows green in the uninjected wild-type embryo, so the fluorescein channel cannot be used to identify injected embryos without an explanation. Belief stays low.
4. **DL-METH-114 numbers.** Its eye-size values (about 265, 205, 270) are within my by-eye range (270, 265, 205, 280) given a +-10 micrometre reading; the body-length value in the earlier receipt text ("about 3.2 mm rescued") is lower than my by-eye 3.35; both are eye reads of a bar chart and should be cited with that caveat; the 2026-10-03 manifest gave control about 255, mine 265.
5. **Cards.** Card C02 cites the paper only as "a morpholino knockdown, not a splice-switching correction arm": correct (translation-blocking MO, no splice target). No other card cites it. Nothing changes.
6. **Net answer.** Nothing changes for any open row or card. The read corrects wording in two held records (the RC5 "construct identity" cell can be narrowed; DL-MECH-021 can note the missing reagent label in Fig 2E and the fluorescence in the wild-type panel) and adds three items nobody had recorded: the Results cite "immunocytochemical staining" of sections that neither the Methods nor any figure contains; Fig 1B shows wwox/beta-actin falling from about 0.87 at 4-cell to about 0.44 at long-pec; the printed references for Ludes-Meyers 2009 and Salah 2013 carry this paper's own article number `e727` (a citation-record defect in the deposit, relevant only if someone follows those references automatically).

## D. Staged files (this folder)

`spec.json` (hand-edited after generation: field_density query and the manifest `receipt` value), `PMID25649963.json` (scaffolded manifest, schema 2, 30 locators, dependency block and acquisition recipes added), `FTR-20261206-25649963-01.json` (staged receipt), `PAPER_RECORD_P318_PROPOSED.md`, `build_spec.py` and `finish_manifest.py` (helpers), `scratch_ws/` (scratch validation workspace; delete).
