# OUTPUT_READER: blind read of the ADV-428 adjudication

Hypothesis level. No treatment guidance, no dose. Inputs read: the two named files only. Labels: I = INPUT_ADJUDICATION.md line, C = INPUT_CITED_LINES.md line (the cited-lines file's own L-numbers, prefixed by the short source name). "Cited lines only" means a claim that rests on text the cited-lines file does not show is CANNOT CHECK, even if it is plausible.

## 1. What the adjudication concludes (5 lines)

1. The census sentence ("allele-agnostic, 100 percent by mechanism") and the ADV-412 sentence ("never tested on a mutant-protein background") answer different questions (reach by mechanism, against evidence obtained on a null background). Neither is called false, and the sources cannot decide whether a residual product lowers the function of an added copy.
2. The wording "never tested on a mutant-protein background" is called too strong and superseded. Replacement was applied to SCAR12 (G372R homozygous) organoids and lowered event rate, amplitude and active regions.
3. That arm cannot test interference, because G372R product is said to be "barely detectable" (other organoids, 2021, unquantified). Replacement on an abundant-product background (P47T class) has no datum, and no direct WWOX interference evidence exists (only engineered or speculative dominant-negative items).
4. No cell of the ADV-423 row L02 moves. Seven non-deletion cells stay C, one cell gains an in-class datum, and the in-class count goes from 3 (4.8 percent) to 4 (6.5 percent).
5. The settling measurement is the already-held ledger experiment -07, abundant-product class first. It cannot ride on ADV-414. A GO/NO-GO rule is given (section 6) for re-coding L02 cells and for the replacement brief wording.

## 2. Claim-by-claim check

### Section 1 numbered claims

| # | Claim | Verdict | Line or sentence used |
|---|---|---|---|
| 1a | Census = reach by mechanism | SUPPORTED | census L252: "by mechanism its addressable share is 100 % of patients"; L376 repeats it |
| 1b | ADV-412 = evidence from a null background | SUPPORTED | ADV-412 L20 ("for the null-like class replacement is the only strategy with a held in-vivo rescue"); ledger L504-505 |
| 1c | Join (residual product lowers an added copy) has no WWOX datum either way | PARTLY SUPPORTED | ledger L504-508 and "nobody has tested it" (L497) support the gap as of 2026-09-27. The PubMed and held-file searches behind "none in either direction" are not shown (CANNOT CHECK) |
| 1d | "Neither is contradicted" | PARTLY SUPPORTED | It sits uneasily with claim 2, which calls the ADV-412 absence wording "superseded". ADV-412 L20 does say "never tested" (scoped to missense alleles), and the adjudication says an in-class arm falsifies it. Internal tension in wording |
| 2a | SCAR12 organoids received AAV9-SynI-WWOX against EGFP | SUPPORTED | ADV-140 L14 |
| 2b | Those organoids are G372R/c.1114G>C homozygous | PARTLY SUPPORTED | tx007 L136: WPM S and WPM D "both c.1114G>C homozygous". ADV-140 L48: "SCAR12 = WPM S and WPM D" (from EV10/EV12) but the same line says "The AM legend does not say which lines enter Fig. 6". The identity of the Fig 6 organoids is inferred through the SCAR12 label. The p.Gly372Arg and "SDR missense" labels are not in any cited line (CANNOT CHECK) |
| 2c | Event rate 0.075 to about 0.003, ****, organoids 6 and 8 | SUPPORTED | ADV-140 L24, L17 |
| 2d | Mean amplitude 0.061 to 0.013, *** | SUPPORTED | ADV-140 L29 |
| 2e | 0.013 is "below the untreated wild type 0.023, unbracketed" | PARTLY SUPPORTED | L27/L28 read literally ("SCAR12 vs WT: 0.023 vs 0.061") give SCAR12 = 0.023. The adjudication's reading (WT = 0.023) is the only one consistent with the L29/L30 baselines (0.061, 0.069), so it is probably right, but the cited lines do not state the order. "Unbracketed" is not in a cited line. ADV-140 L17 says values are bar readings with error "about 2 axis units". The axis unit is not given, so a 0.010 gap (0.013 against 0.023) may be inside reading error |
| 2f | Active regions 100 to about 60, * | SUPPORTED | ADV-140 L35 |
| 2g | G372R protein "barely detectable" by immunofluorescence in homozygous organoids; Steinberg 2021; unquantified | NOT SUPPORTED by the shown text / CANNOT CHECK | lysis census L81 shows G372R, forebrain organoids, "n=2 affected homozygotes vs n=2 heterozygous parents", fixed permeabilised sections. The phrase "barely detectable", the word "unquantified", the paper name and any immunofluorescence result are not in the cited line, which is truncated. This is the premise on which the whole "datum cannot test interference" argument rests |
| 2h | "What was tested is replacement on a barely-detectable-product background" | NOT SUPPORTED as stated | It transfers a 2021 observation in other organoids (family of n=2 and n=2) to the 2026 Fig 6 lines. Whether they are the same patients is not in any cited line. Barely detectable by immunofluorescence is not the same as absent, and "cannot show interference" is stronger than the premise |
| 2i | "No interference signal is visible in these three readouts" | PARTLY SUPPORTED | Nothing in the cited lines shows an interference signal. But there is no vector-matched wild-type arm (ADV-140 L14) and no null-background arm in the same experiment, so "visible" has no reference. An observation could not have shown one. The WOREE response (ADV-140 L25, L30, L36) is similar or smaller than the SCAR12 response, but WOREE products are called unmeasured (P2), so no comparison is possible |
| 2j | Replacement on an abundant-product background (P47T class) has no datum | CANNOT CHECK | P47T is not in any cited line |
| 3 | (a) Interference evidence in WWOX: none direct; items artificial or speculative | PARTLY SUPPORTED | Cited abstract facts: PMID 14526170 "possibly functioning as dominant negative inhibitors"; PMID 12514174 dominant negative WOX1 blocked p53-mediated apoptosis. Both fit "speculative" and "engineered". The count and the other items are not shown |
| 4 | (b) Precedents thin and indirect; partial correction depends on cell type, expression level and timing, not interference | PARTLY SUPPORTED | Abstract fact for PMID 27629717: low-expression construct corrected motor deficits, 3- to 8-fold higher did not (expression level). Abstract fact for PMID 27289174: 8 of 9 prevented or halted, 7 treated presymptomatically (timing, loosely). "Cell type" and "benefit tied to the interval before expected onset" are not in the cited facts |
| 5 | (c) A-only count of L02 goes 1 to 8, total A 11 to 18, reach unchanged at 8; moves 0 | PARTLY SUPPORTED | ADV-423 L52: L02 "reach 8", DEL A, and NSN, NSE, FS, SPL, MWW, MSD, OTH all C, so 1 A and 7 C and 1+7 = 8 are consistent. The matrix total of 11 is not in a cited line (CANNOT CHECK); 11+7 = 18 is arithmetically fine |
| 6 | (d) Cannot ride on ADV-414 | SUPPORTED | ADV-414 L9: "not ask the laboratory to ... study a mutant other than the null". "Cheapest" and "none holds an abundant-product line" CANNOT CHECK |

### Section 4 table rows

| Row | Verdict | Line or sentence used |
|---|---|---|
| DEL: A to A | SUPPORTED | ADV-423 L52 "Only DEL coded A" |
| NSN: C to C, "NMD never assayed; a product may exist" | SUPPORTED | ADV-423 L52 ("NMD was never assayed") |
| NSE: C to C, "escaped truncated product possible; nothing measured" | PARTLY SUPPORTED | L52 gives C for NSE. The stated reason is not in the cited lines, and L52 gives a different reason (replacement untested on a mutant-protein background) |
| FS, SPL, OTH: C to C, "product unmeasured" | PARTLY SUPPORTED | Same: C is supported (L52), but the "why" differs from L52's reason |
| MWW (P47T class): C to C, "abundant product, no replacement datum" | CANNOT CHECK (coding C supported by L52) | The abundant-product description of MWW is not in a cited line |
| MSD (G372R class): C to C with an in-class datum added | PARTLY SUPPORTED | The datum exists (ADV-140 L24, L29, L35; allele through tx007 L136). "A barely detectable product cannot show interference" depends on claim 2g/2h. "One allele, one laboratory, one experiment": "one experiment" is ADV-140 L17 and L48, and "one allele" is two lines carrying the same allele (tx007 L136) |
| Net: 0 moves | PARTLY SUPPORTED | Follows from the table, which is the adjudication's own coding |
| Effect: "3 (4.8 percent)" to "4 (6.5 percent)" | PARTLY SUPPORTED | 3/62 = 4.8 percent and 4/62 = 6.5 percent are arithmetically right. The 62 and the 3 are not in a cited line |
| Max swing 7 cells | SUPPORTED | ADV-423 L52 (7 C cells) |

### Section 0, 2, 3 items that carry numbers or quotes

- Census quote (I item 3): matches census L252 verbatim. "Lines 376 and 391": L376 is cited; L391 is not shown, and the cited L377 is not the one named. "An input, not a decision" is not in a cited line. "Carries no interference datum" is checked only on L252 and L376-377: SUPPORTED on those, CANNOT CHECK beyond.
- ADV-423 "bounded by no allele class": matches ADV-423 L12.
- Ledger -07 (I item 1): "nobody has tested it" matches L497; "every efficacy datum ... null background" matches L504-505. Status PROPOSED, material CELL_LINE, cost "days", the falsifier quotation and "branch table" are not in the cited lines. The falsifier line L527 is truncated before the quoted text. The branch rows L524-525 support "interference at the interface" and "supraphysiological mutant load". The ledger premise is "an animal with no protein at all ... not from a missense knock-in". SCAR12 organoids are patient-derived iPSC organoids, not a knock-in, so "superseded" is accurate on "null background" but not on the "knock-in" wording.
- Row P2: event rate 0.257 to about 0.001 matches ADV-140 L25. The two lines (WSM S c.517-2A>G homozygous; second line LM-iPS) match tx007 L134-135 and ADV-140 L48. "CTIP2, SATB2 restored; radial glia uncorrected" CANNOT CHECK (the ADV-412 R3 text is not supplied).
- Rows P3 and P4: only the cited abstract facts can be checked. P3: low construct corrected motor deficits, 3- to 8-fold higher did not (SUPPORTED). "Juvenile Batten", "two promoters", "systemic", "motor, glial and lysosomal readouts" and "cell type" are not in the facts (CANNOT CHECK). P4: 8 of 9, 7 presymptomatic (SUPPORTED). "Lentiviral HSC", "metachromatic leukodystrophy" and "residual enzyme status not stated" are not in the facts.
- Rows P5 and P6: CANNOT CHECK (no cited line).
- "WWOX dominant negative returned 11 records": the Items list accounts for 6 named records plus 2 "unrelated" (PMIDs 22855598, 39223676) = 8. Three records are unaccounted for (a number that does not reconcile inside the file).
- In the engineered-dominant-negative bullet, the lines are first "cancer or neuroblastoma lines" and then "non-neural lines". Neuroblastoma is neural-derived, so the two phrases conflict. Only PMID 12514174's abstract fact is supplied; the other four PMIDs, the Y33R detail and the anisomycin/MPP+/methotrexate details are CANNOT CHECK. "Overexpressed" is not in the cited fact.
- Ludes-Meyers: the cited fact supports the quote and nuclear localisation. "Aberrantly spliced transcripts in tumour cells" is not in the fact.
- Saitsu 2010 SPTAN1, REREAD Schuchardt, q230p SOL-7, splice census lines 318-320, Steinberg 2021 Fig 4D n 4/4/4: none supplied, CANNOT CHECK.
- Header: "Cost: see the census line at the end of the file". The file as supplied ends at the section 6 table and has no such line.
- ADV-412 L101-102 (Q230P, G137E): both "not tested", with "mutant-protein interference unmeasured (inference, not tested)" (L101). SUPPORTED, but see below on Q230P.

## 3. Overreach, inference-as-measurement, and the validation rule

Stronger than the cited line:
- "Barely detectable ... cannot show interference" (1.2, row P1, section 4 MSD): premise absent from the shown text (L81 truncated); a different set of organoids and year; detection limit in fixed sections is not absence; "cannot" is stronger than "is poorly placed to".
- Q230P is grouped as "barely made" (section 5, "G372R and Q230P class", null-like prior). ADV-412 L101 says "protein not detected, one soluble-lysate endpoint, one donor line". A soluble-lysate non-detection leaves an insoluble product possible, which is the very species the ledger worries about (ledger L506-508: "insoluble or aggregation-prone ... can sequester"). The adjudication drops this caveat.
- Fig 6 organoids = WPM S and WPM D: ADV-140 L48 itself says the legend does not say which lines enter Fig 6.
- "Below untreated wild type" rests on a 0.010 difference from bar readings with stated reading error "about 2 axis units" (axis unit not given).
- "Existence proof of the mechanism class ... can poison the pTyr33 arm" is an interpretation of an abstract that says only that a dominant negative WOX1 blocked p53-mediated apoptosis and bound p53 but not JNK1.
- "Timing before onset" and "cell type" as the determinants in the precedent pattern: not in the cited facts.

Inference presented as measurement:
- "What was tested is replacement on a barely-detectable-product background": stated as a fact about the Fig 6 organoids; it is a transfer of a 2021 observation (and of an unverified lines match).
- "No interference signal is visible" gives the sense of a null; with no reference arm, no result of either kind exists.
- Section 4 "Why" entries for NSE, FS, SPL, OTH and MWW describe product state that no cited line measures; they restate coding, not data.
- "Cheapest settling measurement": a comparative, with only "days" (not shown) as support.

Validation rule (section 6): ways it could be met by something other than the decision it names.
- GO ("wild type unaffected at every ratio") has no stated equivalence margin or power. With three or more independent transfections and three or more ratios, an underpowered or insensitive readout can return "unaffected". The rule does not require showing the readout detects a known loss of wild-type function (no positive control for interference).
- A single variant per class is implied ("each of two variant classes"). A GO then re-codes whole classes (MWW and MSD) from one allele each.
- Plasmid titration by ratio does not preserve the native abundance that defines the two classes. A barely-made variant overexpressed from a plasmid may become abundant, so "abundant versus barely made" can collapse. "Both species read separately" partly covers this but needs a discriminating tag or antibody, and tags can disturb the interface (the adjudication's own epitope note, "Feasibility UNCONFIRMED").
- GO re-codes MSD cells on a class whose native product is claimed barely detectable, while the NO-GO row speaks only of the abundant-product class. A reduction seen only in the barely-made class has no row.
- NO-GO versus Inconclusive overlap: a reduction only at the highest ratio fits "reduced" (NO-GO) and "supraphysiological" (inconclusive); no threshold names "physiological".
- The named decision has two parts (brief carries an arm; "reaches" versus "reaches on paper"). GO addresses the second and, by omission, the first; an in vitro null does not bear on in vivo behaviour, which the GO wording partly concedes ("tested in vitro, not in vivo").
- "Wild-type function or abundance reduced": no magnitude, no statistical test, no multiple-ratio rule.

## 4. Which held note do the cited lines support (my own reading)

Written from the cited lines as I read them.

- Census sentence: the cited lines (census L252, L376) support it as a statement of reach by construction ("by mechanism"). They contain no interference datum, so they do not support it as an empirical fact about patients. "Bounded by no allele class" (ADV-423 L12) is the same mechanism statement.
- "Never tested on a mutant-protein background": the cited lines support the null-background evidence base (ledger L504-505; ADV-412 L20, L101-102), but they do not support the word "never". If the Fig 6 organoids are the WPM S and WPM D lines, replacement was applied once to a G372R-homozygous missense background (ADV-140 L14, L48; tx007 L136). That makes "never tested" literally too strong. Whether that arm tests interference cannot be settled from the cited lines, because the product-abundance premise (lysis census, "barely detectable") is not visible in them and the lines match for Fig 6 is stated as undetermined by the legend (ADV-140 L48).
- Net: the cited lines cannot decide the interference question. They support the adjudication's headline (each note answers a different question; no direct datum) but not its stronger sub-claims (barely detectable product; Fig 6 lines matched; Q230P as barely made). Their direct support for "reach is 100 percent" is none. Their direct support for "evidence is null-background only" is partial (one missense-background arm exists and conflicts with "never").
