context_policy: SOURCE_FIRST

# Reading notes P372 — Lin et al. 2022, Int J Mol Sci 23(23):14510 (PMID 36498839, PMC9739312, DOI 10.3390/ijms232314510)

Hypothesis level. Not medical advice. Public edition, no individual-level data.
Reader: delegate (producer), 2026-12-06. Source: JATS XML `files/fulltext/PMID36498839_Lin2022_PMC.xml` (sha256 e250cd19...b1c9d), 7 figure JPEGs + supplementary PDF fetched into `files/fulltext/PMID36498839_assets/`.

## 0. Acquisition (route and outcome)

* Europe PMC REST `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9739312/supplementaryFiles` returned HTTP 200, `application/zip`, 4,843,326 bytes, sha256 `d0a8e3c9cf67057b808539a34b33f26e6a857ba25760521d60efcac20417f509` (no auth, no contact detail sent). Zip holds: g001–g007 `.jpg` (full figures) and `.gif` (small thumbnails), plus `ijms-23-14510-s001.zip` (4,163,630 bytes), which in turn holds `ijms-1941526-supplementary.pdf` (15 pages, 4,223,175 bytes). So the supplementary file IS retrievable by this route (the earlier receipts said figures `unavailable`; supplementary is a different matter and is also available here).
* Extracted to `files/fulltext/PMID36498839_assets/`; supplementary PDF rendered with `pdftoppm -r 80 -jpeg` into `supp_pages/s-01.jpg … s-15.jpg` (derived artefact; tool: poppler pdftoppm, version not captured). I inspected all of them as images.
* No 403/challenge met on this route. (Other routes not tried; not needed.)
* Image SHA-256 inspected (JPEG):

| Fig | file | sha256 |
|---|---|---|
| 1 | ijms-23-14510-g001.jpg | 7274dc5743531b50b23078dfd71d618f220e4be978ff82ce83e689fc1965cf63 |
| 2 | ijms-23-14510-g002.jpg | 5318b27979e8f6c5f2b17a8d9baf46600f7e479a8fa3069361a7f5123b113786 |
| 3 | ijms-23-14510-g003.jpg | 82a8049ea0e12614c7d0e373d4e41e53d27fe39448ab8c63690493c8d7d35cd0 |
| 4 | ijms-23-14510-g004.jpg | ffdf98b7665ee5ec0eba2cb021a503ae267c34f1099f29ba706c90fe708ae703 |
| 5 | ijms-23-14510-g005.jpg | 89dc6880dcd2e9ed563f85be4d5738ce522cf704d0b6c3bc59c94c40d2ade867 |
| 6 | ijms-23-14510-g006.jpg | 979e6ebfb12329603969373bc2f63e16aa3f463932d6a51975fc1972edc56465 |
| 7 | ijms-23-14510-g007.jpg | b0402b137c84c19ff3eaa4f062212409ec1be58df46530c0f0bf1ead5ded43f8 |
| Suppl. PDF | ijms-1941526-supplementary.pdf | 41eca9095576237c5474a72e9916e06709a6c143008ad9e1c06414c70a5303cb |

Supplementary page images are in `supp_pages/`; S1 = p1, S2 = p2, S3 = p3–9 (panels A–F, p9 caption), S4 = p10–14 (panels A–E, p14 caption), S5 = p15.

## 1. Section coverage

| Section | Result |
|---|---|
| Abstract | read |
| 1 Introduction | read |
| 2 Results (2.1–2.7) | read |
| Tables | none in the article (0 `table-wrap` in the XML); `tables: not_present` |
| 3 Discussion | read |
| 4 Materials and Methods (4.1–4.8) | read |
| 5 Conclusions, 6 Patents | read |
| Limitations | no limitations section exists; the authors state none. `limitations: not_present` |
| Figures 1–7 | all 7 inspected as images |
| Supplementary | `ijms-1941526-supplementary.pdf`, Figures S1–S5, 15 pages, all inspected as images |
| References | 64 `<ref>` entries enumerated by element count; not checked for content/expansion (state: enumerated, not followed) |

## 2. What the paper is (first-pass)

An experimental report from the Chang lab (NCKU). Seven main figures plus five supplementary: (i) Wwox KO/het MEF blots (Fig 1); (ii) SK-N-SH neuroblastoma cells + MPP+ non-reducing blots (Fig 2, S1, S2); (iii) tail-vein Zfra4-10 (RRSSSCK, 7 aa) in 3xTg mice, 10-month-old rescue (Fig 3) and 3-to-9-month prevention (Fig 4); (iv) Wwox+/- vs Wwox+/+ behaviour and IHC (Fig 5–7, S3–S5). No Wwox-null neural tissue, no patient tissue, no human WWOX-DEE genotype.

## 3. Dossier, figure by figure (every number: panel, unit, n, stage, species)

**Fig 1** (MEF, mouse; reducing SDS-PAGE in A, B; C cytosol/nucleus fractions; TGF-β1 5 ng/mL 1 h; TNF-α 100 ng/mL 1 h). A: TPC6A, TIAF1, JNK1 blots, Wwox+/+ vs -/-, ±TGF-β1. Printed "% Increase in expression" under lanes: TPC6A 0, −0.1, 2.7, 7.4; TIAF1 0, 2.1, 31, 44; JNK1 0, 1.3, 1, 20. B: NFT antibody blot, Wwox+/- vs -/-, ±TNFα: 0, 3.1, 20, 21 (%). C: TPC6A oligomer ladder (TPC6A)2/3/4 in cytosol vs nucleus ±TGF-β2: 0, 17, 23, 35 (%). Single blot per panel, no n, no error bars, no statistics shown. Legend says TGF-β1 in C; text and panel label say TGF-β2 for C ("TGF–β2 increased the polymerization"). α-Tubulin shown only under B and C; in C the nuclear lanes have visibly weaker tubulin than cytosol lanes (loading control not equal across the compared fractions; fractions are not directly comparable by this blot anyway). Panel A: the "−/-" TIAF1 bands are far stronger than +/+ (visual).

**Fig 2** (human SK-N-SH, 24 h MPP+ 0/62.5/125/250 µM, non-reducing 6% PAGE). A SH3GLB2 band (~70 kDa) rises visibly with dose (125, 250). B TIAF1 only visible band at ~55–60 kDa at 250 µM (and faint arrowed ~70+). C TPC6AΔ arrowed bands at ~130, ~70–80, ~45; the ~130 band strengthens at 125 and 250 µM. D pS35-TPC6AΔ bands at ~130, ~70, ~55/45 at 125/250. E tubulin ~55 kDa; the 125 and 250 lanes are slightly stronger than 0 and 62.5 (not equal loading). Legend: "Two individual repeats were performed for each experiment. Representative figures are shown." No quantification in the main figure. The inline size key reads TPC6A 20 kDa, TPC6AΔ 17 kDa, pS35-TPC6AΔ polymerized 60 kDa. The monomeric TPC6AΔ band (17 kDa) is not within the displayed range (lowest marker 40 kDa).

**Fig 3** (3xTg mice, 10 months old at injection; Zfra4-10 vs PBS tail vein weekly; tests 1 month after). Legend n = 10 per group ("Sham: n = 10; control: n = 10"). Methods (4.4) say "five 10-month-old 3xTg mice ... received four consecutive injections". Panel A (novel object recognition, % exploration time, mean ± SEM-like bars, no individual points): Acquisition PBS ≈ 49 vs Zfra ≈ 51 (no mark); Short-term (2 h) PBS ≈ 52 vs Zfra ≈ 72 (*); Long-term (24 h) PBS ≈ 50 vs Zfra ≈ 64 (*). Error bars on Zfra STM ≈ ±11 points. Panel B: learning curve escape latency (s) days 1–4; PBS vs Zfra differ at day 3 (***) and day 4 (**), Zfra ≈ 75 s vs PBS ≈ 105 s on day 3; target-quadrant probe PBS ≈ 35% (error up to ≈ 44) vs Zfra ≈ 64% (***). Note the probe panel's PBS bar error is large. No individual animal points. Note that the legend's significance key (Bonferroni/ANOVA) differs from Methods 4.8 (two-tailed Mann–Whitney for NOR/probe).

**Fig 4** (3xTg, injections starting at 3 months, behaviour at 3, 6, 9 months; legend n = 5 per group). Bar labels 1–3 control 3/6/9 mo, 4–6 Zfra 3/6/9 mo (key printed in figure). A Acquisition ≈ 47–54 all (no marks). STM: control ≈ 48, 45, 41 (declining); Zfra ≈ 52, 51 (*), 48 (*). LTM: control ≈ 52, 45, 38; Zfra ≈ 53, 57 (*), 59 (**). B Learning curve PBS vs Zfra day 3 (***), day 4 (**); probe: PBS ≈ 40% vs Zfra ≈ 67% (**). In panel B the probe-bar fill colours are swapped relative to panel A (PBS white, Zfra black), harmless but visible. The Zfra STM bars at 6 and 9 months sit at ≈ 48–52%, i.e. near the 50% no-preference line; the starred difference is against a control that falls below 50%. The text says "(Figure 4A, p = 0.06 ANOVA)" for STM, i.e. the ANOVA is not significant, while the panel shows * at months 6 and 9.

**Fig 5** (Wwox+/- vs Wwox+/+, 3 and 10 months, behaviour; 11-month hippocampus IHC). A NOR (bars 1 = 3 mo het, 2 = 10 mo het, 3 = 3 mo WT, 4 = 10 mo WT; key printed): Acquisition ≈ 56, 60, 54, 53. STM ≈ 58, 49, 63, 61: no significance mark on any bar. LTM ≈ 69, 49, 75, 63: a single * above bar 4 (10-mo WT). B Learning curve (y-axis mislabelled "% Exploration time"; units are seconds in other panels) day 3 (*), day 4 (***); probe time in target quadrant het ≈ 37% vs WT ≈ 53% (**), printed "n = 5". C TPC6AΔ DAB IHC, hippocampus, 11-month-old; plaques per microscopic field (200×) het ≈ 13 vs WT ≈ 8, (**), legend n = 20 (the unit of 20 is not stated: fields or sections or animals); error bars about ±2 to ±3. WT does not read as zero plaques (≈ 8 per field) even though representative WT micrographs show no obvious plaques.

**Fig 6** (11-month-old cortex IHC, Wwox+/+ vs +/-; plaques per field; Student's t). A pS35-TPC6AΔ: WT ≈ 1.2 (≈ 10 dots), het ≈ 6.3 (≈ 11 dots, range 0–14), "*p<0.05". B wt-TPC6A: ≈ 0.3 vs 0.15 (p>0.05, ≈ 7 dots each). C pS37-TIAF1: ≈ 0.2 vs 0.6 (p>0.05, 5 dots each). D TIAF1: ≈ 0.4 vs 0.75 (p>0.05, ≈ 8 dots each). E SH3GLB2: ≈ 1.4 (5 dots) vs ≈ 9.8 (5 dots), "**p<0.001". F pT181-Tau: ≈ 4.5 vs 7.7 (p>0.05, ≈ 8 dots each). Panel letters: the legend and figure agree (A pS35-TPC6AΔ, B TPC6A, C pS37-TIAF1, D TIAF1, E SH3GLB2, F pT181-Tau); the Results text assigns SH3GLB2 to "Figure 6C", which is wrong (it is 6E). Negative control (no primary antibody) only shown with pT181-Tau panel (F), not for each antibody. Units of the dots: not stated (animals vs fields); legend "n = 5 to 10".

**Fig 7** (11-month-old cortex IHC; mean ± SD; Student's t). A pY287-WWOX immunointensity WT 100 vs het ≈ 190, "** p<0.001". B pY33-WWOX 100 vs ≈ 175, "** p<0.001". C pT12-WWOX: immunointensity WT ≈ 100 vs het ≈ 108, p>0.05 (not different); plaques per field WT ≈ 0.7 (3 dots at ≈ 0–1) vs het ≈ 22 (3 dots at ≈ 3, 17, 46, SD ≈ 22), "** p<0.001" in the main figure and "* p<0.002" in S4. D pS14-WWOX: 100 vs ≈ 108, p>0.05. E no-primary negative control. Legend: n = 5 for intensity, n = 3 for pT12 plaques. My own back-calculation from the read-off dots (46, 17, 3 vs 0, 1, 1; approximate, a figure reading) gives a pooled t ≈ 1.7, df 4, two-sided p about 0.17, so "p<0.001" cannot be reproduced from the plotted points; the stated test is reported without detail.

**Fig S1** (SK-N-SH, MPP+ 24 h, non-reducing; n = 3; Bonferroni/Student). TPC6AΔ total: ≈ 100, 85, 110 (*), 85 % of control; pS35-TPC6AΔ ≈ 100, 102, 116 (*), 92; APP flat (≈ 95–100); α-tubulin flat. So the quantified total TPC6AΔ is not dose-dependent upward; it peaks at 125 µM and returns below control at 250 µM, although the caption title reads "induces the expression of TPC6AΔ in a dose-dependent manner".

**Fig S2** (SK-N-SH, MPP+ 125 µM, time course 0–24 h; n = 3). APP flat (≈ 75–100). Aβ: 100, ≈ 118, ≈ 95 (*), ≈ 105 (**), ≈ 120 (**), ≈ 128 (no mark); pY33-WWOX falls to ≈ 35 % at 12 and 24 h (**); TPC6AΔ ≈ 105, 112, 110, 70, 45 (**) at 12 h, ≈ 90 at 24 h; tubulin ≈ 85–100. Panel lettering inconsistent: caption "(A–F)" with APP (B), pY33-WWOX (C), tubulin (D), Aβ (E), TPC6AΔ (F). The 6 h Aβ bar flagged * is below control, while the larger 4 h and 24 h rises are unflagged. Text: MPP+ "significantly suppressed pY33-WWOX ... significantly increased ... Aβ" — the pY33-WWOX suppression matches; the Aβ rise is ≈ 5–20 % at flagged times.

**S3** = enlarged Fig 6 (identical data, same dots). **S4** = enlarged Fig 7, same data; S4C caption n=3; S4C plaque panel marks "*p<0.002" whereas main Fig 7C marks "** p<0.001". **S5** (NOD-SCID whole-brain lysates, reducing SDS-PAGE, 5 lanes each): a ~46 kDa band for pT12-WWOX in all five lanes (lane 4 strongest) and a fainter ~46 kDa band with pS14; no dephosphorylation, peptide-block, knockout or Wwox-null control shown on the page; the statement in Methods that "The generated antibody was characterized by Western blotting and peptide blocking, as previously described [61]" is not backed by a peptide-block panel in the paper or supplement. Antibody specificity for the IHC plaques therefore rests on a single-species lysate band.

## 4. Text versus panel check

| Item | Text says | Panel shows | Verdict |
|---|---|---|---|
| Fig 3 n | 10 vs 10 (Results, legend) | Methods 4.4 says "five 10-month-old 3xTg mice" | internal disagreement; unresolved |
| Fig 3 escape latency | "Figure 4B" cited in 2.3 | it is Fig 3B | text label error |
| Fig 4 STM | "Zfra-treated mice did not show memory decline ... p = 0.06 ANOVA"; also cites "Figure 5A" for control decline | asterisks at 6 and 9 mo on Zfra bars; Zfra ≈ 48–52 % | ANOVA n.s. in text, post hoc marks in panel; "Figure 5A" is a wrong label |
| Fig 4 injection schedule | Results 2.4: 4 weekly injections; legend and Methods: 3 weekly | — | internal disagreement |
| Fig 5 STM/LTM | "In both short- and long-term memory analyses, wild-type mice performed significantly better than heterozygous" | STM: no significance mark at all; LTM: one * above the 10-month WT bar | text overstates panel (STM) |
| Fig 5C | TPC6AΔ "significantly reduced ... in WT"; "aggregated significantly greater" | het ≈ 13 vs WT ≈ 8 plaques per field (**); WT not zero | direction agrees, magnitude modest, n unit unstated |
| Fig 6 label | SH3GLB2 "(Figure 6C)" | E | text label error |
| Fig 7 pT12 | "increased phosphorylation at T12 is sufficient to cause WWOX to undergo aggregation" | pT12 immunointensity p>0.05; plaques n = 3 | text overreaches the panel (no sufficiency test, intensity unchanged) |
| Fig 7 stats | ** p<0.001 | S4C: *p<0.002; back-calculation ≈ 0.17 | stats not reproducible |
| S1 | caption "dose-dependent" | total TPC6AΔ ≈ 100/85/110/85 | caption not supported by its own bars |
| Fig 1C | legend TGF-β1 | label TGF-β2, text TGF-β2 | internal mismatch |
| Fig 2 | "tubulin ... loading control" | slightly higher in 125/250 lanes | loading not perfectly equal |
| Methods stats | Mann–Whitney for NOR/probe, t-test for IHC | legends cite Bonferroni/ANOVA/Student | stat method varies across places |

## 5. Limitations the authors state / those I see

Stated: none as such. Discussion items they flag as open: whether pT12-WWOX aggregates induce TPC6AΔ polymerisation "remains to be established"; whether Z cells or Hyal-2/WWOX/Smad4 signalling matter for AD "is unknown"; how pY33-WWOX reaches the extracellular space "remains to be established"; "a clinical trial for Zfra ... has been planned" (no reference, no registry id).

Seen by me: (1) the Zfra4-10 peptide's behavioural effect is the only intervention data; it is in 3xTg amyloid/tau transgenic mice, not Wwox-null/deficient models and not DEE-type; the mechanism claims (blocks aggregation of TPC6AΔ etc.) are cited to prior work [5], not tested in this paper's mice: no IHC/WB of peptide-treated brains is shown in Fig 3 or 4 (Methods say brains were harvested, nothing is reported). (2) n unstated or inconsistent in Fig 3, Fig 5, Fig 6; no individual points in behaviour panels; pseudoreplication likely for IHC (fields). (3) Single sex/strain information absent; no sex stated, no randomisation, no blinding stated. (4) Immunoblot data are single representative blots with percentages; Fig 2 "two repeats". (5) Antibody validation incomplete (S5). (6) MPP+ as an AD-and-PD "common initiator" claim rests on a cell line, 24 h, non-reducing blots where a 17 kDa monomer is out of range. (7) Zfra4-10 dosing: Methods 4.2 says peptide diluted to 1–4 mM, Methods 4.4 and Results say 2 mM in 100 µL; no pharmacokinetics, no brain-penetration data, no vehicle-peptide (scrambled) control. (8) Data "available on reasonable request", no raw data. (9) The patent (US 10344065) is a competing interest of the senior authors although the declaration says "no conflict of interest".

## FIRST-PASS OBSERVATIONS COMPLETE -> PRIOR KNOWLEDGE ADMITTED FOR COMPARISON

Admitted next, in order: (a) `fulltext_receipts.py status --pmid 36498839` (only to confirm the id of `prior_receipt`); (b) the earlier manifest `PMID36498839.json` for field shapes only; (c) `registry_records.py get --pmid 36498839 --hops 1`; (d) the open_questions_map rows and the cards, by content (Zfra, TRAPPC6A, TPC6A, WWOX neurodegeneration, peptide); (e) one recent complete-read PAPER record and the P318 manifest for form only.

---

# Part C — after the transition line (prior knowledge admitted)

Status check (run only after the transition line): `fulltext_receipts.py status --pmid 36498839` lists two events, both `partial_fulltext_read`: `FTR-20260920-36498839-01` (figures `unavailable`, supplementary `not_present`) and `FTR-20261003-36498839-02` (figures `read`, supplementary `not_read`; its manifest names only g001, g005, g007 as figure artefacts). So `prior_receipt` = `FTR-20261003-36498839-02`, the latest; it is also the earliest event that names the manifest path, so the new manifest's `receipt` field stays `-02` (`manifest_receipt_provenance.py` is for the Orchestrator). The brief says both earlier receipts had figures `unavailable`; the ledger says that only for `-01`.

`registry_records.py get --pmid 36498839 --hops 1` returned identity records `CORPUS P372`, `PAPER 138`, `LIT-0372`, `LIT-0436`; linked from `CLAIM 032` (heterozygote endpoints), `CLAIM 043` (evidence classes of the WWOX to TRAPPC6AΔ cascade) and `DL-MECH-057`. **`PAPER 138` already exists for this PMID** (created by `CC-20261003-B-REGISTRY-01`, depth `partial_fulltext_read`), so the PAPER text staged here is better applied as an amendment of PAPER 138 than as a new number; the Orchestrator decides.

## C1. Agreement with what is already recorded (my first-pass reading reproduces it)

PAPER 138 recorded, and the panels confirm: Fig 7C immunointensity p>0.05 and the plaque result resting on n = 3; Methods-versus-Results disagreement on injection count (3 vs 4); Methods n = 5 vs legend n = 10 (Fig 3); Fig 5 legend n = 5 then n = 20; Fig 5B y-axis mislabelled; pS37-TIAF1, TIAF1, TPC6A and pT181-Tau not significantly raised in the heterozygote; the patent. Hashes of g001, g005, g007 equal those of the earlier manifest (the other four figures were not in it; the folder `files/figures/PMID36498839/native/` holds all seven with the same digests).

## C2. What this reading adds or corrects (each tied to a locator in the manifest)

1. **Correction to PAPER 138's Role line.** It says the Figure 3 legend names the groups "sham" and "control" "with no Zfra group". The legend's first parenthetical reads "(control group: sham, n = 10; Zfra injection group: Zfra4-10, n = 10)" and the panels are labelled PBS and Zfra4-10; only the second parenthetical (the statistics sentence) and the Results text repeat "sham: n = 10; control: n = 10". The defect is a duplicated, mislabelled parenthetical, not a missing Zfra arm. The n = 5 (Methods) against n = 10 (legend) disagreement stands. (The legend text sits in the XML floats group, outside the body; it is read from the XML and the image of Fig 3A.)
2. **Fig 5A narrows the text and CLAIM 032's wording ("significantly worse on novel-object recognition").** Short-term bars carry no significance mark; long-term has one asterisk, over the 10-month wild-type bar; the water-maze probe has two asterisks and the learning curve asterisks at days 3 and 4. So the novel-object deficit rests on the long-term arm only (legend n = 5, band-level reading of a 750 px image), while the text asserts both. Locators f5a and het_behav (relation `text_contradicted_by_panel`; caveat: a comparison could be unannotated, I report what is marked).
3. **Fig 7C significance is not reproducible.** Read-off dots (about 3, 17, 46 against 0, 1, 1) give a pooled t of about 1.7 (df 4), p about 0.17 (my approximation from the image); the main figure prints "** p<0.001" and the enlarged Fig S4C prints "*p<0.002". With the unchanged intensity (p>0.05), the sufficiency sentence for T12 is not supported (locators f7c, s4).
4. **MPP+ arm (Fig S1 and S2, previously "acquired but not opened").** Quantified total TPC6AΔ is non-monotonic (about 100, 85, 110 (*), 85 % at 0 to 250 µM; S2: falls to about 45 % at 12 h) although the S1 caption says "dose-dependent" and the Discussion says "upregulation"; the high-molecular-weight bands of Fig 2 are band-level, two repeats, unquantified. The sturdier parts: pY33-WWOX falls to about 35 % at 12 and 24 h (n = 3, **); Aβ rises about 20 % at flagged times (the 6 h bar is flagged but lies below control). Locators s1, s2, f2.
5. **Fig S5 (antibody for the new pT12-WWOX reagent):** a ~46 kDa band in five NOD-SCID brain lysates; no knockout, phosphatase or blocking-peptide lane, though Methods claim peptide blocking "as previously described". It is the shape of CLAIM 043's "cheapest discriminating experiment is a reagent control", now for a third homemade antibody. Locators s5, ab_validation.
6. Fig 6E, not 6C, is SH3GLB2 (text label error); Fig 1C label TGF-β2 vs legend TGF-β1; Fig 5C wild type shows about 8 plaques per field, not zero. Locators f6ae, f1bc, f5c.
7. **Intervention content (the only part bearing on repurposing).** Zfra4-10 (RRSSSCK) was tested only in 3xTg-AD mice with intact Wwox, by tail-vein injection (2 mM, 100 µL; 3 or 4 weekly doses, the paper disagrees with itself), on behaviour only (novel object recognition, Morris water maze). Brains were harvested (Methods) but no treated-brain biochemistry or IHC is shown, so the mechanism sentences rest on ref [5], not on this paper's mice. No Wwox-deficient animal received Zfra. The Discussion says Zfra binds WWOX and "may lead to acceleration of the degradation of WWOX": for a residual-WWOX genotype class that is the wrong direction for a rescue lever (hypothesis; a stated possibility, not tested here). Locators f3a, f3b, f4a, f4b, zfra_wwox_deg, concl, n5, inj3m_methods, inj3m_results.
8. PubMed 2026-12-06 (abstract level; query `Zfra[Title/Abstract] AND (knockout[Title/Abstract] OR deficient[Title/Abstract] OR heterozygous[Title/Abstract])`): 2 records, this paper and a 2018 review by the same senior author (PMID 29310447, DOI 10.1177/1535370217752350, abstract only). No Zfra study in a Wwox-deficient model was found by that one string; not proof of absence.

## C3. Open premises (open_questions_map rows, by content)

Rows read in full: WO-22, IT59-Q03, RS-R6, WO-14, IT56-Q02; the substring 'chang' matched "change" throughout and was discarded. The map has **no row about Zfra, TRAPPC6A/TPC6A, TIAF1, SH3GLB2 or a peptide intervention in neurodegeneration** (searched: zfra, trappc6a, tpc6a, tiaf1, sh3glb2, 3xtg, alzheimer, novel object, mpp+, parkinson, peptide, pT12, pY33).
* WO-22 (GSK3 output raised in WWOX loss): no GSK3 readout here (pT181-Tau only, n.s.); the Discussion repeats the older GSK3β/Tau statement without data. **No change.**
* IT59-Q03 (heterozygote carrier readout, Tc-MEP): a different readout; this paper's heterozygote behaviour is same-laboratory and cannot be the independent replication CLAIM 032 asks for. **No change.**
* RS-R6 (a perturbation that suppresses a Wwox-null or hypomorph phenotype): Zfra4-10 was not given to a Wwox-deficient animal. **No change.**
* WO-14 and IT56-Q02: unrelated readouts. **No change.**
* CLAIM 043 (premise: no link measured in a WWOX-genotype neuron, none outside one laboratory): independence counts unchanged (same laboratory); none of the four `REVIVAL_TRIGGER` branches is met. Optional clause: add the pT12-WWOX antiserum (Fig S5) to the reagent-control sentence, and S1 to S5 are no longer unopened. **Premise holds.**
* CLAIM 032 (heterozygote endpoints): narrow "significantly worse on novel-object recognition" to the long-term arm (item 2); restated trigger not met.
* Possible new row (not created; no duplicate by content): "Has Zfra4-10 or Zfra1-31 been given to any Wwox-deficient animal or cell model, and does it change WWOX protein in a residual-WWOX genotype?" Decision at stake: whether a Zfra-class peptide can enter any repurposing list for the reference genotype; from this paper: tested only in Wwox-intact 3xTg mice.

## C4. Cards

`cards/` holds 62 files (card and packet for A01 to P11). Grep for zfra, trappc6a, tpc6a, tiaf1, sh3glb2, 36498839, novel object, 3xTg, Chang NS, pY33, pT12 and "aggregation cascade": **0 files**. Matches of 'peptide' and 'aggregat' (A01 PBA class, A03 chaperone, G01 lithium-GSK3, J01 glia) are other topics. **No card changes.** Outside `cards/`, ZFRA appears only as an operator-supplied example in `roadmap_v4_r14_20261020.md` (lines 102, 332, 654), in a `needs.json` label (line 6546) and in the PAPER 097 line of `census_reconciliation_it7_20261029.md` (Carvalho 2022, Zfra1-31, "outside the perimeter").

## C5. One-line answer

Nothing changes in any card or any open_questions_map row. Two corrections for registry text (PAPER 138 Role line on the Figure 3 legend; CLAIM 032 sentence on novel-object recognition), one optional clause for CLAIM 043 (pT12-WWOX antibody control; S1 to S5 now opened), and one possible new open row on Zfra in a Wwox-deficient model.

