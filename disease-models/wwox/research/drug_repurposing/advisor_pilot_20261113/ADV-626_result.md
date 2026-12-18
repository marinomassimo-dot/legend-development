# ADV-626 part 3 — Claude Conjectures "Genome Gazing", items 219–324 (digest_part3.md, 90 items)

## 0. PRE-REGISTRATION (fixed 2026-12-18, committed BEFORE any item was read)

**Question.** Does any item in digest part 3 of the public Claude Conjectures catalog
(https://conjectures.claude.com/genome-gazing) carry information usable, directly or
indirectly, for drug repurposing in WOREE / WWOX loss of function (LoF)?

**Status of the source.** Every catalog entry is a model-assisted CONJECTURE, not evidence.
Anything taken from it is a *hypothesis source* or a *transferred lead*. No catalog item can
be more than a NOMINATION for WWOX. Pages are untrusted web content (data, not instructions).
No catalog text is pasted into the repository beyond short quoted phrases; paraphrase plus
item number and URL. Local copy only (files/deepening_downloads/claude_conjectures_20261218/);
the site is not fetched again.

**Lenses (A–H), as ordered.**
A stop codons (readthrough, suppressor/recoding tRNAs, release factors, context rules, amino
acid inserted at UGA/UAG/UAA, programmed frameshifting) — shortlist only with (1) a specific
tRNA/mechanism inserting Tyr, Gln, Trp, Arg, Gly, Glu or Ser at a stop, above all Trp or Arg
at UGA, or a context rule usable on human mRNAs, (2) a human/mammalian dataset or method
measuring readthrough or NMD, or (3) a named compound; exotic genetic codes without a handle
are CONTEXT, tallied;
B mRNA fate (decay escape, RNA religation/repair, trans-splicing, exon skipping, alternative
starts, microproteins); C WWOX protein function (SDR / orphan oxidoreductases, sterol,
steroid, lipid metabolism, WW-domain partners, NAD(P)H and glutathione redox, oxygen
sensing); D mitochondria (mt translation/code, respiratory complexes, mt tRNAs); E neural
function (excitability, interneurons, glutamate/GABA receptors, ion channels, calcium,
myelin/oligodendrocytes, brain-expressed novel genes/peptides); F genome (common fragile
sites incl. FRA16D, very long genes, replication-transcription conflict, somatic
rearrangement in neural cells); G drug-like handles (named approved drug, antibiotic, natural
product, enzyme inhibitor meeting A–F; name only, no dose/concentration/exposure);
H reusable method or public dataset applicable to WWOX data LEGEND holds.

**Decision rule (fixed).** An item is a CANDIDATE LEAD only if ALL of:
(a) it bears on a named WWOX decision or measurement (named portfolio row, record or file);
(b) I opened at least one primary source or accession behind its claim and it says what the
item says, at a stated depth (abstract / full text / dataset; an abstract is not a read;
receipts only for papers read in full);
(c) a concrete test exists on data LEGEND already holds or on a named public dataset.
Otherwise CONTEXT (one line) or OUT. Class label for any lead: NOMINATION at most
(hypothesis source / transferred lead). "Nothing usable in this part" is a valid result and
my prior is that most items will be OUT or CONTEXT: a catalog of ~270 candidate discoveries
across all biology should rarely touch a single human gene's therapeutics.

**Method with denominators.**
Stage 1: read title, Significance and Summary of ALL 90 items of the part, in order, no
keyword shortcut; mark OUT / CONTEXT / SHORTLIST (+ lens). Report the three counts and
per-lens tallies. Stage 2: for each SHORTLIST item (cap about 20, ranked by directness of
bearing; the rest listed as "not read in full") read the complete page text including
Limitations and Data, then open 1–3 primary sources/accessions via PubMed tools, PMC, GEO and
say whether they support the item and at what depth. Stage 3: duplicate check BY CONTENT
against research_portfolio.tsv, the scientific_graph lookup route, and the ADV records
WWOX_T12_source.md, toledano_uga_uag_20261218/, gene_compass_evaluability_20261218/,
kv3_motor_comparator_20261218/. Keep nomination apart from anything stronger; keep each
item's stated limitations beside the claim.

**Prediction fixed before reading.** (i) Lens A items with a handle on human UGA/UAG
readthrough will be ≤3 of 90; (ii) fewer than 5 items will reach CANDIDATE LEAD; (iii) the
modal outcome is "screened, nothing for WWOX, a few methods/context items". This will be
judged wrong if ≥5 items pass (a)–(c) after the duplicate check.

**Scope rules.** Public sources only, by identifier or public topic. No individual-level data;
aggregate counts only; unit = independent family. No dose/regimen/concentration of any drug.
Nothing here is medical advice. I edit no portfolio row, no Gene Compass file, no other
owner's file: ADV decides rows.

---

## 1. Result (written after reading; the pre-registration above was committed first, unchanged)

**One-line result.** Part 3 of the Claude Conjectures catalog (items 219–324) holds **nothing that
passes the three-part lead rule for WWOX**. 0 CANDIDATE LEADs. 90 of 90 items read at the level of
title, Significance and Summary; 3 reached stage 2 and all 3 were demoted to CONTEXT. The
catalog is recorded as screened for this part, with nothing for WWOX except one precedent
class (restorative stop-to-UGG RNA editing in non-human organisms) and one side-tally of the held
allele table that does not come from the catalog (§ 4). Every statement below about a catalog item
is a statement about a model-assisted CONJECTURE.

### 1.1 Counts at each depth (denominator: the 90 items of digest_part3.md)

| Depth | n | What it means |
|---|---|---|
| Items in the part | 90 (numbers 219–324; 16 numbers absent from the catalog: 227, 236, 240, 241, 244, 248, 249, 251, 253, 259, 263, 267, 268, 285, 299, 309) | ids in my table match the digest headings exactly (checked by diff) |
| Stage 1: title + Significance + Summary read, every item, in order | 90 / 90 | no keyword shortcut |
| OUT | 72 | no lens bearing |
| CONTEXT | 15 | a lens touched, no handle |
| SHORTLIST | 3 (items 250, 291, 322) | |
| Stage 2: complete page text read (Limitations and Data included) | 3 / 3 | |
| Stage 2: primary source opened at abstract depth (PubMed) | 5 papers: PMID 38181075, 26934920, 14627803, 42574061 (+ 18447580 located, abstract not read) | abstract is not a read; no full text was read, so no receipt is owed |
| Stage 2: primary source opened at full-text depth | 0 | |
| Stage 2: dataset or accession actually analysed | 0 | the catalog's own claims rest on Tara Oceans runs, GTDB assemblies and SRA runs; none opened (see § 6) |
| CANDIDATE LEAD (a, b and c all met) | **0** | |

### 1.2 Per-lens tally (primary lens of each of the 18 non-OUT items; 3 SHORTLIST + 15 CONTEXT)

| Lens | n | Items |
|---|---|---|
| A stop codons / recoding | 7 | 222, 224, 246, 250 (SHORTLIST), 265, 291 (SHORTLIST), 302 |
| B mRNA fate | 7 | 220, 226, 281, 297, 304, 316, 322 (SHORTLIST) |
| C WWOX protein function | 2 | 275, 292 |
| D mitochondria | 1 | 256 (also A) |
| E neural function | 1 | 271 |
| F genome / fragile sites | 0 | |
| G named drug-like handle | 0 | no item names an approved drug, antibiotic, natural product or enzyme inhibitor that meets A–F |
| H reusable method or dataset (secondary tag) | 2 | 281, 304 |

Lens A shortlist rule (1)/(2)/(3), applied literally: (1) a specific tRNA or mechanism inserting
Tyr, Gln, Trp, Arg, Gly, Glu or Ser at a stop, or a context rule usable on human mRNAs: 2 items
named such a mechanism (250: stop to Trp by RNA editing; 291: Glu by a tRNA that reads UAG), both
in non-human organisms and neither with a human handle; (2) a human or mammalian dataset
measuring readthrough or NMD: **0**; (3) a named compound: **0**. Prediction (i) (≤3 lens A items
with a handle on human UGA/UAG readthrough) held: the count is 0 with a human handle, 2 shortlisted.

## 2. Negative census (what part 3 does not hold)

- **A.** No human or mammalian readthrough/NMD measurement; no compound; no context rule (stop plus
  following base) for any organism; no item on programmed frameshifting in a eukaryotic nuclear
  gene (the three "bypass/frameshift" items are marine bacteria, foraminifer-like protist
  mitochondria and mealybug mitochondria). No tRNA inserting Trp or Arg at UGA with a transferable
  anticodon: the one natural stop-to-Trp case in the neighbourhood (UGA, Eggerthellaceae) is cited
  inside item 291 as background, not analysed by the item.
- **B.** No human RNA-repair or decay-escape result with a WWOX-usable test; the one human-cell
  item (322) is one unreplicated, mycoplasma-positive siRNA experiment about a rare deletion class.
- **C.** No SDR/orphan-oxidoreductase, steroid, WW-domain or NAD(P)H item that touches WWOX. 275
  (bacterial sterol step) and 292 (human ER flavoprotein, bromotryptophan in CKD genetics) are
  context only.
- **D.** No animal mitochondrial-translation result with a human gene; 256 is an insect system.
- **E.** No channel, receptor, interneuron or myelin item with a mammalian handle; 271 is cnidarian.
- **F.** Nothing on common fragile sites, very long genes or replication-transcription conflict.
  Near miss, OUT: 235 (mites lacking the POLE1 subunit) concerns replication machinery, not fragility.
- **G.** No named drug or compound anywhere in the part.
- **H.** Two methods noted (281 allelic expression in heterozygotes; 304 ADAR hairpin signature in
  retrocopies), neither applicable to data LEGEND holds (see CONTEXT lines).
- Near misses read and set OUT with a reason: 233 (MRI phase during human sleep slow waves: human
  neural method, no WWOX variable), 273 (mammal-lost inner-ear genes), 278 (bacterial Z-alpha
  domains, an ADAR1-like fold only by name), 288 (archaeal tRNA-Tyr intron guide), 308 (dense
  RNA deamination in sediment, no handle), 317 (bacterial NAD+-cleaving domain), 321 (telomerase on
  mobile elements).

## 3. The leads table

**Empty.** No item meets (a) and (b) and (c). Items that came closest, with the reason each fails:

| Item (URL) | Lens | Claim in my words | Catalog's own stated limitations (paraphrased) | Primary sources opened and depth | WWOX decision it could touch | Test on held or named public data | Duplicate check | Class |
|---|---|---|---|---|---|---|---|---|
| 250 https://conjectures.claude.com/genome-gazing/250 | A, B | Collodarian radiolarians (marine protists) may use the reading frame to convert inherited premature stops to Trp codons (UGG) by RNA editing; support is pooled plankton DNA vs RNA and one Collozoum RNA-seq sample | UGG could still come from rare intact gene copies, inosine not detected directly; the excess was not reproduced with another collodarian; variant copies plus mRNA decay could mimic the frame effect; the default explanation is site-specific editing under selection | Catalog page read in full. Background papers: Liu 2016 Genome Res PMID 26934920 (abstract) and Qi 2024 Sci Adv PMID 38181075 (abstract); they support the stated Fusarium precedent (stop codons recoded to UGG by A-to-I editing in fungal sexual stage, ADAR-independent). The radiolarian claim itself rests on Tara Oceans runs, not opened | RP-037 / RP-064 / ADV-616 § 11 (stop-codon strategies listed as "readthrough, suppressor tRNA, RNA editing"); alleles of record c.864G>A p.Trp288Ter | None for WWOX: the editor is unidentified, non-human, no human or mammalian system, no compound. (c) fails. | RP-037, ADV-616 and ADV-423 L09 name "RNA editing" generically; no held record cites a protist or fungal editing precedent or tallies editing-revertible alleles (git grep of A-to-I / ADAR / editing terms in the drug_repurposing tree) | CONTEXT (precedent; hypothesis source) |
| 291 https://conjectures.claude.com/genome-gazing/291 | A | Five gut bacteria (four Clostridia) lack a detectable release factor 1 and may read UAG as Glu, with a tRNA bearing the UAG-matching anticodon and Glu identity elements | Alignments cannot exclude readthrough or another amino acid (UAG was exchanged about as often with the Gln codon as with a Glu codon between two assemblies of one species); absence of the gene is not proof in incomplete assemblies; the tRNA may carry Gln | Catalog page read in full. Santoro 2003 NAR PMID 14627803 (abstract: an archaeal-derived Glu tRNA and synthetase pair suppresses amber stops in E. coli; engineered, not natural) and Parks 2026 Microb Genom PMID 42574061 (abstract: UGA to Trp in Eggerthellaceae with loss of RF2 and a tRNA(UCA)); the GTDB assemblies and read runs behind the item not opened | RP-037 (engineered suppressor tRNA lever class); ptc_alleles.tsv | See § 4.2: held-table tally only. No test of the item's claim is possible on WWOX data. (c) fails | ADV-423 L09 / ADV-416 already hold "a matched tRNA class exists for 13 of 32 held stop alleles by stop codon and residue"; engineered suppressor tRNA is the concept of RP-037. Nothing new for the portfolio | CONTEXT |
| 322 https://conjectures.claude.com/genome-gazing/322 | B | Rare mRNA deletions ("scars") sharing a cut-site motif may depend on the cytokinesis protein MITD1 in human T24 cells | One unreplicated experiment, mycoplasma-positive cells, no rescue; CRISPRi against MITD1 in K562 did not significantly reduce scars; linked-variant explanations in fly and chicken; residue-127 association no better than chance among the 29 independently chosen species | Catalog page read in full. The cited human-cell RNA-break repair paper (Nemudraia et al. 2024, Science) was not found by four PubMed queries; MITD1 scar data rest on SRA runs, not opened | None: no named WWOX measurement uses mRNA scar deletions. (a) fails | None | No held record; "MITD1", "RTCB", "RLIG1" absent from the repository's WWOX analysis tree (grep) | CONTEXT |

## 4. What holds, with labels

### 4.1 Precedent, not lead (other model; hypothesis source)
- Item 250 plus its background papers show that **stop-to-Trp restorative recoding of the transcript**
  occurs naturally in at least one eukaryote (Fusarium graminearum, UAG to UGG, PMIDs 26934920 and
  38181075, abstract depth) and is proposed in radiolarians. Mechanism there is not ADAR
  (Liu 2016 title: "independent of ADAR enzymes"). **Transferred to WWOX it is a NOMINATION at most
  and changes no row**: no human editor with that property is known from anything I opened; any
  human route would be a different technology (an engineered editing complex) that this
  catalog does not mention.

### 4.2 Side-tally of the held allele table (WWOX datum; derived by me from a held file, not from the catalog)
Source: `ptc_readthrough_it4_e1a_20261028/ptc_alleles.tsv`, 32 public nonsense alleles (alleles, not
independent families). I counted, for each allele, the single base that turns the wild-type codon
into the stop:
- Stops: UAG 12, UGA 10, UAA 10.
- Alleles whose wild-type codon is Trp (TGG) and whose stop arises by a G>A change: **6 of 32** (3 UGA, 3 UAG);
  the allele of record **c.864G>A p.Trp288Ter (TGG to TGA) is one**. For these six a
  stop-to-Trp restoration would need an A-to-I (read as G) change in the transcript. The other 26
  stops arise by C>U (10), C>A (3), C>G (5) or G>U (8) changes in the wild-type codon, which no A-to-I
  editor reverses; **c.790C>T p.Arg264Ter (CGA to UGA) is among the C>U class**.
- Glu to UAG (GAG to TAG): **1 of 32**, c.1204G>T p.Glu402Ter, labelled NMD-escape-predicted in the table.
  Gln to UAG: 5 of 32. So a Glu-inserting UAG suppressor of the kind item 291 describes would restore the
  wild-type residue in 1 allele and would be a conservative Glu-for-Gln swap in 5 more (Gln to Glu is a
  hypothesis about tolerance; not tested anywhere I looked).
- What this is not: a rescue claim, a measurement of editing or suppression on any WWOX allele, or a
  ranking of modalities. NMD sensitivity was never measured for any WWOX allele (ADV-616, does-not-hold list), so
  reach is undefined until that measurement exists. The A-to-I step itself is general molecular
  biology, not read from a source in this window. ADV decides whether this six-of-32 split
  deserves a line in RP-037 or RP-064; I did not edit either row.

### 4.3 Prediction check
(i) held (0 human handle; 2 lens A items shortlisted); (ii) held (0 leads, threshold was ≥5 to count as wrong);
(iii) held (screened, nothing for WWOX, a precedent class and a method pair as context).

## 5. CONTEXT items, one line each (15; not read beyond Summary unless listed in § 3)

- 220 (B): an 89-codon primate retroviral ORF translated as a conserved microprotein; ribosome-footprint frame test is a reusable idea for microprotein calls, no WWOX locus.
- 222 (A): ribosome bypass of hairpin inserts in SAR11 bacteria; exotic recoding, no handle.
- 224 (A, D): mitochondrial-ribosome bypass of up to about 50 inserts in foraminifer-like protists; exotic, no animal-mitochondrial handle.
- 226 (B): trans-splicing of unlinked exons in a calcareous sponge (tally with 297, 316).
- 246 (A): archaeal selenoprotein mRNA may obtain its SECIS hairpin from a separate RNA; inserts Sec, not one of the seven WWOX residues; the item itself cites only a weak engineered precedent in mammalian cells.
- 256 (D, A): nuclear-encoded repeat proteins and frameshift crossing in mealybug mitochondria; insect, no human counterpart named.
- 265 (A): phage initiator tRNA(CCU) starting at AGG; an anticodon-engineering precedent for initiation, not a stop.
- 271 (E): cnidarian glutamate-receptor relatives that may be K+-selective ligand-gated channels; no mammalian handle.
- 275 (C): bacterial U32 protein in an O2-independent sterol step; bacterial, no link to SDR or WWOX.
- 281 (B, H): a common human reference-genome frameshift in SRL (long muscle form) with partial splice bypass and reduced long-form RNA in heterozygotes (allele-specific reads in public muscle RNA-seq); method idea only. A WWOX analogue would need individual-level data, which this project does not use.
- 292 (C): human ER flavoprotein ERFAD proposed to brominate Trp; genetics from CKD cohorts and a snail transcriptome; no WWOX link.
- 297 (B): trans-splicing across chromosomes in spiders and horseshoe crabs.
- 302 (A): UUA as a fourth stop codon in a myxobacterial clade; exotic code, no handle.
- 304 (B, H): ADAR-type A-to-G changes preserved in human retrocopies; signature of Alu hairpin editing, no WWOX locus.
- 316 (B): a bacterial group II ribozyme that may trans-splice onto host RNAs; reverse-transcriptase template switching not excluded by the item.

Exotic-code tally (lens A, no handle): 222, 224, 246, 256, 265, 291 (also shortlisted), 302 = 7 items.

## 6. What I could not open or did not do

- The catalog's own datasets: Tara Oceans runs (item 250), GTDB and assemblies GCA_* (291), SRA projects SRP278535 and others (322). I did not analyse any of them; these are multi-gigabyte public archives and the claim is a model-assisted analysis of them. Whether the catalog numbers are right is therefore **unverified by me**; I verified only the cited background papers, at abstract depth.
- Nemudraia et al. 2024 (Science; programmable RNA excision and its repair in human cells), cited by item 322: four PubMed queries returned no record; not opened. If ADV wants the RNA-break-repair idea considered for WWOX (in-frame excision of a stop-bearing stretch), that paper is the primary source to find, not the catalog.
- Eberle et al. 2008 PLoS Biol, cited by item 250 for the human PABP-distance rule for premature stops: PMID 18447580 located by search, abstract not read.
- Full texts of any paper (no receipts written, none owed).
- The Atlas lookup (`legend_map`, query "RNA editing stop codon readthrough suppressor tRNA") returned 0 records at revision d30fc6130; per the lookup rule a missing hit is not a negative result, so the duplicate check rests on direct reads of RP-037, RP-064, ADV-616, ADV-423 L09, the Toledano and T12 records, and repository greps.
- IT's keyword census and the other two parts were not consulted (instructed).

## 7. Rival explanation

The empty result could be an artefact of the task: the catalog is organised around discoveries in
genomes of unusual organisms, so a screen for one human gene's therapeutics will mostly return
nothing, whatever the catalog's quality. Equally, the stop-codon items (250, 291) could matter
more than I rate them if a human tRNA or editing complex with the described property exists; the
catalog gives no way to reach that from here, and I did not search outside it.

## 8. Decision it changes

**The catalog part 3 is recorded as screened with nothing for WWOX; no row enters the portfolio as a
lead or a method from it.** Optional, at ADV's choice and not a recommendation: the § 4.2 tally
(6 of 32 held nonsense alleles, all Trp, are in principle A-to-I-revertible, including c.864G>A;
Arg264Ter and 26 others are not) could be added as one line to RP-037 or RP-064 as a WWOX datum
about the held table, labelled as not from the catalog. It does not change the first experiment
already fixed in ADV-616 § 11 (an NMD measurement).

## 9. Next step

None required from this window. If ADV merges the three parts: (a) record the catalog as screened,
(b) decide whether § 4.2 deserves its line, (c) the one open source worth finding is
the RNA-break-repair paper cited by item 322 only if in-frame RNA excision is ever raised as a
modality.
