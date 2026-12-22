# ADV-816 and ADV-817 result — the P282A control (FT-151 against ledger L1152) and the P1–P5 / P0–P5 heading

Seat: science, 2026-12-22. Read only: no current file, registry, card, manifest or portfolio edited.
Paths: `disease-models/wwox/research/discovery_ledger_current.md` (Italian lines included, searched in both languages),
`full_text_queue_current.md` (FT-151 at line 7028), `analysis/` notes, held copies under the root `files/fulltext/`.

## Item 1 — FT-151 against ledger L1152 (P282A control)

**Do they agree on what the control shows? Yes on substance, no on provenance, and the same ledger entry contradicts itself.**

- **Agreement.** L1152 (DL-MECH-047, correction of 2026-10-03): P282A allele frequency 0.0733, so about 5 × 10⁻³ homozygotes;
  "neither allele is plausibly a functional null in an organism"; "complete loss" is an overexpression-assay statement.
  FT-151: 18 homozygotes enrolled as healthy cancer-free controls, homozygous model null. Both say P282A homozygosity is common and
  compatible with health. I checked the 0.0063 / 0.0733 pair in the held Zhang supplement (`…Zhang2025_supplement/ADVS-13-e07602-s001.docx`,
  Supplementary Table: WWOX c.844C>G, P282A, 0.0733; the 0.0063 appears in the preceding row of the same table, whose variant label was not in the extracted string). Zhang's own text says both variants
  "completely abrogate" activity, in thyroid cancer cell lines by overexpression.
- **FT-151 names the wrong source set.** It says `30013442` (Su 2018), "and the other case–control cohorts", supply the counts. The held
  analysis (`analysis/q230p_therapeutic_mechanism_expansion_20260922.md` §2.2, §10.4) builds the 18 from **Cheng 2016, PMID 27655721,
  controls N = 1199, GG 10** plus **Lee 2017, PMID 28426730, controls N = 708, GG 8**. Su 2018 (30013442, controls n = 316) is credited
  only with a Hardy-Weinberg sentence. The homozygous-model null (GG vs CC OR 1.36, 0.90–2.04) is the **Yang 2018 meta-analysis, PMID 29662317**.
  None of 27655721, 28426730, 29662317 is in FT-151's paper list. Checked against held text: Lee 2017 control column reads
  CC 594 (83.9%), CG 106 (15.0%), **GG 8 (1.1%)** (`files/fulltext/PMID28426730_Lee2017_plos.pdf`); Yang 2018 reads
  "GG vs CC: OR=1.36, 95% CI: 0.90–2.04, P =0.392" (`PMID29662317_PMC5892619_efetch_20261128.xml`). **Not checked:** Cheng 2016's GG 10 and
  Su 2018's counts — not found by name under root `files/fulltext/`; the 18 therefore rests on one held table (8) plus one unheld (10).
  ADV-812's "30013442 genotype counts" inherited the FT-151 wording.
- **The same ledger entry disagrees with itself.** DL-MECH-047 line 1152 (corrected): P282A is outside the SDR and "complete loss" is an
  overexpression claim. Line 1173, the "Uncomfortable corollary (DATO)", still reads "P282A: same SDR domain, stable protein, no HSC70 — and
  function completely lost → stability and function are separable in the SDR … a demonstrated phenotype". That sentence was never corrected
  (the correction was appended to the datum paragraph only). It overstates in two ways: the SDR placement, and DATO for a loss that exists only
  in an overexpression assay on a variant carried by roughly 1 % of one Taiwanese control population as homozygotes.
- **Not verified:** the SDR boundary itself. The held Zhang PMC text contains neither "SDR" nor "Figure 1D"; the held figure files
  (`ADVS-13-e07602-g001.jpg`) are numbered differently (g001 panel D is an SBS-signature chart), so the 125–262 claim rests on the receipt
  `FTR-20261003-41124647-02` and is not re-checked here.
- **Verdict:** no conflict between FT-151 and L1152 on the control; **two repairs are owed** (a BATCH_COMMIT act, not done here): FT-151's
  source attribution, and the line-1173 corollary in DL-MECH-047.

## Item 2 — DL-MECH-011 heading "P1–P5" against a source that reads "P0–P5" (and ADV-817's homonym lead)

**The heading is not wrong, the body is not misread, and the source itself carries both ranges.** Source: PMID 42422765 (held:
`files/fulltext/PMID42422765_Obeid2026_PMC_2026-09-27.xml`; supplement `…_assets/mmc1.pdf`).

| Where in the source | Range |
|---|---|
| Abstract | "early postnatal therapeutic window **(P1–P5)**" |
| Results | "ICV injection … at daily intervals from **P0 to P5**, with at least three littermates"; "any time point between **P0 and P5**" |
| Figure 4 and Methods | main cohorts injected at "postnatal day **0–1 (P0‑P1)**" |
| Supplementary Fig S8 legend (A–D) | "at **P1-P5** (n=3-7)"; the string P0 does not occur in the supplement text; arms plotted P1, P2, P3, P5 (P4 only as bars in C, D) |

DL-MECH-011's heading "P1–P5" matches the abstract and S8; its own cited source line ("injection P1/P2/P3/P5") is S8; the 2026-09-27
correction's "P0–P5" matches the Results sentence. **Both are faithful to different parts of the primary; the primary is internally
inconsistent on whether P0 was an injection day** (Results say daily P0–P5; S8 plots no P0 arm; the main cohorts are P0 *or* P1, undistinguished).
No developmental-day error was introduced by the record. The accurate rendering is "P0–P1 (main cohorts), P1/P2/P3/P5 (timing arms)".
Consequence for scoping: nothing that depends on timing is mis-scoped by the heading; anything that says "P0 arm tested" is not supported by S8.

**ADV-817's homonym lead: half right, and it does not dissolve item 2.**
- Confirmed for the instance named: `analysis/PREREG_johannsen2018_methods_20260922.md` line 103 "I expected P1–P5 to hold" is **predictions** P1–P5
  (table at lines 94–99; §4 "If P1 ∧ P2 hold"). `analysis/tx007_window_and_ceiling_20260921.md` line 104 "A mouse P0–P5" is **postnatal days**.
- **DL-MECH-011's heading is the postnatal-day sense**, so the lead does not dissolve item 2; item 2 resolves as above.
- **Else in the repository:** "Pn" numbers predictions/priors/propositions in many files besides postnatal days — in this scan
  `recursive_reread_repudi2021_20260922.md` line 88 ("P1–P3 and P5 are predictions of absence"), `ph_k2p_sci45_20261111/verify/audit.md` line 66
  ("Priors P1-P7"), `dqp1105_row_sci42_20261110/VERIFIER_BRIEF.md` ("propositions P1–P8"), `ttype_20261107/verify/audit_t.md` line 82 ("P1-P4"),
  `ADV-545_result.md` line 123 ("ADV-539 3 (P1–P3)"), and `PREDICTIONS_ADV360_…md` where prediction row "P5" itself discusses postnatal "P5-8".
  I read the line for each of these: every instance is disambiguated by its own context, and **I found no record where one sense was read as the
  other.** The risk is latent (a search for "P1–P5" returns both senses), not an observed error. 546 files contain some "P?–P?" range; I
  classified only the small files above by their lines, not all 546.

## What this decides

- Item 2 closes as "heading faithful, source inconsistent"; no timing re-scope is owed. ADV's "P0–P5" premise was the Results-text range, not
  a measured arm range, which is the distinction DL-MECH-011's own correction already draws ("ages tested, not a measured window").
- Item 1 closes on substance; two record repairs are owed (FT-151 attribution; DL-MECH-047 line-1173 corollary).
- Counterpart of ADV-812: its "not checked" flags were warranted for FT-151 and not needed for the heading's day count.

## Paste line for RP-015

`ADV-816/817 (2026-12-22): P282A control — FT-151 and ledger L1152 agree (common homozygotes, not an organism null) but FT-151 credits 30013442 for counts that are Cheng 2016 (GG 10) + Lee 2017 (GG 8, verified), OR 1.36 is Yang 2018; DL-MECH-047 l.1173 still says "same SDR, function completely lost (DATO)" against its own 10-03 correction. DL-MECH-011 "P1–P5" is faithful to abstract and S8; the source itself says P0–P5 in Results and P0‑P1 for main cohorts; no P0 arm in S8. "Pn" = predictions in ~6 other files, no observed conflation.`

## Coverage and limits

Read: DL-MECH-011 and DL-MECH-047 entries, FT-151, ADV-812 result, the held PMC XML of 42422765 (searched for P-ranges), mmc1.pdf S8 legend, Zhang XML and
supplement (searched), Lee 2017 and Yang 2018 held copies (targeted lines), the two analysis files ADV named. Not opened: Cheng 2016, Su 2018 (not held),
the Zhang figure carrying the SDR boundary. No receipt recorded (targeted verification, no complete read). Scratch files in job tmp only.
