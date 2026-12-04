# RESULT ADV-454 (SCI, 2026-12-04): second read of the ADV-450 generic-capability map

Non-canonical. Hypothesis level; not medical advice; no individual-level detail; no dose, regimen, concentration or exposure figure of any compound (doses printed in sources were not carried). No outside contact, no spend, no mandate bound or touched, ADV-407 not read, SCI_CODEX not contacted, RP-045 and ADV-174/175 untouched. Order: `assignments/ADV-454.md` (main 4cf3a943d). Method was mine; no delegate (the window is the independent reader). The ADV-450 files were **not edited**. Predictions and my strings fixed before opening any ADV-450 string: `PREDICTIONS_ADV454_FIXED_BEFORE_ADV450_STRINGS.md`. Cost: see the last section.

## Decision first

1. **Duplicate check by content (done first):** no second read of ADV-450 existed. Only the ADV-445 operator page and the ADV-446 map cite ADV-450; the ADV-450 folder carries the result, the map and one blind reader (tables and cited lines only, not the literature).
2. **Verdict for decision 3: offer after repairs, not held.** The two ADV-446 types and the optional third type survive. **0 BLOCKING, 9 REPAIR, 4 WORDING.** Nine of the repairs change what an operator could read from the offer (the "0 groups" negative, "seven groups", the WWOX recordings, "Haifa, Toronto").
3. **The negative on the oligodendrocyte systemic block does not fall, but it was narrower and less empty than printed.** My strings (no date filter) found no record that meets the brief (systemic block, uninjured pups near P8, oligodendrocyte-stage counts). They found (a) a pre-2018 and injury-model literature of systemic AMPA/kainate block in neonatal rodents and rabbits **with oligodendrocyte readouts**, outside ADV-450's `2018:2026[dp]` window and not mentioned in its negative paragraph; (b) two **near misses** for the uninjured case that ADV-450 did not list: Follett 2004 (PMID 15128855, abstract-only statement of neutrality, already held and unverifiable in ADV-396) and Chung 2013 (PMID 23492777, PMC3615735: one systemic NBQX injection at P0 in fate-mapped uninjured mice; qualitative lineage distribution, not stage counts). Status: "not found after: strings, corpora, dates below", not "none".
4. **Slice with AMPAR arm (three groups):** all three printed age, preparation and antagonist match their cited sentences; two wording defects (Hou row; "4 coded rows"). Group names, last authors and years verified (esummary).
5. **WWOX lead (Steinberg 2021, PMID 34268881):** numbers verified (24, 41, 40 neurons; 4, 3, 3 organoids). Two corrections: which lines are patient and control **is** stated in the paper, and the recorded patient lines are a splice-site family with heterozygous parents as control, not a missense or isogenic design.

## 1. Predictions against the read (failures first)

| # | Prediction | Outcome |
|---|---|---|
| P2 | at least one of the three slice groups carries a wording defect | **MET narrowly:** Hou row only (order of blockers is printed; NBQX is an AMPA/kainate blocker given with APV). Lis1 and Meredith exact. My guesses (age range as a single age, acute vs organotypic) did **not** occur |
| P3 | Steinberg 2021 recordings as printed; risk is over-reading | **MET, risk differs from my guess:** the over-read is the variant class (splice-site family), not synchrony |
| P1-A | negative holds (0.7); adjacent hits missed (0.8) | **MET:** negative holds for the brief as worded; at least 6 adjacent in-vivo records missed (section 2); near misses found |
| P1-B | a vocabulary miss breaks the negative | **NOT MET** for the brief; **partly met** as window and "healthy" qualifier (section 2) |
| P4 | at least one count not reproducible | **MET:** section 2 slice-and-antagonist count (26 printed, 28 recomputed) and the "20 also burst" (22 recomputed; 20 only with the age category) |
| P5 | offered after repairs; third type survives | **MET** |

## 2. Capability B negative re-run (point 2)

**My strings** (fixed before opening ADV-450's; full list in the predictions file and `receipts/queries_pubmed_mcp_20261204.txt`): drug set (AMPA or kainate antagonist phrases, NBQX, CNQX, GYKI 52466/53655, perampanel, talampanel, topiramate, IEM-1460, CP-465,022, philanthotoxin, selurampanel, GluA1/GluA2 knockout) x lineage set (OPC, NG2, PDGFRA, Olig2, premyelinating, myelin basic protein, white matter, myelination) x age set x route set; **no date filter**; corpora: PubMed (10 queries through the connector), Europe PMC abstracts and titles (Q1 21 and Q2 102 and Q4 13 records), Europe PMC open-access full text (Q3: 1,163 hits, 1,000 retrieved in relevance order); sentence screen of **400 of 992** unique open-access bodies through NCBI efetch (a sentence with a drug name, a route word and an age word, and at least 3 oligodendrocyte-lineage words in the body). Date 2026-12-04. 592 bodies were not screened.

**Difference from ADV-450 found by reading its strings afterwards** (`pool_B_20261204.txt` headers, `scan_pool.py`): (i) all three B queries carry `2018:2026[dp]`; (ii) Q1 needs oligodendrocyte and AMPA terms in the abstract, Q3 omits CNQX, GYKI, topiramate and "AMPA/kainate" and does not require an age; (iii) the 0-of-49 scan needs a named antagonist and a route word in one sentence, with no age or lineage word; (iv) the Chung record sits in a cerebellar-lineage paper, outside any oligodendrocyte-and-AMPA abstract query.

**Does each negative hold?** (point 2: "each of the 0-of-49 negatives")

| ADV-450 negative | Verdict after my re-run |
|---|---|
| 0 of 49 B bodies with antagonist-and-route sentence (2018 to 2026) | **Holds as a statement about those 49 bodies**; I did not re-screen them. Its scope is the pooled 2018-to-2026 oligodendrocyte-and-AMPA records only |
| "brief's preparation not found after these strings" | **Holds for the brief as worded** (systemic block, uninjured pups near P8, oligodendrocyte-stage counts): no record found with my strings either. Needs: window stated everywhere, near misses named |
| "no group has done a systemic block in pups with an oligodendrocyte readout" (implied by section 3 last paragraph and section 6 "0 groups") | **Does not hold as an unqualified reading.** Injury-model records exist before 2018 and one in 2016 |

**Hits ADV-450 did not list** (abstract depth unless stated; PMID, year; preparation as printed in the abstract; relation to the brief):

| Record | System and readout (as printed) | Relation |
|---|---|---|
| Follett 2000, J Neurosci, PMID 11125001, DOI 10.1523/JNEUROSCI.20-24-09235.2000 | rat pups P7; unilateral hypoxia-ischaemia; also intracerebral AMPA with **systemic** NBQX pretreatment; immature and myelin-basic-protein-expressing oligodendrocyte counts | systemic block, neonatal, oligodendrocyte stages; **injury model** |
| Follett 2004, PMID 15128855, DOI 10.1523/JNEUROSCI.0477-04.2004 | rat hypoxia-ischaemia, post-insult topiramate in vivo; abstract sentence: protective amounts of NBQX and topiramate "do not affect normal maturation and proliferation of oligodendrocytes either in vivo or in vitro" | **near miss for the uninjured case; unverified** (readout, age, marker not in the abstract). PMC returned no full text today (efetch and the connector: empty body); already held as "one unverifiable statement of neutrality" in ADV-396 (`adv396_perampanel_consolidated_sci_20261203/SOURCE_LINES_FINAL.md`, A386:12 point 4) |
| Cai 2004, Pediatr Res, PMID 15201401, DOI 10.1203/01.PDR.0000134249.92944.14 | rat P5 intracerebral IL-1beta or TNF-alpha; **systemic** NBQX; developing-oligodendrocyte counts and myelin basic protein at P8 | systemic block, oligodendrocyte counts; injury (cytokine) model; abstract says the NBQX did not prevent the oligodendrocyte loss |
| Sfaello 2005, Neurobiol Dis, PMID 16009561, DOI 10.1016/j.nbd.2005.05.019 | newborn mouse excitotoxic lesion with an AMPA-kainate agonist; topiramate; pre-oligodendrocyte survival | injury model |
| Dohare 2016, J Neurosci, PMID 26985043, DOI 10.1523/JNEUROSCI.4329-15.2016 (held in 38 files) | premature rabbit intraventricular haemorrhage; **systemic** NBQX and **intramuscular perampanel**; apoptotic OPC count, myelination | systemic block incl. perampanel, neonatal oligodendrocyte-lineage readout; injury model; **2016, one year outside the window** |
| **Chung 2013, Cell Death Dis, PMID 23492777, PMC3615735 (body read, sentences quoted)** | Plp-CreER fate-mapping; a single **intraperitoneal** NBQX injection at P0 with tamoxifen, in uninjured mice; EYFP-cell distribution "overall indistinguishable" from control (age of that read not in the sentence); the paired NMDAR antagonist, not the NBQX, changed the Bergmann-glia number at P24 | **uninjured, systemic, pup, lineage readout, but** one injection at P0, qualitative distribution, Bergmann-glia fate, no oligodendrocyte-stage counts: a **near miss, not a counterexample**. Found only by the body screen; not retrievable by an abstract query for oligodendrocyte plus AMPA |
| Hamilton 2017, Glia, PMID 27796063, DOI 10.1002/glia.23093 (held, 53 files) | organotypic cortical slices; AMPA/kainate block had no effect on oligodendrocyte-lineage cell number or myelination | in vitro; held in ADV-383; correctly outside the in-vivo claim |
| Kukley 2010, PMID 20554883; Velez-Fort 2010, PMID 20484634 | slice physiology of oligodendroglial stages and AMPA/kainate receptors | receptor physiology (same class as ADV-450's) |

**Counterexample to the negative that I looked for and did not find:** a record giving a systemic antagonist to uninjured pups near P8 **and** counting oligodendrocyte stages. The screen covers 400 of 992 bodies, 10 PubMed-connector queries and the abstract sets above; a perampanel-by-developing query returned 49 records (40 listed, titles not screened). **Status:** *not found after these strings, corpora and this date*; with Follett 2004 (unverifiable, abstract) and Chung 2013 (P0, qualitative) named as the two nearest records.

Robustness: the negative is robust to vocabulary (the adjacent set is the same records ADV-396/ADV-383 hold plus Chung 2013) and not robust to the unstated window and to the "healthy" qualifier.

## 3. Slice with AMPAR arm: the three groups and the WWOX lead (point 3)

Depth: METHODS-STRINGS with sentences (Europe PMC or NCBI full text; body read as sentence extracts, not whole methods); last authors from PubMed esummary (`receipts/esummary_checked_20261204.txt`).

| Group (record, PMID, PMC) | Printed in ADV-450 | In the source (sentence) | Verdict |
|---|---|---|---|
| Geijo-Barrientos: Dominguez-Sala 2022, 35103859, PMC9098610 | Lis1/sLis1 mouse, 14 to 16 postnatal days; cingulate and retrosplenial slices; epileptiform activity evoked in bicuculline; selective AMPAR blocker, AMPA/kainate blocker, positive modulator; propagation | "Mice (14-16 postnatal days)"; "epileptiform activity evoked in the presence of bicuculline"; "a selective AMPA receptor blocker (GYKI53655), an AMPA/kainate receptor blocker (CNQX), and a positive modulator (cyclothiazide)"; blockers increased the latency of the discharges | **Exact.** Readout is latency of evoked discharges, not block of a spontaneous burst, as ADV-450 says |
| Tzingounis: Hou 2021, 33863780, PMC8143017 | conditional Kcnq2 knockout, P4 to P7, horizontal slices, calcium imaging; "glutamatergic blockers present (order not shown)" | "Mice between postnatal day (P)4 and P7"; Emx1-Cre conditional knockout; calcium indicator; "in the presence of ... NBQX (AMPA receptor blocker), D-APV (NMDA receptor blocker), and PTX"; legend: "PTX followed by D-APV and NBQX"; D-APV was also applied alone first | **Wording:** order **is** printed (picrotoxin, then APV, then NBQX); NBQX blocks AMPA and kainate receptors; the paper's AMPAR block is always with APV, so no AMPAR-only arm. "AMPAR block yes" should read "NBQX (AMPA/kainate) with APV after picrotoxin" |
| Meredith: Pires 2021, 33453138, PMC8048581 | wild-type male mouse pups P0 to P15, mPFC slices, multiphoton calcium imaging; combined AMPA/kainate plus NMDAR antagonists decreased the percentage of active cells at ages above P7 (Fig 5a,b) | "Male C57BL/6 mouse pups aged from postnatal day (P) 0 to P15"; acute coronal slices; Fura-2 bulk loaded, multiphoton; "The combination of CNQX and DL-APV decreased the percentage of active cells in ages older than P7 with the more pronounced effect on the P7-9 age group (Figure 5b)" | **Exact.** Combined block only (as ADV-450 says) |

Last authors verified for all three groups and for Mittmann (37325697), Aqeilan (34268881), Carlen (34634460). The ADV-450 group count of 3 was not shown wrong: of the 20 bodies that carry slice, age, antagonist and burst strings (ADV-450 read about 10), I opened the antagonist sentences of four more (Strauss 2022, Foerster 2021, Lohmann 2021, Parrish 2019): all use the antagonist as a tool to isolate currents, none is an AMPAR arm on network activity. About six of the 20 stay unopened by either window.

**WWOX-specific lead, Steinberg 2021 (PMC8350905), checked in full-text sentences:**
- **Verified:** "cell-attached recordings from 41 WSM S COs' neurons along with 24 neurons from WSM P COs and 40 neurons from WSM S W-AAV organoids"; the legend gives the organoids: 4 (WSM P), 3 (WSM S), 3 (rescue). The 4-aminopyridine convulsant challenge of the knockout line in organoid slices (local field potential) is printed.
- **ADV-450 text contradicted:** "the sentences read do not say which is patient and which control". The paper does: WSM S = the homozygous affected son (patient-derived), WSM P = his healthy heterozygous parents, WSM S W-AAV = WSM S with WWOX reintroduced; the paper reads the result as "neuronal hyperexcitability in 7-week-old organoids derived from the patient ... compared with his or her parents". **The control is the parents, not an isogenic line.**
- **Variant class:** the WSM family carries a splice-site variant (the paper's WOREE family); a second family carries G372R (the paper's SCAR12 family, organoids called WPM). In the sentences that match "cell-attached", "patch", "recording" or "firing", only the WSM lines are recorded; the WPM organoids appear with WWOX staining and layer-marker expression. So **no WWOX missense electrophysiology was found in this paper**, and the optional third-type description "missense versus isogenic control or null" is not what the WWOX line shows.
- Steinberg 2026 (PMID 42397075, DOI 10.1093/brain/awag239, abstract only; no PMC): authors Steinberg, Zonca, Abdellatif, Rosh, Kustanovich, Hidmi, Manenti, Maroun, Stern, Davila-Velderrain, Aqeilan. **No Toronto (Carlen) co-author**; Haifa (Stern, Rosh, Kustanovich) and Human Technopole Milan (Zonca, Manenti, Davila-Velderrain). ADV-450's "Haifa and Toronto co-authors" and "(Haifa, Toronto)" are true for the 2021 paper only.
- COI note check: Stern S is co-author of both WWOX organoid papers (2021 and 2026) **and** last author of Brant 2021 (PMID 34535765, DOI 10.1038/s41380-021-01281-0, Haifa; IQSEC2). ADV-450 flags this in the Brant row but not in the offer.

## 4. Counts and sentences of the offer for decision 3 (point 4)

Cited records and the repaired map were compared sentence by sentence (section 6 of the map; items 3 to 6 of the result).

| Statement | Check | Class |
|---|---|---|
| "seven groups read for other genes" (map section 6, type 3) | table has 8 papers, 7 groups: Sahin (2 papers), van Bokhoven, Nadif Kasri, Heinzen, Rauch, Stern, Shigunov: **count right**; **but** Stern (Brant 2021) is the lab that co-authors the WWOX organoid papers, so independent of the WWOX group there are **6** | REPAIR |
| type 3 heading "missense versus isogenic control or null; MEA or patch" | of the 8 papers: patient-derived or patient-specific plus isogenic correction with functional readout: Brant (patch, 5, 7, 11 weeks) and Sundberg (KCNQ2); engineered knockout or loss-of-function only: Teunissen, Hommersom; truncating variants: Glass; recordings not shown in the sentences: Lai; platform unconfirmed: Asadollahi; no difference in cortical-neuron electrophysiology: Zaboroski-Silva. The heading describes the **best** rows, not the seven | REPAIR |
| "the WWOX-specific one is held by ... and its electrophysiology co-authors (Haifa, Toronto)" | 2021 only; 2026 has Haifa and Milan | REPAIR |
| result item 5 "patient-variant human neural models ... exist for WWOX (Steinberg 2021, cell-attached recordings)" | true; the recorded variant is splice-site with parental controls; a reader may take it as a missense model with recordings | REPAIR |
| result item 3 "only 3 groups apply an AMPAR antagonist to immature cortical network activity" | string screen of 81 open-access bodies (of 96 PMC-listed, of 140 distinct PMIDs, 2018 to 2026), about 10 read; "only" is a categorical word on a string result | REPAIR |
| map section 2 "26 contain an AMPAR-antagonist name and the word slice; 20 also contain a burst or epileptiform term" | recount from `screen_A_*` and `screen_A2_*` (`rank.py`, `receipts/recount_A.py`): 81 bodies; slice and antagonist **28**; plus burst **22**; **20** only when the age category is also required | REPAIR |
| map section 8 "A 81 of 123+33" | 123 and 33 overlap (16 PMIDs): 140 distinct PMIDs; 96 PMC-listed; 81 bodies. B 49 of 85 and C 73 of 142 reproduce | WORDING |
| map section 0 "only 4 of 48 coded rows dated 2018 or later" | 4 rows (R40, R41, R45, R48) of `TABLE_ADV408_CODED_ROWS.tsv` (48 rows), but R40 and R41 are one paper: **3 papers** | WORDING |
| map section 3 and 6, "0 groups" for the pup systemic block (B4) | see section 2 above: window 2018 to 2026 and injury-model records outside | REPAIR |
| map section 2: Lis1 row, Meredith row, Mittmann row, last authors, years, journals | verified | no defect |
| map section 4: Brant (patient-derived hippocampal neurons vs CRISPR-corrected isogenic; "whole-cell patch at 5, 7 and 11 weeks"): abstract confirms isogenic control and three time points; patch method not checked beyond the abstract | abstract depth | WORDING (label depth) |
| ADV-446 A1 "no WWOX splicing-reporter paper found" (restated in offer type 1) | my query Q-j returned 4 records (breast cancer alterations; two clinical case reports with a splice-site variant; one clinical series); no reporter assay | stands (not exhaustive: one query) |

**What a reader of the offer could misread:**
1. "0 groups" for the pup block read as "nobody has dosed neonatal rodents or rabbits systemically with these compounds and counted oligodendrocyte lineage"; in fact injury-model groups have (Boston Children's: Follett and Jensen; Mississippi: Cai; Paris: Sfaello, Baud, Gressens; New York Medical College: Dohare and Ballabh; Dohare 2016 used perampanel in rabbits). They would not run the brief's preparation either; that is a different statement from "0".
2. "seven groups" as seven independent laboratories (6 plus the WWOX group's own electrophysiology partner).
3. The WWOX human-organoid model as a missense model with electrophysiology.
4. "Haifa and Toronto" as current for the 2026 paper.
5. The conflict-of-interest note: "none shown" in the COI column means that **no COI text was searched** (ADV-450 defines it so); a reader may take it as "no conflict". The only conflict tracked is the one ADV-446 defines (a group holding a published claim on the same question), which applies to the WWOX rows and to Stern's Brant row (shared co-authorship); it does not cover funding or commercial interests, which no one read.
6. "optional third type" as a recommendation: ADV-450 says "not decidable from the map: order", which is correct; the type 3 heading nevertheless lists a design that fits two of the eight papers.

## 5. Defects, classified, and repairs as a dated list (point 5)

No ADV-450 file was edited. Classes: BLOCKING (a cell is contradicted and misleads a decision), REPAIR (fact, count, definition, scope), WORDING.

| # | Class | Where | Defect |
|---|---|---|---|
| D1 | REPAIR | map section 3 negative; section 6 "0 groups"; result item 4; proposed dated line | window `2018:2026[dp]` not carried; injury-model in-vivo records outside it (Follett 2000, 2004; Cai 2004; Sfaello 2005; Dohare 2016) |
| D2 | REPAIR | map section 3 negative paragraph | omits the two near misses; the ADV-396 gap statement (Follett 2004, unverifiable) is held and was missed by the duplicate check |
| D3 | REPAIR | map section 6 type 3; section 4 Brant row | "seven groups" includes the WWOX co-author lab (6 independent) |
| D4 | REPAIR | map section 4 type 3 heading; result item 5 | design described as missense versus isogenic; WWOX recorded lines are a splice-site family with parental controls; no WWOX missense electrophysiology found |
| D5 | REPAIR | map section 4 Steinberg 2021 row | "does not say which is patient and which control": the paper does (WSM S patient, WSM P heterozygous parents); organoid numbers (4, 3, 3) are in the legend |
| D6 | REPAIR | map section 6; result item 5 | "(Haifa, Toronto)" and "Haifa and Toronto co-authors": 2021 only; 2026 has Haifa and Milan |
| D7 | REPAIR | map section 2 count | 26 and 20 printed; 28, 22 (and 20 with age) recomputed |
| D8 | REPAIR | result item 3, the ADV-454 question text | "only 3 groups": string screen, about 10 of 20 bodies read |
| D9 | REPAIR | map COI column definition | "none shown" or "none" means "not searched"; funding or commercial interests unread; state this in the offer |
| D10 | WORDING | map section 2 Hou row | order of blockers is printed; NBQX blocks AMPA and kainate receptors; the AMPAR arm is always with APV |
| D11 | WORDING | map section 8 | "123+33" double counts 16 PMIDs (140 distinct) |
| D12 | WORDING | map section 0 | "4 coded rows" are 3 papers |
| D13 | WORDING | map section 4 Brant row | label depth: abstract (isogenic control, three time points) |

**Repairs, dated 2026-12-04, for the ADV-450 owner (SCI-ADV-450 window or ADV), none applied here:**
1. D1: append to the map section 3 negative: "window 2018-2026; before 2018 and in injury models: Follett 2000 (PMID 11125001), Follett 2004 (15128855), Cai 2004 (15201401), Sfaello 2005 (16009561); 2016: Dohare (26985043); these are not the brief's preparation (injury) and are listed so that 0 is not read as no prior in-vivo work". Same clause in result item 4, section 6 and in the dated line of ADV-450.
2. D2: add the two near misses by name with status: Follett 2004 abstract (unverifiable, held in ADV-396 A386:12 point 4); Chung 2013 (PMID 23492777, P0, one systemic injection, qualitative fate-map, no stage counts).
3. D3: section 6 type 3: "seven groups read, of which one (Stern, Haifa) co-authors the WWOX organoid papers: six independent of that group".
4. D4: type 3 heading: "patient-derived or engineered variant versus isogenic or parental control, or null; functional readout (patch, MEA, field potential)"; add a clause "WWOX: recorded lines are a splice-site family with parental controls and an AAV rescue arm; no WWOX missense electrophysiology found (Steinberg 2021, sentences read)".
5. D5: replace the Steinberg 2021 sentence with the paper's own identification (WSM S patient-derived homozygous; WSM P heterozygous parents; WSM S W-AAV rescue; 24, 41 and 40 neurons from 4, 3 and 3 organoids).
6. D6: "Haifa and Toronto co-authors" to "2021: Haifa and Toronto; 2026: Haifa and Human Technopole (Milan)".
7. D7: section 2: "28 contain an antagonist name and the word slice; 22 also a burst term; 20 also an age term (recount, 2026-12-04)".
8. D8: "only 3 groups" to "3 groups among the about 10 bodies read at sentence level of 20 that carry an antagonist, slice, age and burst string (81 open-access bodies of 140 PMIDs; 2018-2026)".
9. D9: add one sentence to section 6: "COI column: no COI, funding or commercial-interest text was searched; the only conflict tracked is a group's own published claim on the same question (applies to the WWOX rows and to the Stern row)".
10. D10 to D13: text edits as in the table.

## 6. Validation rule (research decision only)

- **Decision named:** operator decision 3 (which kind of laboratory first), including whether the optional third type (human neural variant-model laboratory) is offered, and how the "no group runs the systemic pup block" statement enters the offer.
- **Minimum useful result:** the operator can read the offer without a false absence (the "0" statements carry window, near misses and injury-model groups), without a false independence (six, not seven) and without a false WWOX missense electrophysiology; every number of the offer re-traces to a cited sentence.
- **GO action:** apply repairs 1 to 9 to the ADV-450 files (or to a v2 of section 6), then offer the two ADV-446 types plus the optional third type as part of decision 3; record RP-040, RP-041 and RP-017 lines with the window.
- **NO-GO consequence:** if the repairs are not applied, offer the two ADV-446 types only, and say nothing generic about pup systemic-block precedent; the third type stays out.
- **Inconclusive use:** the Follett 2004 near miss stays unverifiable without the body (no PDF is requested); if it ever becomes readable and shows an uninjured-pup arm with stage counts, the negative is reopened and the brief's preparation has a published precedent. Until then the negative is "not found after" with the window and two near misses.

## 7. Limits

Sentence-extract depth for the three slice groups and Steinberg 2021 (not whole methods sections); abstract depth for Follett 2000 and 2004, Cai 2004, Sfaello 2005, Dohare 2016, Steinberg 2026 and Brant 2021. The body screen covers 400 of 992 unique open-access bodies and only records that Europe PMC returned for my strings; closed-access records are invisible; PMC returned no body for Follett 2004. The perampanel-by-developing set (49 records) was not screened by title. Europe PMC returned 503 and timeouts on its full-text route after 89 bodies; the NCBI efetch route was used for all 400 screened; no challenge page appeared. I read ADV-450's files only after fixing my strings (predictions file) and did not re-run its 49-body scan. No dose, regimen or exposure figure was written to any file; sources printed some, which were not carried.

## 8. Proposed dated lines (not landed; ADV owns RP rows)

RP-040, RP-041, RP-017: "ADV-454 2026-12-04: second read of ADV-450. Offer for decision 3 stands after nine repairs; the oligodendrocyte pup systemic-block negative holds as 'not found after strings, 2018-2026 plus my no-date re-run' with two near misses (Follett 2004 abstract, Chung 2013 P0) and injury-model in-vivo groups before 2018 and Dohare 2016; Stern lab co-authors the WWOX organoid papers; WWOX recorded patient lines are a splice-site family with parental controls (no missense electrophysiology found); see `adv454_generic_map_second_read_sci_20261204/`."

## 9. Files

`PREDICTIONS_ADV454_FIXED_BEFORE_ADV450_STRINGS.md`, `RESULT_ADV454_SCI_20261204.md`, `receipts/` (queries and Europe PMC and NCBI scripts: `epmc_search.py`, `ncbi_body_screen.py`, `ncbi_grep.py`, `epmc_grep.py`, `esummary_titles.py`, `recount_A.py`, `show_flagged.py`; outputs: `my_epmc_hits.tsv`, `my_epmc_hits_Q3Q4.tsv`, `my_body_screen_ncbi_0_400.tsv`, `esummary_checked_20261204.txt`, `queries_pubmed_mcp_20261204.txt`).

## 10. Cost and read-back

Main window (`session_model_census.py --json --dir <own project folder>`, read before landing; later turns not included): 89 turns, claude-sonnet-5-5 x89, effort read back `high` x89, no model change, first-turn context 32,265, peak context 234,815 (below 250k), mean 142,851, cache read 12,489,484, cache creation 224,109, output 75,672. No delegate. No paid service. Session model Sonnet 5.5 as stated by the operator's dispatch.
