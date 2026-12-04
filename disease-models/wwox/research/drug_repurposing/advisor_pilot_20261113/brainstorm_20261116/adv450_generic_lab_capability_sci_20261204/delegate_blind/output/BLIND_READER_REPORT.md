# Blind reader report on NEW_TABLES.md sections 2, 3, 4 (evidence: CITED_LINES.md only)

Scope: only NEW_TABLES.md and CITED_LINES.md were read. Tags: BLOCKING = a table cell is contradicted and misleads a decision; REPAIR = factual, count or definition fix needed; WORDING = overreach, ambiguity or phrasing.

General limit that applies to every row: CITED_LINES.md carries no conflict-of-interest text, no journals, and PMIDs only for the three abstracts. So journal names, PMIDs, PMC-to-PMID mapping and every "COI shown" cell are not checkable from the lines.

## Findings

1. BLOCKING. Sec 4, Rauch lab (Asadollahi 2023), cell "Gap". The table says "patient lines (not isogenic)". Line (PMC10281746): "We therefore generated iPSC-derived neurons from patients with ID (without seizures) or EE harboring different SCN2A variants, and a CRISPR-Cas9-corrected isogenic line, and investigated them at the morphological, electrophysiological and transcriptomic levels". The study has an isogenic corrected line. The gap cell is contradicted. The "design yes" cell stands.

2. REPAIR. Sec 2 prose (before the table), "Most antagonist sentences use NBQX or CNQX to isolate inhibitory currents (e.g. ... Aicardi 2022 ...)". Line (PMC9687150, Aicardi): "In order to identify non-synaptic and synaptic components of the fEPSPs, at the end of all the experiments the perfusion was switched to an ACSF containing the AMPA and kainate glutamate receptors blocker ... (CNQX, 20 µM)". This is not an inhibitory-current isolation. It is a field-component separation, as the Zironi row itself says. The prose and the table disagree, and the prose is contradicted. Macdonald 2020, Strauss 2022 and Kovermann 2026 are not in the lines (not checkable). The Qu 2020 "isolate mIPSCs" cell is also not checkable (PMC7238755 "not in screen").

3. REPAIR. Sec 3 prose, Kettenmann/Kompier 2026: "the body returned none of the age, antagonist or route strings". The screen output for PMC13593437 contradicts this. It shows an age hit, "Briefly, 4–8 week-old transgenic mice were sacrificed...", and ampa_antag n=7, e.g. "We used KA at a concentration of 0.1 mM; at this concentration it activates both kainate- and AMPA-type glutamate receptors". Agonist application in adult optic nerve is the likely content. The sentence should say what the screen returned: age and agonist hits, no antagonist or route sentence. This also bears on "6 of them read at methods-strings depth". The lines show six screened groups (Káradóttir, Kim, Kang, DeSilva, Seifert, Kettenmann). Macklin and Kukley are HELD and are not in the lines.

4. REPAIR. Sec 4 counts and units (internal inconsistencies).
   - "Seven groups other than the WWOX line were read" is correct for groups: Sahin, van Bokhoven, Nadif Kasri, Heinzen, Rauch, Stern, Shigunov. The lines show 8 non-WWOX bodies, because Sahin has two papers.
   - The closing paragraph says "7 read at methods-strings depth ... (unit: papers)". That is 8 papers or 7 groups, not 7 papers.
   - The text says "48 contain ..." and then "about 45 by string". The ~40 unread plus 8 read gives 48, so "about 45" is inconsistent.
   - "the predicted at least 15 is MET at string level" counts papers (the sentence itself says many share a lab), while the prediction is about groups. The string screen's four-term rule (human-cell, variant or editing, assay, neuron term) is not the criterion "patient-class or isogenic missense or null model with MEA or patch readout". Say "not assessable at group level", or compute unique last authors over the 48.

5. REPAIR. Sec 3 negative "0 of 49". The strings are described as "a named AMPAR antagonist or perampanel" plus a route word. Two held bodies in the lines have same-sentence matches to the generic phrase:
   - PMC6949032: "AMPA-type glutamate receptor (AMPAR) antagonists administered by intraperitoneal injection (9, 10)".
   - PMC8185898: "The systemic administration of an AMPAR antagonist reduced OL loss in hypoxic-ischemic (H/I) injury".
   The table itself reports the first one in the DeSilva row. The 0 is consistent only if "named" excludes the generic phrase and only if these bodies are in or out of the 49 as stated. State the exact regex, say that generic "AMPAR antagonist(s)" citations were excluded, and say whether those two bodies are among the 49. Without this, "0 of 49 bodies with such a sentence" reads as contradicted by the table's own cells. The scan summary in the lines ("tested 49 of 53 with PMC id; papers with a matching sentence 0") supports the 49 and 53 counts.

6. REPAIR. Sec 3, same negative, conclusion "has no published matching group in this record". A same-sentence string match in 49 of 85 records cannot show the absence of a group.
   - 32 records have no PMC id and 4 have no body.
   - The route word list omits "received", "treated", "dosed", "oral", "i.v." and similar.
   - A sentence can name the drug without the route word.
   - The five "antagonist-and-myelin" records were "read at title level", which cannot show "none a developing healthy model".
   - "ADV-383's held negative" and "section 7" are not in the reader's input (not checkable).
   Reword to "no sentence matching these strings in 49 of 85 records".

7. REPAIR. Sec 2 and Sec 8 denominators (internal inconsistency).
   - "A 81 of 96 PMC-listed records" has no stated derivation: pool A has 83 PMC ids and A2 has 24, which is 107 before overlap.
   - Sec 8 gives "A 81 of 123+33", which sums distinct PMIDs across two pools without overlap.
   - "0 in the 96 pooled records" is a claim about 96 records. Only 81 bodies were screened and "about ten" were read. The lines show only 4 A bodies, and no row has a sentence excluding the third criterion for the rest.
   Give one deduplicated A denominator, and say "0 among the ~10 read, no all-three match among the 26 antagonist-and-slice bodies screened".

8. REPAIR. Sec 4 WWOX absence: "No WWOX missense (P47T, G372R, Q230P) variant co-expression ... was found by the two WWOX-and-HEK/fibroblast queries (5 records, titles read)".
   - Sec 1 lists one such query with 5 records ("WWOX and HEK293 or fibroblasts and variants"), not two. The WWOX stem-cell/organoid query returned 11.
   - The query strings, corpus and date are not in this sentence.
   - A title-level read cannot show absence of a missense co-expression experiment.
   - "ADV-446 A7 stands" is not checkable.
   Add the query string, PubMed, 2026-12-04, "title level only".

9. REPAIR. COI column. The lines contain no COI statement for any record, so "none shown" can only mean the lines carry nothing. Sec 2 uses "none shown". Sec 2 row 5, Sec 3 and Sec 4 use bare "none", a stronger claim. Make all "not stated in the sentences read". The Stern row says "co-author on both Steinberg WWOX papers (Haifa)". That is supported by both abstracts (Stern S at Haifa), but it is an author overlap, not a COI statement. Relabel the column "overlap".

10. REPAIR. Sec 3, Káradóttir row, "age window overlaps". The listed groups are P13 to P15, P20 to P36 and P40 to P58, and the brief is P8 pups (column header). The lines show the study spans "embryonic day 13 (E13) and 7 months", which would overlap P8, but the listed age cells do not. Fix one of the two. Also the "AMPAR-specific blocker" is not named in the lines (GYKI appears: "GYKI only reduced 3 μM kainate-evoked currents by 2%"), so "AMPAR-specific" is an inference.

11. REPAIR. Sec 3, DeSilva row merges two papers into one cell. Supported for Evonuk: PLPcreER+;GluA4fl/fl, adult (spinal cord at 2 weeks after tamoxifen), cultured oligodendrocytes from P2 or P3 Long-Evans rats, and the intraperitoneal AMPAR antagonist citation. For Mey 2024 (PMC11577175) the lines support EAE at 8–11 weeks, but its readout is synapse loss (title and "targeting AMPAR-mediated signaling on myelin improves both axonal and synaptic alterations"), not "survival of myelinated axons". The lines also show "Mice were euthanized at P9" in the Evonuk body, which the age cell omits. Split the readouts by paper and mention P9.

12. WORDING. Sec 2, Tzingounis row (Hou 2021). Supported: conditional Kcnq2 knockout in excitatory neurons (Pyr:Kcnq2), neonatal, wide-field imaging, spontaneous activity, AMPA, NMDA and GABAA blockers present. Not checkable: "P4 to P7", "horizontal", and the order "block of GABAA, then NMDAR plus AMPAR". The line says "in the presence of the rapid synaptic transmission blockers [antagonist name truncated], D-APV (NMDA receptor blocker), and PTX (GABAA receptor blocker)", so all blockers were present together. The antagonist is named in the lines as "2,3-dioxo-...", which the table reads as AMPAR. Say "blockers present together".

13. WORDING. Sec 4, Heinzen row (Lai 2025). Supported: healthy-donor iPSC CRISPR-edited to patient-identified missense SLC35A2 S304P plus knockout, MEA with mouse astrocytes. The line shows coverslips plated "for immunofluorescent staining and electrophysiology", which is not evidence that patch data exist. The result sentence is "SLC35A2 LOF neural networks displayed reduced activity, lack of synchronous firing and aberrant bursting compared with the isogenic control". It is not a missense-versus-knockout comparison, so "missense versus knockout, network dynamics" overstates. "Closest generic design to a missense-versus-null comparison" is a superlative over ~45 string-matching papers of which 8 were read, which is beyond a string screen (f).

14. WORDING. Sec 4, van Bokhoven row (Hommersom 2026). Supported: title (human neuronal networks on MEA, genotype-phenotype, CACNA1A) and "CRISPR-Cas9-engineered control iPSCs". The limitation line reads "we relied solely on CRISPR-Cas9-engineered control iPSCs that prevented us from linking our findings to specific clinical manifestations". So the lines support engineered variant lines, not patient-derived lines. The cell "design yes" for a patient-variant capability needs "engineered, not patient-derived".

15. WORDING. Sec 4, Nadif Kasri row (Teunissen 2023). The line says "we generated a human model for heterozygous isogenic ANKB-deficient neurons". That is an engineered heterozygous deficiency, not a patient-variant line. "Loss-of-function variants of ANK2" is the paper's framing, but the gap "LoF not missense" should say "engineered deficiency".

16. WORDING. Sec 4, Shigunov row (Zaboroski-Silva 2026). Supported: CRISPR-introduced R87C in H9 hESC; "cortical neurons did not present a different morphological or electrophysiological phenotype". The lines also show "generated a hESC homozygous for the R87C variant" and the MEA panel "n = 3" with no unit. The row's "a negative functional result" has no replicate unit (b), no zygosity, and is an "abstract-level sentence". Say "no difference reported, n = 3, unit not stated, homozygous". The lines also note the group's earlier patient iPSC model, which the table omits.

17. WORDING. Sec 4, Sahin row. Supported: patient-specific and isogenic KCNQ2 neurons with "hyperactive bursting"; CDKL5 truncating variants; Axion MEA with human astrocytes. The CDKL5 MEA sentence reads "On Day 6, 75,000 iNs were replaced with ... human astrocytes ... onto ... (LD)-MEA platform plates", so MEA was on induced neurons. The cell lists "patient-derived organoids; ... MEA plates" together, which can read as organoids on MEA. "Three KCNQ2 missense or other variants" is supported only as "three different pathogenic KCNQ2 variants" (G256W, T274M named in the lines).

18. WORDING. Sec 4, Steinberg 2021 row. Supported by the lines and abstract: organoids from WWOX CRISPR knockout of WiBR3 hESC and from patient-derived lines, electrophysiology, "hyperexcitability in both WWOX CRISPR-edited and patient-derived brain organoids", last author Aqeilan, co-authors Stern (Haifa) and Carlen (Toronto). Not checkable (HELD or absent from the lines): the AAV rescue arm, "WSM S / WSM P", 41/24/40 neurons, cell-attached recordings, the slice convulsant challenge, "same group as B5, B6". The neuron counts have a unit (neurons) but no organoid or line count, so the replicate unit for inference is unstated (b).

19. WORDING. Sec 4, Steinberg 2026 row. Supported by the abstract: wildtype, isogenic KO and patient-derived lines; single-cell transcriptomics; "hyperexcitability and delayed differentiation"; gene therapy "normalizing hyperexcitability". The row omits the stated contrast "Patient-derived organoids exhibited milder phenotypes compared to knockout organoids", which matters for the gap cell. "No PMC id" is not checkable.

20. WORDING. (a) The columns "Fit to the brief", "Methods name the brief's preparation?" and "design yes / yes for design" can read as a statement that a lab has the capability. "Closest generic design" and "closest" read as ranking. Only the top-of-document disclaimer covers this. Rename to "design features named in the sentences read", and avoid "yes" for a lab.

21. WORDING. (d) and absence cells. Sec 3 Kang: "tamoxifen at P3" gives a compound-administration age (the lines show "4HT injection at postnatal day 3"). Use "inducible Cre, induction at P3" or drop it. In the same row "no antagonist" is not shown by the sentences (one cited sentence reads "systemic administration of an AMPAR antagonist reduced OL loss in hypoxic-ischemic (H/I) injury" as literature). Say "none in the sentences read". Sec 3 Kim "no systemic block, no stage counts" and Káradóttir "no in vivo block" are likewise absences from sentences read. The Kim line "it was difficult to isolate effects on single OLs ... using pharmacological approaches" does not contradict the blockers cell but qualifies it. No dose, concentration or exposure figure appears in the tables otherwise (the lines contain µM values; none were copied).

22. WORDING. Sec 2 prose: "The Wwox platform of ADV-446 (Breton 2021, no AMPAR arm) remains the only preparation that has the first two together with a Wwox deletion". This is a universal absence with no query, corpus or date, and is not in the lines. Add "among the records read".

23. WORDING. Sec 3 negative cites "(second reader: section 7)". Section 7 is not in the reader's input (not checkable). Sec 1 and Sec 8 counts and receipt names are not checkable from the lines.

24. WORDING. Sec 2, Meredith row. Supported: P0 to P15, wild type, mPFC, "multiphoton microscopy", imaging before and after "a combination of CNQX and DL-APV". The line also shows "Male C57BL/6 mouse pups"; the sex is omitted. Not checkable: "decreased the percentage of active cells at ages above P7 (Fig 5a,b)", and "calcium" imaging (the word is not in the lines).

## Row-by-row status (supported / not checkable)

Sec 2
- Geijo-Barrientos (PMC9098610): all cells not checkable (not in screen). Treat the "two of three" statement as unverified.
- Tzingounis: supported with finding 12.
- Meredith: supported with finding 24.
- Mittmann (Ueberbach): supported (GAD67-GFP KI, P14/15 and P21/22, somatosensory cortex, MEA, "DNQX ... completely abolished all inward currents confirming that they are AMPA-receptor dominated", ampa_antag n=1).
- Shao and Dudek: HELD, not in lines.
- Tools-only: Zironi supported ("at the end of all the experiments", infant rat motor cortex); Qu not checkable.

Sec 3
- Káradóttir: supported except finding 10.
- Kim (Barron): P8 to P12, CNPase-Cre;GCaMP6f, transverse brainstem slices supported; "AMPAR and polyamine-site blockers in the bath" not checkable; MNTB supported.
- Macklin, Kukley (Chen 2018 and the review): not checkable.
- Kang: supported (4HT at P3; P8 and P15 readouts; CC1+ and PDGFRα+ counts; EdU; GluA2 overexpression), see 21.
- DeSilva: see 11.
- Seifert: NG2ki-EYFP, hippocampus (CA1) and cerebellum, p60 supported; "p50 to p70" and the polyamine-site blocker not checkable.

Sec 4
- Steinberg 2021 and 2026: findings 18 and 19.
- Sahin, van Bokhoven, Nadif Kasri, Heinzen, Rauch, Stern, Shigunov: findings 1, 13 to 17. The Stern row is supported: A350V IQSEC2, patient-derived versus CRISPR-corrected isogenic, whole-cell patch at 5, 7 and 11 weeks "after the start of differentiation".
- Bednarek (Kośla 2019): supported ("silenced WWOX gene", CAGE, "impaired 3D growth", last author Bednarek AK). Santer/Kortuem and Malicdan: not checkable.

## Checks (a) to (f), summary
- (a) No row is a recommendation or availability statement in so many words. The fit and "closest" language comes closest (finding 20).
- (b) Findings 16, 18, 21 and 24. Other numbers carry a unit and species.
- (c) Findings 5, 6, 7, 8 and 22.
- (d) None except the borderline in finding 21.
- (e) Findings 4, 7, 8 and 10.
- (f) Findings 5, 6, 7, 13, 21 and the "MET" claim in 4.

## Verdict
The tables are mostly faithful where the lines can speak: 18 of the 19 non-HELD papers have their system, age and design cells supported, and many HELD or absent rows are simply not checkable. One cell is contradicted outright (the Rauch "not isogenic" gap). Several count and definition problems need repair before release: the A denominators (96 vs 123+33 vs 83+24), the Sec 4 group-versus-paper counts and the "MET" claim, the Kettenmann string-result misreport, the Aicardi prose attribution, and the "0 of 49" negative, whose strings must be stated exactly (generic "AMPAR antagonist(s)" sentences with an intraperitoneal or systemic word appear in the lines) and whose group-level conclusion goes beyond a same-sentence string match in 49 of 85 records. The remaining findings are wording: overstated design fits, replicate units, and COI cells that say "none" where the lines say nothing.

Count by tag: BLOCKING 1, REPAIR 10, WORDING 13 (24 findings).

Tool use: 3 calls before the hand-back (2 reads, 1 write).
