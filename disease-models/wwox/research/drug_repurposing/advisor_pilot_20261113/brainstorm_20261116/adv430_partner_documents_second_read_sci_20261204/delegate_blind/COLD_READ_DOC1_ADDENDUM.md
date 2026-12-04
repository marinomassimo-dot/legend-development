# Cold read, DOC 1: Addendum 1 (endogenous c.410G>A allele and a decay arm)

Reader role: bench scientist (RNA, cell culture), holding only the addendum and the brief. Hypothesis-level document; no dose or amount is discussed here.

**BLOCKING defects: 2** (B1, B2). WORDING: 9. LEFT-TO-LAB: 6.

Files held: ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM.md (A0 to A10) and COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md (sections 0 to 15). Not held, cited by the addendum: `pair_a_sites_in_refseq.py`, `isoform_exon_overlap.py`, the programme's note of 2026-09-22, the Ensembl "check" list of 12 transcripts, the blind-reading folder. The addendum says these are not needed to run the experiment; they are needed to verify its sequence claims (see section b).

---

## (a) Cold read

### Day one
1. Read brief section 2 (pair A: A_F c.330-353 exon 4, A_R c.536-557 exon 6; normal 228, skipped 121, c.412 226, c.427 211, c.468 170, intron-4 acceptors 294 to 455). Order pair A with one fluorescently labelled primer for capillary fragment analysis. This is fully specified.
2. Pick the neural line (addendum names SH-SY5Y, CVCL_0019) and write down line, culture state, passage, date before anything is run (A2).
3. Run Gate 0 on the parent: three independent preparations, pair A, a no-RT lane per preparation, check the 228 product is a counted product (brief 15.1 item 2) and that the no-RT lane is clean. This can be done with nothing but the two documents.
4. In parallel, build the two standard series of control 4 in parent cDNA (228 vs 226; 228 vs 121 at 0.05/0.10/0.25/0.50/0.90) and begin fixing L.
5. Start the long-lead items: guide design and delivery for c.410G>A and, optionally, c.516+1G>A (the addendum gives no guide and says feasibility is UNCONFIRMED); choose the NMD-sensitive transcript and at least two NMD-insensitive references with a published basis; choose and validate the two NMD-disabling routes (translation block; core NMD factor depletion or inhibition).

### What I could NOT do for want of information
- **Design the level amplicon.** A1 item 2: "Design of this amplicon follows the rules of brief sections 13 and 15 for ordering (the laboratory designs and checks it; nothing is specified here)." Brief section 13 is about vector-anchored minigene primers on rat Ins2 and section 15.4 about attB-tailed Gateway insert primers; neither contains a rule for an endogenous qPCR/dPCR amplicon. I do not know what "rules" are meant, and I am not told which exons of 6 to 8 are absent from the short transcript beyond "present in 4 of the 12 transcripts that the check lists", a list I do not hold. I would have to pull Ensembl myself. (Defect W2.)
- **Form L at the stage the order of work requires.** See B2.
- **Read control 3 as written for the donor-edit line.** See B1.
- **Know what "mock" means in control 6.** See W5.
- **Choose a time or schedule for either route.** The addendum deliberately gives none ("harvest timing ... written down before"). Left to the laboratory (T-LAB4), acceptable.

### What I would MISREAD
- A3, control 3: "it is *decay-sensitive* if that product *rose* under the arm". A3 defines "rose" as a *quantity* exceeding the control mean by more than twice the range, and says the pair A products are read on the capillary run, which gives peak fractions. I would take "rose" to mean "f rose", the natural reading, and apply it to the donor-edit line. Right reading: for that line the brief itself expects "121 (A) with no normal product" (brief section 5), so f is already about 1 and cannot rise; "rose" must mean an absolute level against reference transcripts, which the A3 platform sentence does not provide for pair A products. (B1.)
- A4, LEVEL call: "REDUCED if the edited clone's ratio is below the parent's mean by more than twice the range of the parent's ratios in every preparation of every edited clone". I would read "in every preparation" as modifying the range (a range taken over all preparations) when it most likely modifies the condition (every preparation of every edited clone must be below the threshold). Also the parent's ratios are taken "on the control-condition preparations of both routes", i.e. vehicle and non-targeting preparations pooled in one range, which I would not assume is intended. (W6.)
- Reading note: "*The arm* means a condition in which NMD is disabled." Later, "A2. The arms" is the heading of a section that covers host, lines and two routes, "ARM call" is per route, and the brief uses "endogenous arm" and "minigene arm" for the whole experimental branch. I would at first read "the arm" in A3 table sentences (e.g. "in vehicle or arm") as the whole endogenous arm. Right: the NMD-disabled condition. (W1.)
- A4 table row 1: "If control 3 is VISIBLE AND DECAY-SENSITIVE a hidden skipped product is not likely; if it is NOT RUN or NOT VISIBLE, decay is not excluded". The fourth status, VISIBLE, NOT DECAY-SENSITIVE, is silent. I would read silence as "same as VISIBLE AND DECAY-SENSITIVE"; the right reading (from row 72 and A3 control 3) is that decay is not excluded. (W7.)

---

## (b) Number and cross-reference checks

| # | Addendum line | Cited file and place | Result |
|---|---|---|---|
| 1 | A1 item 1: "normal 228 nt; skipped 121 nt; acceptor at c.412 (2 nt lost) 226 nt; c.427 211 nt; c.468 170 nt; products from intron 4 acceptors 294 to 455 nt" | Brief section 2 table "Product / A": normal 228, exon 5 skipped 121, c.412 226, c.427 211, c.468 170, intron-4 "A: 294 (66 nt) to 455 (227 nt)" | MATCH |
| 2 | Pair A "forward in exon 4, reverse in exon 6" | Brief section 2: A_F c.330-353 exon 4; A_R c.536-557 exon 6 | MATCH. Arithmetic: 557-330+1 = 228, minus 107 = 121, minus 2 = 226, minus 17 = 211, minus 58 = 170. All hold. |
| 3 | A0: stop at codon 138, "more than 500 nt upstream of the last exon-exon junction (brief section 8)" | Brief section 8 text after table: "stop immediately after codon 137 (TAA at codon 138), more than 500 nt upstream of the last exon-exon junction (535 nt ...)" | MATCH |
| 4 | A0: "a plasmid-derived transcript is a poor NMD target (brief section 4, option 1)" | Brief section 4 row 1 "Cannot detect: NMD (a plasmid-derived transcript is a poor NMD target)" | MATCH |
| 5 | Intro: differences about "options 3 and 5 of brief section 4, the NMD rows of brief sections 5 and 8" | Brief section 4 options 3 (RT-PCR endogenous) and 5 (allele-specific); section 5 row "NMD positive control for any endogenous-RNA arm"; section 8 row "NMD hides a skipped product" | MATCH |
| 6 | A2: SH-SY5Y "Cellosaurus CVCL_0019, human, neuroblastoma ... verified in brief section 14.2" | Brief 14.2 table: SH-SY5Y CVCL_0019 human neuroblastoma | MATCH |
| 7 | A2: "No edited line was found in a public catalogue (brief section 6); feasibility UNCONFIRMED"; "no patient-derived line (brief section 6)" | Brief section 6, bullets "Genome-edited cell with c.410G>A: not found ... feasibility ... UNCONFIRMED" and "Patient-derived cell lines: out of scope by design" | MATCH |
| 8 | Gate 0: HPA "detected in all" (brief section 6), "no per-line value in the fields read (brief section 14.2)"; "counted product ... brief 15.1 item 2" | Brief section 6 first bullet; 14.2 last paragraph; 15.1 item 2 | MATCH |
| 9 | A2 line (iv): c.516+1G>A is "the first positive control of brief section 5", PMID 38407561, "abstract level", exon 5 loss in patient blood RNA | Brief section 5 row "positive control, exon 5 loss: c.516+1G>A in M2 ... PMID 38407561 ... abstract level" | MATCH (first row of the positive controls; the brief expects "121 (A) with no normal product", which is the source of B1) |
| 10 | A2: marker "the common variant at c.535 named in brief section 4, option 5" | Brief section 4 option 5: rs11545029 at c.535, exon 6, avHet 0.495 | MATCH. Note: c.535 lies one base outside the A_R primer (c.536-557) but inside the 228-nt amplicon; fine. |
| 11 | A3: "twice-the-range rule of brief section 14.1 item 1" | Brief 14.1 item 1, third component "twice the range of f over the wild-type preparations of the first round of three" | MATCH (rule), but the addendum uses it for a different purpose ("rose"/"unchanged"), see W4 |
| 12 | A3 "NMD positive control for any endogenous-RNA arm of brief section 5" | Brief section 5 last row, same phrase | MATCH |
| 13 | A3 control 4: "made as in brief 14.3 item 2 and 15.1 item 13 ... this fixes L, brief 15.1 item 3 ... fractions of brief 14.1" | Brief 14.3 item 2 (2-nt series 0.05, 0.10, 0.25, 0.50); 15.1 item 13 (spliced-form standards by mass); 15.1 item 3 (series that sets L); 14.1 correction paragraph (0.05, 0.10, 0.25, 0.50, 0.90) | MATCH |
| 14 | A3 control 4: "If L is above 0.10 the run cannot call NORMAL (brief 14.1 item 2)" | Brief 14.1 item 2 | MATCH |
| 15 | A3 control 6 "Blanks (brief 15.1 item 12)" | Brief 15.1 item 12 | MATCH in content; "mock" there is a mock-transfected well, which does not exist in an untransfected endogenous arm (W5) |
| 16 | A4: BASELINE "by brief 14.1 items 3 and 4"; extension to six; PARTIAL/COMPLETE | Brief 14.1 items 3, 4 | MATCH. The six-preparation resolution rule (3 or more of 6 positive = ABERRANT) is in brief 15.1 item 5, not 14.1 item 4 alone; the addendum cites 14.1 item 4 for ARM extension, which only states it for the first extension. Minor (W8). |
| 17 | A4 L: "the largest of 0.05, the level of the 2-nt series, and twice the range of f over the parent's control-condition preparations of the first round (six: three per control condition)" | Brief 14.1 item 1: three components, "wild-type preparations of the first round of three" | DIFFERENT by design (six, two pooled conditions). The cited brief rule uses three from one condition; the addendum states the change. But see B2 for the order of work. |
| 18 | A5 "no replicate spread ... the brief states this for its own assay (brief section 14)" | Brief section 14 intro: "no replicate spread exists for this assay" | MATCH |
| 19 | A5 arithmetic: "four lines x four conditions x three = 48; with donor-edit line 60; plus one no-RT per preparation (another 60)" | | MATCH (4x4x3 = 48; 5x4x3 = 60; 60 no-RT). The "same round" requirement of A4 is not compatible with the staged order (B2), so 48/60 would be exceeded if the parent is repeated. |
| 20 | A8 "brief section 9 follow-on", "host-dependent rule of brief 14.1 item 5" | Brief section 9 (optional protein follow-on); 14.1 item 5 (what a call releases; host-dependent) | MATCH |
| 21 | A8 "minigene is NORMAL in both hosts of brief section 14.2" | Brief 14.2: HEK293T first host, neural second host | MATCH |
| 22 | A1 item 1 "protein lengths 446, 414, 363 and 414" repeated in A1 item 2 | Same numbers in both places of the addendum | MATCH (internally consistent). The 414-aa normal protein agrees with brief section 2 "none (414 aa)". |
| 23 | A1 item 1 "12 protein-coding transcripts", "4 of the 12", "release 116", exon 6 reverse site with "at least 8 mismatches" in NM_130791.5 and .3, "0 mismatches" in NM_016373.4, ENST00000355860 | No held source | CANNOT CHECK (programme scripts not held). The logic is sound: if true, pair A cannot amplify the short transcript. |
| 24 | A5 PMID 25403906 (exon 5 homozygous deletion; one child, one relative, one control), "census of 2026-09-22" | No held source | CANNOT CHECK |
| 25 | A9 PMID 36893203 (mouse knock-in, "none of eight agents") and PMID 30362252 with the two quoted fragments | No held source | CANNOT CHECK |
| 26 | A9: "identity 99 percent on the RefSeq side, 74 percent of the Ensembl transcript" | No held source | CANNOT CHECK |

Terms used before they are defined: "ARM FAILED", "ARM ARTEFACT" appear in A3 before A4 defines the calls (WORDING, trivial). "Mock-edited clone" is defined in A2 (iii) but not in the reading note, while the reading note defines the nearby "edited line" and "parent". "Gate 0" is defined in A2 and used consistently.

Table row naming: A3 control 3 names the line "Skipped-product positive-control line (A2, line iv)", A4 names the status "Control 3 status", A8 says "control 3". Consistent.

---

## (c) Defects

**B1. BLOCKING. Control 3 cannot decide "decay-sensitive" with the readout the addendum assigns.**
- Location: A3 preamble ("pair A products are read on the capillary run, the transcripts of controls 1 and 2 and the level amplicon by quantitative PCR or digital PCR") and A3 control 3 ("it is *decay-sensitive* if that product *rose* under the arm"); A2 line (iv); brief section 5 positive control ("121 (A) with no normal product").
- Why: the donor-edit line is expected to lose exon 5 completely, so in vehicle f is about 1 and the exon 4 to exon 6 product is essentially the only product. A rise of a *fraction* is impossible (ceiling), and a capillary read gives only fractions. "Rose" per A3 is a quantity against the mean plus twice the range, yet no quantity of the pair A product, normalised to references, is assigned a platform. A laboratory following the text literally would record "VISIBLE, NOT DECAY-SENSITIVE" for a line in which the product may well be decay-sensitive, and then A4 row 72 and A8 would read a flat arm as "not informative for decay" or, worse, the control 3 status would be used to license "no decay" statements.
- Fix: state that for control 3 "rose" is judged on the absolute level of the exon 4 to exon 6 product (junction-specific qPCR or dPCR, ratio to the reference transcripts, same twice-the-range rule), not on f; add that platform to the A3 preamble.

**B2. BLOCKING. The staged order of work (A6) cannot produce the L and the "same round" pairings that A4 and A5 require.**
- Location: A4 "L is formed ... twice the range of f over the parent's control-condition preparations of the first round (six: three per control condition), then frozen", "Four calls are made, each stated before the edited-line traces are read"; A4 BASELINE "against the mean f of the parent's control-condition preparations of the same round"; A4 round definition "the set of preparations harvested together"; A5 "L ... formed on the parent's first round and frozen"; A6 step 1 "fix L from the parent's first round", step 3 (parent, one edited clone, donor line, *route 1 and its control only*), step 4 (second clone and mock-edited clone get route 1; route 2 on all lines).
- Why: at step 3 the parent has only one control condition (route 1 vehicle: three preparations), not six, and step 1 (gate 0, a parent round with no stated route condition) is not "control-condition preparations of both routes". L cannot be formed as defined before the edited traces of step 3 are read, which A4 forbids. Further, the second edited clone and the mock-edited clone are harvested at step 4, so the "parent of the same round" is not in their round; making the comparison same-round forces the parent to be repeated, which the 48/60 count of A5 does not include.
- Fix: say explicitly which preparations form L at each step (for example, run both parent control conditions in step 1 or step 3 so six exist before any edited trace is read), and either put every line into one round per route or add a parent triplet to each later harvest and add it to the A5 count.

**W1. WORDING. "Arm" is used for three things.** Reading note ("*The arm* means a condition in which NMD is disabled"), heading "A2. The arms", "ARM call", brief's "endogenous arm/minigene arm". Fix: use "NMD-disabled condition" in running text, keep "ARM call" only as a label, and keep "arm" as in the brief for the experimental branch.

**W2. WORDING. A1 item 2 points to the wrong rules.** "follows the rules of brief sections 13 and 15 for ordering": brief 13 and 15.4 concern minigene vector primers and attB-tailed insert primers. Fix: cite only brief section 15.2/15.1 for counting and calling (or nothing), and state the two requirements directly (both sites in exons absent from NM_130791; amplicon within exons 6 to 8; check against the short record as in A1 item 1b). Also give the list of the 12 transcripts or the exon table so the reader can identify "exons that the short transcript lacks" without redoing the programme's check.

**W3. WORDING. Control 3 and BASELINE/ARM positivity use different criteria for "rise".** ARM positivity is f minus mean f at least L (A4); control 3 "rose" is the twice-range rule (A3). Two thresholds for the same biological event on the same product in two lines. Fix: say which applies where (see B1).

**W4. WORDING. "Rose"/"unchanged" with n = 3 and a range.** A3: "exceeds the mean ... by more than twice the range" and "unchanged if it lies within that range-based band". "That band" is not stated (mean plus or minus one range, or twice the range?), and a value lying just below the "rose" threshold but outside a one-range band is neither rose nor unchanged. With three preparations the range can also be near zero (flags trivial differences). Fix: define the band explicitly as mean plus or minus twice the range, call anything above it "rose", and say which scale (log2 for ratios) the range is taken on.

**W5. WORDING. "Mock" in control 6.** "Blanks (brief 15.1 item 12): no-reverse-transcriptase per independent preparation, mock, no-template per run". The brief's mock is a mock-transfected well; the endogenous arm has no transfection, while "mock-edited clone" is a different thing. Fix: say "mock = a well with no cells' RNA input (or vehicle through RT-PCR)" or drop it for this arm.

**W6. WORDING. LEVEL call phrasing.** See reading above: "in every preparation of every edited clone" and the pooling of parent ratios of both route controls, whose timing and control reagent differ. Fix: write "REDUCED if each preparation of each edited clone has a ratio below (parent mean minus twice the parent range, log2 scale), with parent mean and range taken within the same route control condition, and the call must hold for both routes' controls".

**W7. WORDING. A4 table row 1 omits one control 3 status.** Fix: add "VISIBLE, NOT DECAY-SENSITIVE: decay not excluded".

**W8. WORDING. Extension to six for ARM.** A4 and A5: "extension to six adds three edited and three parent preparations per condition". The ARM call compares an edited clone with its own control condition, so the extra control-condition preparations needed are of the edited clone, not the parent (the parent is needed for control 2 and BASELINE). Also the rule resolving six (three or more positive) is in brief 15.1 item 5, not 14.1 item 4. Fix: list which lines get extra preparations for BASELINE, ARM and control 2 and cite 15.1 item 5.

**W9. WORDING. GO row versus the minimum useful result.** A8: GO if "BASELINE ABERRANT with the 121 product" alone, while "Minimum useful result: the four calls on one edited host with controls 1, 2, 4, 5 and 6 passed in both routes". A BASELINE ABERRANT result with a failed route 1 would trigger GO but not meet the minimum. Fix: state that GO on BASELINE needs only controls 2 (parent, none of arm), 4, 5, 6 passed.

**W10. WORDING. Control 1 passes in the parent only, but the ARM call is read in the edited clone.** A3 control 1: "in the parent". Nothing shows NMD was also disabled in the edited clone. Fix: run the NMD-sensitive transcript in the edited clones' preparations as well (same RNA), or state that parent evidence is taken to carry over.

**L1. LEFT-TO-LAB.** Level amplicon design, reference and NMD-sensitive transcripts, platform (qPCR or dPCR). Legitimate as stated.
**L2. LEFT-TO-LAB.** Edit design, guides, zygosity, clone rejection rule.
**L3. LEFT-TO-LAB.** Reagent class, timing and validated conditions of each route, written before the run.
**L4. LEFT-TO-LAB.** Host line and its culture state; copy number of WWOX in the chosen line is not mentioned and is the laboratory's to establish (gate 0 shows expression, not zygosity).
**L5. LEFT-TO-LAB.** Whether 60 preparations fit; stop points.
**L6. LEFT-TO-LAB.** Primer specificity beyond the sequence check (transcriptome scan not run).

---

## (d) Points left to the laboratory or marked UNCONFIRMED, and whether I could resolve them alone

| Point (location) | Could I resolve it alone? |
|---|---|
| Feasibility of the genome edit in the host (A2, "UNCONFIRMED") | PARTLY: yes if I have genome editing capability and a line that tolerates it; needs the guides, delivery and clone sequencing, which the addendum does not supply. The programme gives no guide design. |
| Gate 0: expression of long transcript in the chosen host (A2) | YES: run pair A with three preparations and no-RT. |
| Choice of NMD-sensitive transcript and NMD-insensitive references with a published basis (A3) | YES: from literature; needs a decision, not information from the programme. |
| Choice of the two NMD-disabling routes, reagents, timing, validated conditions (A2, A7) | YES (my own validated conditions); the addendum is explicit that none is specified. |
| Quantification platform for controls 1, 2 and level (A3) | YES. |
| Design of the level amplicon in exons 6 to 8 (A1 item 2, A9) | PARTLY: I would need the Ensembl list the addendum's check used (not provided) or my own query to decide which exons are absent from the short transcript; then primer design is routine. |
| Whether the donor edit c.516+1G>A gives exon 5 loss in this host (A2 line iv; "the published observation is in another system") | NO as a prior; YES as an experiment: control 3 itself tests it, provided B1 is fixed. |
| Zygosity and phasing marker (A2 optional) | PARTLY: the genotype of the host at c.535 (rs11545029) and its phase with c.410 are not given; I would have to genotype. |
| Reference thresholds ("every threshold is an untested choice", A3, A9) | NO: need pilot replicate data; can be adopted but not validated from the page. |
| Hidden skipped fraction at or below the floor L (A4 row 4) | NO: depends on data. |
| Transcriptome-wide primer specificity (A1 item 1, A9) | YES: laboratory primer checks. |
| Whether the Ensembl alias NM_130791 structure beyond exon 5 is right (A9) | PARTLY: I could read the records, but only if I do the programme's own check; not required to run. |
| Cell-line effects beyond this host, brain relevance, amount of WWOX needed, protein function (A9) | NO: outside this experiment. |
| Whether the clones, parent and edit are free of bystander changes (A2) | YES by sequencing; rejection rule is mine. |

---

## (e) Verdict

I would start work from this page for the parent-only parts: gate 0 with pair A, the two standard series in parent cDNA, host choice, route validation and the NMD-control choice are all runnable now with the sizes and primers printed in the brief, and I would regard the sequence logic for pair A as plausible though uncheckable here (the programme's site-scan files are not held). I would not run the full 60-preparation plan as written until two things are clarified: how L is formed given the staged order and the "same round" pairing (B2), and how control 3's "decay-sensitive" status is measured when the donor-edit line starts at a fraction near 1 (B1). The remaining defects are wording, and the design (two routes, eight to ten written controls, an explicit table of observed combinations and what each does not show) is clearer and more honest about its limits than I usually receive. A competent scientist would resolve B1 and B2 by choosing, and write the choice down, but the page does not currently tell them to.
