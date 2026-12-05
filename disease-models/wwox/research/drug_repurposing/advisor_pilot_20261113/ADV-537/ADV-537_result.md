# ADV-537 result: two generator repairs (fused link label, pending cards) and wording of three live cards

Date 2026-12-05. Reader and editor: one SCI window (no mandate, no delegate, no spend, no outside contact; own worktree, branch `worktree-sci-adv537`).
Predictions fixed before any edit: [`PREDICTIONS_before_change.md`](PREDICTIONS_before_change.md).
Baseline = `repurposing_view.py package --pages-out` on main bf718bfa5 (Compound Analyses section sha256 `1cecad0c5ce1088ccbfc30dd9a6a50a8dc58588eb274078402497996cc556d93`, 476,809 bytes, 242 cards: equals the live hash named in ADV-536).
New build (this branch, same main): sha256 `9d978b7fba206898ff398896f1ccedb2f5de4212c1e9c4c32bc1aacd9a34bc4e`, 476,175 bytes, 242 cards ([`LOG_section_check_base_vs_new.txt`](LOG_section_check_base_vs_new.txt)). **The expected deploy hash is the one recomputed after landing (section "Landing" at the end); this value holds only for a main that equals bf718bfa5 plus this change.**
No dose, regimen, mg/kg, concentration or exposure figure of any drug is added or kept on a card or in this file; paper durations of supplementation are described as "early" and "later" time points.

## Headline

| | Result |
|---|---|
| (A) fused label | Fixed in `lead_sentence()`: a link at the very start of a register line is a heading, so its label is dropped and the text after it is kept only when it holds a sentence. 7 cards change, as ADV-536 listed. **Not the literal "cut at the first link"**: that would have emptied hydroxocobalamin and nicotinamide riboside, whose first link is followed by 6 and 10 sentences, i.e. deleted their content and not only the label. |
| (B) pending cards | Fixed in `pending_card()`. Four cards change, not three: carbenoxolone, ifenprodil, NBQX **and traxoprodil** (row V08; same code path; its next test is one sentence so it only gains the row's own fields). Carbenoxolone is repaired by (B) itself; the fallback was not needed. |
| (C) wording | NR, hydroxocobalamin and D-mannose reworded; every added clause re-opened in its source (table below). Three of ADV-536's proposed clauses were dropped or changed because the source did not support them (SCG "embryos", "four of six", "all 18 regions"). |
| (D) rebuild | 242 cards; exactly 12 cards change = the 7 of (A) + 4 pending of (B) + D-mannose (hydroxocobalamin and NR are in both sets). 0 unreviewed dosing hits. Tag, title, strand and role identical on all 12. Link targets identical except the 4 pending cards, which gain one same-page link (below). |
| (F) PMID rule | 222 of 242 cards print no PMID before this change, 219 after. Under "every source-bearing sentence of a card carries a PMID" all 242 fail. |

## (A) Generator 1: the diff and the test

`framework/scripts/repurposing_compound_analyses.py`, new function used by `programme_cards` in place of `re.split(r"\s+\[", body, maxsplit=1)[0].replace(" · ", "").rstrip()`:

```python
def lead_sentence(body: str) -> str:
    opening = re.match(r"\[[^\]\n]+\]\([^)\s]+\)", body)
    rest = body[opening.end():] if opening else body
    lead = re.split(r"\s+\[|(?<!\s)\[(?=[^\]\n]+\]\()", rest, maxsplit=1)[0].replace(" · ", "").rstrip()
    if opening:
        lead = lead.lstrip(" ·,;:–-")
        if not (len(lead.split()) >= 3 and re.search(r"[.!?]", lead)):
            return ""
    return lead
```

The cut also accepts a link with no whitespace before it (a link written directly after a word, with a space missing). Lines that do not start with a link behave as before.
Two explanations tested (see predictions): A cut position (confirmed: all 7 lines begin with `[`; ADV-536 and `LOG_cards_starting_with_link_label.txt`), B intended heading (rejected: no test, register note or document asks for the label on the card, and five of the seven print only a label list).

Effect on the 7 (old first block -> new; full text in [`LOG_compare_cards.txt`](LOG_compare_cards.txt)):

| Card | Old first block | New |
|---|---|---|
| ascorbic_acid | "Exposure and formulation ·" | no first block (the register line is a list of links; the labels stay as the dossier links) |
| oxcarbazepine | "Pediatric subgroup data and reopening criteria and" | no first block |
| squalene | "Conversion and human positive control and" | no first block |
| valproate | "Clinical attribution and reopening criterion." | no first block |
| taurine | "Native-chloride firing," | no first block |
| hydroxocobalamin | "Paired propionate and transcript comparison MTR, MTRR, ..." | first sentence starts "MTR, MTRR, ..." (then reworded in (C)) |
| nicotinamide_riboside | "Oral exposure and conditions to reopen NMNAT2 decreases ..." | first sentence starts "NMNAT2 RNA decreases ..." (then reworded in (C)) |

Group, strand, role and link targets of the 7 are identical (the group is read from the register label and the lead; no group pattern matches a label word). **Flag, not repaired:** the taurine register line makes its three links the subject of the sentence ("[...], [...] and a [...] leave a developmental trial unsupported. Reopen for ..."); the card showed only "Native-chloride firing," before and shows no finding now, and its reopen sentence was never shown. That is a register-wording matter (the line should state its finding in text), outside this assignment.

Regression test, in the generator's own test file (no new harness): `test_a_register_line_that_opens_with_a_link_never_leaks_the_label_into_the_first_sentence` in `framework/scripts/test_repurposing_compound_analyses.py` (heading plus sentences, a list of links, a link followed by "and", a link with no whitespace before it, a plain line). It FAILS on the old generator (`'Paired comparison Gene RNA is lower ...' != 'Gene RNA is lower ...'`) and passes on the new one.

## (B) Generator 2: the diff and the test

New `pending_card(label, item)` replaces the inline `dict(... question=text(next_test) ...)` in `load_cards`. It builds, from the compound_view row that names the compound:

- "Why it matters": "<Name> is named in the investigation row "<label>". <action> <rationale>" (the card's title is named in the first words; a row can name several compounds, which is why the sentence says which one the card is titled with);
- "What is still uncertain": the row's `counter`;
- "What would move it forward": the **first sentence** of `next_test`, after stripping working-log tags (`[IT45]`, `[IT46 audit]`, `[SCI49 update 3]` ...: regex `\[(?:IT|SCI|HE|ADV)[ _]?\d...\](?!\()`) and the placeholder "a repository record (not included in this package)";
- a same-page link "Full investigation row" to `#cv-<item_id>` (new optional card key `row`, rendered in `render_card`).

Not shown: `open_premise` and `moves` (the assignment names label, action, rationale, counter and the first sentence only). A row with only a `next_test` (the existing test's case) keeps the old behaviour: that sentence is the card.

**The moved text is not deleted and needs no new note.** The row's complete fields, including the 745-word `next_test` of V10, are on the same page in the compound list (`id="cv-V10"`): the page holds "Nominate nothing before a Ba2+- or XE-991..." twice and "SCI49 update 3" four times outside the Compound Analyses section, in the base build and in the new build alike (counted on both). The card now points to it. So "the linked note" is that row, and no dated section was added anywhere.

Two explanations tested: A omission (confirmed: only V10 and V19 exceed 100 words in the 21-row table, 745 and 198; the other pending rows are 15 to 29 words), B design (not supported: the existing test only asserts that a short next test appears).

Effect, old -> new (first block; full text in the LOG):

| Card | Old (the whole card) | New |
|---|---|---|
| carbenoxolone | 773 words, one box: "Nominate nothing before a Ba2+- or XE-991-sensitive difference current ..." followed by tags and five "repository record" placeholders | 111 words, three boxes. "Carbenoxolone is named in the investigation row "Kv7 opening and gap-junction block: abstain". Opening of Kv7 channels, or block of connexin and pannexin channels, proposed in earlier readings. A response would not show a defect of the target in these cells." / uncertain: "Smaller cells with a seal leak, and effects on synaptic currents seen in culture, would give the same observations." / next: the first sentence of V10's next test |
| ifenprodil | 29 words: next test only | 85 words: row label, action, rationale, counter, first sentence of the next test (its second sentence is in the row) |
| NBQX | 26 words | 123 words, same structure; the row is a four-compound row, and the sentence says "NBQX is named in the investigation row "AMPA/kainate block arm: a pair of two mechanisms"" |
| traxoprodil (not named in the assignment) | 1 sentence | row label, action, rationale, counter and the same one-sentence next test |

Residual faults of the new cards, flagged and left alone because they are the row's own words: the carbenoxolone next-step sentence is one 49-word sentence chained by semicolons; the traxoprodil rationale refers to "V02 and V05", internal row labels that mean nothing to a reader (same text is on the page in the compound list).

Regression test: `test_pending_card_shows_the_rows_own_fields_and_one_sentence_of_the_next_test_without_working_log_tags` (same file): a V10-shaped row with tags and a repository-record placeholder in three paragraphs; asserts the five shown fields are present, the tags, the placeholder, the later paragraphs, `open_premise` and `moves` are absent, the same-page link exists, and a bare row keeps its old behaviour. FAILS on the old generator, passes on the new one.

## (C) Wording: every clause re-opened in its source

Register lines edited in `continuous_compounds/README.md`: hydroxocobalamin, nicotinamide riboside chloride, D-mannose (one line each; links untouched). "Opened" = the body text of the paper or the primary data file, read in this window on 2026-12-05 (Europe PMC full-text XML or E-utilities PMC XML, saved outside git; the two Wiley/ASBMB items below are marked). PMIDs resolved with the PubMed ID converter: 35712340, 42051565, 36717752, 24407290, 41858901, 39352636, 36287209, 29685734, 42523332, 42071286; 33914858 by a PubMed search and the registry receipt.

### Nicotinamide riboside (first block)

| # | New clause | Replaces | Source and locator (opened) |
|---|---|---|---|
| N-1 | "NMNAT2 RNA decreases in three WWOX bulk profiles (mouse cortex, mouse hippocampus, human organoids)." | "NMNAT2 decreases in three WWOX bulk profiles." (label also dropped by (A)) | `nicotinamide_riboside/bulk.tsv`, NMNAT2 rows: GSE158682 mouse cortex 4 control and 3 knockout libraries, 46.5 to 39.4 TPM; GSE158681 mouse hippocampus 2 and 3, 35.4 to 29.6; GSE156243 human organoids 2 and 4, 53.0 to 31.9 CPM. RNA only. |
| N-2 | "... favor nicotinamide recycling (PMID 29685734)." | same sentence, PMID added | Liu et al., Cell Metab 2018, PMC5932087, Results on tissue labelling, Fig. 7e: "In the brain, we detected only M+1 NAD, indicating a reliance on circulating NAM". |
| N-3 | "In a spectroscopy study of healthy adults given oral NR (PMID 41858901), whole-blood NAD rose in all six at the early time point while the occipital-lobe NAD signal did not rise at group level; the authors report a measurable cerebral increase at the later time point." | "Matched human blood and brain responses differ by time and reference signal." | PMC12996706 (iScience 2026), stage 1 Results: blood NAD individual increases between 96% and 211% (Fig. 2A, B, n = 6); "Cerebral NAD levels, monitored by 31P-MRS, showed no significant increase at the group level over time (LME, p = 0.90, Figure 2C)"; Methods: signals averaged over the whole occipital lobe; summary: "Cerebral NAD levels increased measurably after four weeks of treatment". **Dropped:** ADV-536's "four of six" (it rests on Data S4, which I did not open) and the "reference-dependent" clause (reference choice is the project's reanalysis, not the paper's). |
| N-4 | "In mice carrying two human NMNAT2 disease variants (PMID 36287209), SARM1 activation (cADPR) was raised in both the femoral and the sural nerve, but activated CD68-positive macrophages were raised only in the femoral nerve." | "In a partial NMNAT2-deficiency model, two nerves with SARM1 activation diverge in macrophage responses." | Dingwall et al., JCI 2022, PMC9711884, Results after Fig. 6G, H (4-month-old mice): "both nerves exhibited robust SARM1 activation"; "Femoral nerves ... had elevated numbers of activated CD68+ macrophages ...; in contrast, the sural nerves ... had comparable levels". Mouse: Nmnat2 V98M/R232Q; the two variants are those of the paper's affected people (Abstract). |
| N-5 | "In neuronal Wwox knockout mice at postnatal day 17, myelinated callosal axons were 3.5- to 4-fold fewer than in controls (PMID 33914858)." | "WWOX callosal data count myelinated profiles." | Repudi et al., Brain 2021 (held operator-supplied text, `files/fulltext/PMID33914858_Repudi2021_Brain_operator_supplied.txt`), Results: "substantial reduction (3.5-4-fold) in the number of myelinated axons in the corpus callosum" at P17; Fig. 5A, B legend (n = 3 per genotype; S-KO is the neuronal deletion, title "Neuronal deletion of Wwox"). |
| N-6 | "In mouse hippocampal nuclei, from one deposited count matrix per genotype, NMNAT2 RNA is lower relative to all four measurable neuronal markers in both excitatory and inhibitory nuclei." | "In pooled hippocampal neurons NMNAT2 declines relative to all four measurable neuronal markers in both classes." | `axon_markers.tsv` (ratios of ratios 0.585 to 0.808 excitatory, 0.547 to 0.938 inhibitory; not printed). GEO GSE158684 supplementary listing (ftp.ncbi.nlm.nih.gov, 2026-12-05): one `ctrl_filtered_matrix` and one `ko_filtered_matrix` file. **"Pooled" dropped**: the series record lists eight hippocampus samples (S_Ctrl1 to 4, S_KO1 to 4) and does not say how the deposited matrices were assembled, so I state what the files are (one matrix per genotype) and not how they were made. (The GEO series page itself returned a reCAPTCHA challenge page to a plain request; the E-utilities summary was used instead.) |
| N-7 | "In superior cervical ganglion cultures from newborn mice with sub-heterozygous NMNAT2 (the paper's term), NR added to the culture raised NAD in the cell bodies and lowered it in the neurites; removing SARM1 raised neurite NAD instead (PMID 39352636)." | "In a severe endogenous NMNAT2 hypomorph, direct NR raised somatic NAD and lowered neurite NAD; removing SARM1 reversed the neurite response." | Antoniou et al., Mol Neurobiol, PMC11790816: Results "NR administration caused NAD to decline significantly in neurites with sub-heterozygous NMNAT2 expression (Fig. 5e)"; "the cell bodies of Nmnat2gtBay/gtE SCG cultures showed increased NAD when supplemented with NR"; "In Nmnat2gtBay/gtE neurites lacking SARM1, NAD levels were increased following NR administration (Fig. 5f)". Methods: "SCGs were dissected from P0-P3 mouse pups". |

**Correction of ADV-536:** its fix N-3 asked to add "(three to four embryos per comparison)". The source does not support it: the superior cervical ganglia come from newborn pups (P0 to P3; the embryos, E13 to E14, are the dorsal-root-ganglion cultures), and the legends print "n = 4" and "n = 3" without a unit. The clause was dropped, not weakened. (Its table row said "mouse embryonic superior cervical ganglion explants": that is the error.)

### Hydroxocobalamin (first block)

| # | New clause | Replaces | Source and locator (opened) |
|---|---|---|---|
| H-1 | "MTR, MTRR, MMAA and MUT/MMUT RNA are lower in all three untreated WWOX datasets (mouse cortex, mouse hippocampus, human organoids); the human-organoid MTR and MTRR differences are small." | "Paired propionate and transcript comparison MTR, ... RNA decrease across three untreated WWOX datasets." | `hydroxocobalamin/bulk.tsv` 12 cells, same three accessions and library counts as N-1: all 12 means lower; human organoids MTR 11.59 to 11.29 CPM (-2.6%) and MTRR 7.86 to 7.30 (-7.1%) against -24% to -46% for MTR and MTRR in the mouse cells (cortex -24% and -46%, hippocampus -26% and -31%). |
| H-2 | "Only MMAA also decreases, by about 46% in each class, within both excitatory and inhibitory mouse hippocampal nuclei (one nuclei count matrix per genotype)." | "... within both excitatory and inhibitory nuclear pools." | `hydroxocobalamin/cell_types.tsv`, GSE158684 (Mus musculus): Mmaa excitatory 42.5 to 22.9 CPM (-46.1%), inhibitory 41.2 to 22.4 (-45.6%). Matrices: as N-6. |
| H-3 | "In a published WWOX child (PMID 35712340) vitamin B12 was reported high and urine organic acids were reported normal." | "... total vitamin B12 was reported high." | Cureus 2022, PMC9193507, Case presentation and Table 1: "25-OH vitamin D and vitamin B12 levels were high"; "normal levels of urine organic acids". One child. **"total" dropped**: the paper does not say which assay. |
| H-5 | "In nine children with early-onset cblC disease treated with injected hydroxocobalamin plus betaine plus folinic acid (PMID 42051565; the project's count from the authors' Data S1), both plasma methylmalonic acid and total homocysteine were lower than at diagnosis in 8 and within the authors' reference interval in none at the final paired sample; the authors report that these markers correlate poorly with disease progression or with hydroxocobalamin dosing." | "In a pediatric cblC comparator, both metabolites declined in 8/9 children and both were within reference in 0/9 at final paired sampling." | Selvanathan et al., JIMD Rep 2026, PMC13120851: Abstract and Introduction ("standard-of-care treatment (hydroxocobalamin, betaine, and folinic acid)"; "plasma MMA and tHcy never normalize in early-onset forms"); Key Points ("Current biomarkers ... correlate poorly with both disease progression and hydroxocobalamin dosing"); cohort of 10 children, 9 with longitudinal data. **8 of 9 and 0 of 9 reproduced** by re-running the project's `cblC_compare.py` on the paper's Data S1 (held `selvanathan_s1.xlsx`) with a stand-in xlsx reader (`verify_xlsx_shim.py`, because `openpyxl` is not installed here): final visit 9 children, 8 both lower, 0 both within reference; first visit aged 181 to 303 days: 9, 8, 0. |
| H-6 | "Two fibroblast lines with very low MMAA expression (MMAA RNA 0.11 and 0 on the authors' scale, below all 19 unaffected lines) raised propionate incorporation 2.5- and 4.9-fold with hydroxocobalamin (PMID 36717752)." | "Two low-MMAA fibroblast lines respond to hydroxocobalamin" | Forny et al., Nat Metab 2023, PMC9886552: Results ("two with very low MMAA expression, confirmed by complementation analysis"; Extended Data Fig. 2c: propionate incorporation with and without hydroxocobalamin). Source Data, phenotypic table: MMA206 ratio 2.53, MMA209 ratio 4.85. Source Data transcriptomics, row ENSG00000151611 (MMAA): MMA206 0.1125, MMA209 0; the 19 unaffected lines (`flux_expression.tsv`) range 0.664 to 2.067. Supplementary Table 1: MMA206 "cblA by complementation", MMA209 unamplifiable MMAA cDNA. **Replaces ADV-536's "0 to 17% of the control range"**: the printed values and the minimum are stated instead of a derived percentage. |

### D-mannose (first block)

| # | New clause | Replaces | Source and locator |
|---|---|---|---|
| M-1 | "In human fibroblasts, 25 to 30% of N-glycan mannose came directly from added mannose, and 80% in fibroblasts deficient in phosphomannose isomerase (PMID 24407290; abstract only); these are fibroblast data, not WWOX or neural data. The tracer and developmental controls are designed to separate carbon substitution, precursor turnover and Golgi processing." | "The tracer and developmental controls distinguish ..." | Ichikawa et al., J Biol Chem 2014, PMC3945336. **Abstract depth only**: the PMC body is not retrievable here (the E-utilities record carries the abstract and no body; the Europe PMC route returned a server error). The abstract says: "Normal human fibroblasts normally derive 25-30% of their mannose directly from exogenous mannose, whereas MPI-deficient CDG fibroblasts ... secure 80% of their mannose directly." ADV-536's "and mouse" is not in the abstract and was not printed. The card marks the depth. |
| M-2 | "In one human fetal left hemisphere at 20 weeks (PMID 42071286), SV2A N498 and N573 were quantified across 18 regions as peptides measured after glycan removal, so they serve as detectability controls and not as measures of which glycoform a site carries." | "SV2A N498 and N573 are detectable human fetal glycopeptide controls." | Bandiera et al., J Anat 2026 (atlas), PMC13399142: Methods 2.1 ("The left hemisphere of a human fetal brain ... at 20 PCW"), 2.7 (sialylated N-linked glycopeptide enrichment, then "PNGaseF ... and Sialidase A" deglycosylation), Results 3.7 and Fig. 6e ("two of which we quantified in this study; at Asparagine 498 and Asparagine 573"). **"Detected in all 18 regions" dropped**: it comes from the project's join of the public tables, which I did not re-run. **Correction of ADV-536:** the atlas has a PMID. ADV-536 searched PubMed by title words and found none; the DOI 10.1111/joa.70170 resolves to PMID 42071286 and PMC13399142 in the converter and in Europe PMC. |
| M-P (premise sentence) | "In one preprint (PMID 42523332; not peer reviewed), siRNA knockdown of WWOX in cultured cells (RPE1 in its supplementary panels) reduced coatomer COPB2 colocalisation with the Golgi and raised surface HPA lectin binding (Fig. 5C)." | none: the card had no WWOX link | Aragon-Ramirez et al., bioRxiv 2026, PMC13405132: Results ("we knocked it down using siRNA") and Fig. 5C legend ("WWOX KD significantly reduces the colocalization of COPB2 with GALNT2-positive Golgi membranes and increases plasma membrane HPA binding ... n = 30 cells"); the supplementary legend names RPE1 cells. The Fig. 5C legend does not name the cell line, hence the wording. "Non-neural" (the dossier's word) is not printed because the paper does not say it. |

PLXNB2 N844 (M-3 of ADV-536; no fix was proposed) and the reopen-threshold sentence are unchanged.

## (D) Rebuild and checks

Commands: `repurposing_view.py package --pages-out <empty dir>` on main bf718bfa5 (base) and on this branch (new); `ADV-464/section_check.py base new`; `ADV-537/compare_cards.py base new`; `ADV-476/dose_scan.py <new> --reviewed ADV-476/reviewed_nondosing.txt`.

- 242 cards before and after; added none, removed none; **12 changed**: ascorbic_acid, carbenoxolone, d_mannose, hydroxocobalamin, ifenprodil, nbqx, nicotinamide_riboside, oxcarbazepine, squalene, taurine, traxoprodil, valproate. Assignment's expectation (7 + 3 + 3 with two shared = 11) plus traxoprodil.
- Tag, title, strand and role identical on all 12. Link targets identical except one added same-page link on each of the 4 pending cards (`#cv-V10`, `#cv-V02`, `#cv-V03`, `#cv-V08`); no link dropped or edited ([`LOG_compare_cards.txt`](LOG_compare_cards.txt)).
- Dose scan on the new build: **TOTAL unreviewed dosing hits: 0** | reviewed non-dosing hits: 5 | files scanned: 42, identical to the base build ([`LOG_dose_scan_new.txt`](LOG_dose_scan_new.txt)).
- The full 745-word V10 row is still on the page outside the section (counts identical in both builds).
- Tests (final lines): `framework/scripts/test_repurposing_compound_analyses.py` -> `Ran 6 tests ... OK` (4 old plus the 2 new; both new tests fail on the old generator); `framework/scripts/test_repurposing_view.py` (complete run) -> `Ran 241 tests in 1019.481s` / `OK`; `test_repurposing_view_i18n.py` -> `OK`; `repurposing_view.py check` -> `view is current (full, it)` and `view is current (shareable, en)`.
- Cost (session_model_census.py --json, own project folder, taken before landing): 150 turns, all claude-sonnet-5-5, effort high; cache_creation 257,783; cache_read 24,800,667; output 103,411 tokens; peak context 268,488; no delegate, no spend. A pgrep-by-name wait I wrote matched its own command line and had to be stopped (the router's rule: wait by PID).

## (F) Flag only: PMIDs on cards (not decided here)

[`pmid_rule_count.py`](pmid_rule_count.py) on both builds ([`LOG_pmid_rule_base.txt`](LOG_pmid_rule_base.txt), [`LOG_pmid_rule_new.txt`](LOG_pmid_rule_new.txt)); a PMID is a PubMed link or the text "PMID <digits>" on the card.
- Cards with no PMID anywhere: **222 of 242 before, 219 after this change** (the three reworded cards now print one or more).
- Under "every source-bearing sentence of a card carries a PMID" (sentences of four words or more in the visible boxes and the collapsed paragraph): **242 of 242 fail**, including the 23 that print a PMID (the best, amlexanox, carries one on 1 of 10 sentences).
- Reading it as "at least one PMID per card" the count is 219; as "per sentence" it is 242. A rule between the two (for example one PMID per cited paper or per numeric claim) needs an operator decision on what "source-bearing" means; ADV-536 found the same 20-card population and that all 20 had already been read blind or repaired.

## Predictions scored (fixed in `PREDICTIONS_before_change.md`)

Confirmed: the label is glued by the cut position (explanation A); a literal cut would empty hydroxocobalamin and NR; five of the seven lose their first box and two lose only the label; groups and links unchanged; four and not three pending cards change; the full 745-word row is already on the page so no new note is needed; the first sentence of V10's next test is cut correctly; the other 230 cards are byte-identical. Wrong or incomplete: I predicted the fetal atlas would have no PMID (it has one, 42071286); I predicted the dossier-only papers would fail verification, and the real failures were three narrower clauses (SCG "embryos", "four of six", "all 18 regions"), with Forny, Ichikawa (abstract level) and the atlas otherwise holding. (F): predicted about 220 fail the card-level rule (219) and all 242 the sentence-level rule (242): confirmed.

## What this does not show (limits)

- One reader, one window, no second reader and no delegate (the assignment allowed none). Every printed clause was checked against a source I opened, but a check by the same reader that wrote the clause is not an independent verification; a blind re-read of the three cards against their sources is the next audit if one is wanted.
- Ichikawa is abstract depth; the 25 to 30% and 80% figures are the abstract's. Data S4 of the spectroscopy paper and the atlas tables were not opened. The "46%" and "small" differences are the project's arithmetic on the project's tables of GSE158682, GSE158681, GSE156243 and GSE158684, not the papers' statements.
- The GSE158684 series page returned a bot-challenge page to a plain request; the series summary came from E-utilities and the file listing from the NCBI FTP index.
- The generator rule keeps a text after a leading link only when it holds three words and a sentence mark; a register line whose first link is followed by a short sentence of fewer than three words would lose it. None of the 242 does.
- `openpyxl` is not installed in this environment; `verify_xlsx_shim.py` reads the xlsx with the standard library for the two workbooks used.

## Validation rule (for ADV)

- Decision named: whether the ten live cards of ADV-536 can go to the next deploy, and the expected section hash.
- Minimum useful result: two generator fixes with tests, three reworded cards with every clause sourced, a rebuild that changes only the named cards, the hash. Delivered.
- GO action: deploy the landed main; expected Compound Analyses section: 242 cards, sha256 in "Landing" below; open `#analysis-carbenoxolone` (title, "Why it matters" names carbenoxolone, no tags, a "Full investigation row" link that opens the row) and `#analysis-hydroxocobalamin`, `#analysis-nicotinamide_riboside` (no label glued to the first sentence, PMIDs printed).
- NO-GO consequence: the live page keeps a card titled carbenoxolone that never mentions it and prints internal working-log tags, and seven cards that open with a link label.
- Inconclusive use: the generator findings and the 12-card diff stand independently of the wording; if any single wording clause is contested, the register line can be reverted alone (the ten other cards do not depend on it).

## Landing

Rebuilt after merging development/main 3bc591a9c (ADV-538 files only; no register or generator change): Compound Analyses section sha256 `9d978b7fba206898ff398896f1ccedb2f5de4212c1e9c4c32bc1aacd9a34bc4e`, 242 cards, the same 12 changed. The landing commit and its gate result are given in the chat message to ADV; if main moves a register or generator line before the deploy, recompute with `repurposing_view.py package --pages-out <empty dir>` and `ADV-464/section_check.py`.
