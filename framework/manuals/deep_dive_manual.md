# Deep-dive manual — how a paper becomes a claim

> **Public edition — de-identified, generic.** The full procedure for a LEGEND deep dive: coverage discipline, the epistemic tagging of every extracted statement, transfer assessment across genotype / model / endpoint, and the shape of the resulting COMMIT CANDIDATE. This is the document that makes the pipeline reproducible by someone else. Written against a *reference genotype* (a disease-level genotype class), never a person. **Not medical advice.**

---

# DEEP_DIVE.md
# Scientific reading protocol for LEGEND

---

## DEEP_DIVE protocol

### Status

This protocol applies in full to every analysis of a paper, study or publication. Analyses that bypass, abbreviate or reinterpret its requirements are invalid.

---

## 1. Purpose

Conduct thorough, rigorous scientific analysis of WWOX-related or biologically connected papers. Prioritize full text, disciplined inference and identification of new research lines.

> Extract knowledge, develop inferences, test what extends beyond the authors' conclusions, read each paper in the context of the system, and look beyond pathways to therapeutic options, biomarkers and repurposing hypotheses.

---

## 2. Prohibited shortcuts

The following practices do not satisfy the analysis requirement.

- Summarizing an abstract alone.
- Classifying a study by its title.
- Listing pathway matches without investigating them.
- Updating the registry before understanding the evidence.
- Substituting orderly presentation for analytical content.
- Claiming understanding without a deep read.

---

## 3. Objective

Extract the explicit, implicit and latent information from each paper, including:

- weak signals;
- implications the authors did not state;
- biological tensions;
- opportunities for multilevel inference;
- openings for research;
- connections across domains.

Treat each paper as a potential source of knowledge, a bridge across domains, a generator of hypotheses and a starting point for new research lines.

---

## 4. Full-text rule (mandatory)

### 4.1 Requirement

Always look for the full text and use it when available.

### 4.2 If full text is unavailable

Declare the following status explicitly.

> FULL TEXT NOT AVAILABLE — LIMITED ANALYSIS MODE

Reduce the strength of the inferences, avoid structural conclusions and label the analysis as limited.

### 4.3 Violation

An abstract-only analysis without an explicit declaration is invalid.

### 4.4 Evidence depth (mandatory)

For every important paper, report both fields.

- **Evidence depth** — full text reviewed / partial full text / abstract-only.
- **Full text status** — found / not found / user upload needed.

### 4.5 Verbatim locator (mandatory since 2026-08-04)

**While the document is open**, record the exact supporting passage for each statement you will take from the reading.

| Field | Contents |
|---|---|
| `proposition` | What the quote supports. A quote without a stated proposition has no evidentiary role. |
| `snippet` | The **verbatim** passage from the source, at least 30 characters. |
| `anchor` | Where the passage appears, such as a section, figure or table. |

Record these in the work manifest under `verbatim_locators`. [The manifest validator](../scripts/deepdive_manifest.py) checks them.

> 🔴 A receipt establishes that the document was read in full. A locator identifies the passage that supports a specific statement. An export to an external knowledge base on 2026-08-04 found no verbatim locators for any complete read in the canonical state. Fourteen were later recovered from two previously read papers by reopening the files and issuing targeted receipts. Capturing the passage during reading takes seconds. Recovering it later requires a second read.

If the read supports no claim, such as a read for method transfer or a read entered only in the discovery ledger, record a waiver with a reason of at least 40 characters. A missing locator or waiver appears as `[DECLARED GAP]` in `session_self_eval.py`.

> **Downstream use of locators.** DisMech export requires a supporting source passage for every proposition. Each exported node carries the verbatim passage, section anchor and reading receipt. A completed read without a locator has to be repeated before export. Capture locators while reading to avoid accumulating rereading debt across hundreds of full texts. [DisMech export pipeline](../../disease-models/wwox/analysis/README.md#the-dismech-export-pipeline)

---

## 4bis. Source-format preflight

Rule 5d prefers PMC XML or HTML over PDF and requires recording when a structured version is absent. Check structured availability before opening the paper.

**Before reading**, look for a structured version and record the result either way. For example, `PMID 17803050` has no DOI, PMCID or open deposit. Record those facts explicitly to distinguish an unavailable format from an incomplete search.

### 🔴 Check all three routes and record disagreements

On 2026-08-10 two actors observed discrepancies in both directions.

- For `PMID 24308844`, `oa.fcgi` returned a non-OA status and Europe PMC returned 404, while `efetch` supplied 174 KB of full JATS. Checking only the first two routes would lead to the PDF.
- Five corpus entries had both `inPMC: Y` and `isOpenAccess: N`. They were deposited author manuscripts. A structured version may be available even when the publication is not open access.

The three routes:

```
oa.fcgi        https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=<PMCID>
Europe PMC     https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML
efetch         https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=<PMCID>
```

Record which routes supplied the file and which reported failure or lack of access. Record disagreements so the next reader can reproduce the search without repeating an incorrect conclusion.

### Why the check comes first

A manifest built from defective extraction can look valid. On 2026-08-10 the extractor inserted a space at each markup boundary. For `PMID 24550385`, it counted `2` occurrences of `PPXY` where `31` were present and zero figure references where `32` were present. The reader can unknowingly select only the evidence the extraction preserves, reversing rule 5c.

---

## 4ter. Declared figure coverage

A claim of `coverage.figures: read` requires figure locators. The checkbox alone cannot show how many figures were available.

**Each main figure needs a locator or a named waiver.** Use the actual figure inventory without a fixed threshold, in keeping with `CLAUDE.md`.

**Compute coverage as panels examined out of panels present.** Derive `figures_present` from the captions. A denominator chosen by the reader cannot establish coverage. The command computes and remeasures the ratio on each run.

### Record reading resolution

A CDN may serve 760 px when the authors deposited 1397 px. The lower resolution can obscure a significance asterisk. On 2026-08-06 this separated a panel marked nonsignificant from one the reader could not establish had been tested. Record the resolution you used and the native dimensions in the locator's `anchor`.

---

## 5. Required deep reading

Analyze the following whenever available, in addition to the abstract and conclusion.

- Results.
- Figures.
- Tables.
- Relevant methods.
- Data structure.
- Distribution of effects.
- Details the authors did not emphasize.
- Secondary signals of biological significance.

---

## 6. Operating procedure

- Use Deep Search or Deep Research.
- Go beyond the title and abstract.
- Attempt full-text retrieval for each relevant paper.
- Use current files and the LEGEND framework as working context.
- Keep data, inferences and hypotheses distinct.
- Require the full review before proposing clinical output.

---

### 6.0 Research group analysis (step 0, before the context scan)

Start by checking the authors and research group as well as the publication type.

1. Read `researchers.md`, the persistent knowledge base for WWOX research groups.
2. **Disambiguate authors.** The same surname with a different initial may indicate a different person, particularly for frequently encountered surnames such as Wang, Kim, Chen, Liu, Hsu, Lo and Chang. One person may publish under a single initial, two initials or variants. Use affiliation, ORCID, corresponding-author email and coauthor overlap. Mark unresolved identities `AMBIGUOUS — verify`.
3. **Profile the lead group** using senior and corresponding authors. Distinguish experimental work with laboratory models, therapy or trials, observational work, and academic synthesis without a new finding. Check the laboratory, funding, conflicts of interest, track record and focus. Pediatric WWOX in WOREE or SCAR12 is a **PLUS**. Adult and animal work are less direct, and cancer-only work is further removed.
4. Update `researchers.md` using `[verified]` or `[to-verify]`, record a change log and check the names.
5. Issue an **ALERT** for a highly credible or relevant group.

The `research-group-analyst` can do this step. Group credibility informs reading priority and depth. Evaluate claim validity in the deep dive. Under `context_policy: SOURCE_FIRST`, compare the group assessment after the first pass through the source. [Full-text reading receipt](../protocols/fulltext_read_receipt.md#before-reading-context-policy)

### 6.1 Full-state context scan (mandatory)

Before reaching a conclusion on a paper, perform a complete context check. Under `context_policy: SOURCE_FIRST`, do the comparison in §7.7 after the first pass through the source. Read both large registries by record. [Operator manual §1](operator_manual.md#1-session-profiles)

## General rule

Use the full context available for the session type, within the system's source hierarchy.

### Required source hierarchy

1. **Current Markdown files** — live state and operational source of truth.
2. **Meta and research files** — inferential and contextual expansion.
3. **Conversation history** — context for interpretation, priorities, constraints and prior hypotheses.
4. **Framework manuals and operating notes** — procedural guidance.

### Required minimum

Use these files whenever available.

- `working_model_current.md`
- `claim_registry_current.md`
- `paper_registry_current.md`
- `literature_tracking_log_current.md`

### Context expansion

For work beyond a minimal session, or when the analytical problem requires it, also integrate:

- relevant meta files;
- research lines, research candidates and queue files;
- relevant framework notes and manuals;
- relevant conversation history.

### Priority rule

- The current Markdown files define the live canonical state.
- Meta and research files expand the inferential context.
- Use conversation history to recover preferences, hypotheses, clinical constraints, decision trajectories and open questions.
- When the conversation history and current files disagree, state the divergence. Use current, meta and research files to establish system state.
- If documentation is incomplete, a deep dive may proceed after declaring the extent of the gap. A commit remains subject to full-state requirements.

### Objective

Analyze a paper in the full context of the system. Apply the same discipline to therapeutic inference about supplements or cofactors, existing drugs, repurposing hypotheses, biomarkers and strategic options.

Use all relevant session context, including current Markdown files, meta files, research files and conversation history. Establish what has already been proposed, ruled out, found noisy, prioritized, contradicted or judged incompatible with the reference genotype or framework.

An initial exploratory list can generate therapeutic ideas. Follow the same epistemic discipline as for claims. Treat proposals involving supplements or cofactors, existing drugs, repurposing hypotheses, biomarkers and strategic options as evolving records. Grade their strength and reassess them as evidence changes.

### Operating rule for therapeutic hypotheses

- An idea may start as an abstract hypothesis or entry in an exploratory list.
- Establish its strength from subsequent evidence.
- Confirm, strengthen, narrow or weaken it as new signals arrive.
- Record and weigh contradictions.
- Use the claims process of accumulation, convergence, tension and state revision.
- Initially classify each hypothesis as a **candidate idea**, **repurposing hypothesis**, **rationale support** or **non-operational hypothesis**. Promote or freeze it after sufficient integration with the rest of the system.

Generate exploratory therapeutic options and keep their status visible until evidence supports stronger conclusions.

Interpret any therapeutic list in light of the current Markdown files, working model, active claims, cross-cutting meta, research lines, research candidates and prior clinical and strategic constraints.

A candidate can emerge early as a promising hypothesis. Later studies can strengthen it or introduce counterevidence. When that happens, maintain it as a claim with evolving status and let the evidence determine promotion or removal. Use the same approach for conflicting evidence, as with vigabatrin.

Before analysis, ask:

- Does this paper bear on an existing claim?
- Does it strengthen or weaken an active research line?
- Does it conflict with the working model?
- Does conversation history contain relevant information about the reference genotype or framework that changes interpretation?
- Which part of the system would the analysis miss without current, meta, research or conversation context?
- Does the paper strengthen, narrow or reorganize any therapeutic rationale already in the current files or conversation?
- Should any previously discussed interventions be reinterpreted in light of the paper?

### 6.2 Deep-search escalation rule

Escalate analysis when a paper is highly relevant to the reference genotype, could change the model or claims, could open a new research line or could affect therapeutic strategy or biomarkers.

Escalation includes:

- full-text review when possible;
- investigation of secondary and latent information;
- active integration across papers;
- comparison with the current files and conversation history;
- explicit extraction of deeper inferences and research opportunities.

Determine what the paper lets LEGEND see more clearly than before.

## 6.3 Evidence weighting and reading discipline (v2)

### 6.3.1 Two independent axes for weighting

- **Study type** (review, preprint, primary study or RCT) determines evidentiary strength. A review corroborates; it does not create DATO (data). Treat a preprint as an `observation` pending peer review.
- **Recency** determines currency and importance. Do not downgrade a study because it is recent. A recent study can build on prior work and add a new finding at the frontier. Treat its new message as a reason for deeper analysis and new inferences.
- Stay open and critical. Recency can increase priority and inferential ambition. Certainty still depends on method and replication.
- Mark **FRONTIER** when a result is recent, comes from a credible group and carries a new message. When a recent study conflicts with an older baseline, decide weight by method and replication.

### 6.3.2 Use tools at the appropriate step

- **Extract and read.** Extract PDF text with page markers, for example with `pymupdf get_text`. Save it in `<working-dir>/`. This reduces token use and supports verbatim locators with a page and quote for each statement. Extraction prepares the text for close reading. Read the extracted text in detail. Inspect figures separately as images.
- **Reconcile the page count before declaring coverage.** Open the document with the parser you will use for sequential reading and record `len(document)`, with a separate count for the supplement. Reconcile any difference with the output of `file`, PDF metadata, the viewer or the landing page before recording the receipt. Report coverage against the pages the parser enumerated and you actually read.
- **Use keyword search only for technical work.** `grep`, `rg`, find-in-page and keyword searches can locate files, deduplicate registries, verify IDs or support audits after reading. Determine what warrants attention and what a study concludes through scientific reading.
- **Declare limited coverage when using targeted extracts.** Complete the full read before final analysis if a study is directly relevant to WWOX, tagged `CANONICAL_CANDIDATE`, `P0_FAST_TRACK` or `P1_HIGH`, relevant to safety, treatment, GT or ASO, potentially model-changing, or specifically designated important by the operator. Read long documents in sequential chunks. Keep `FULL TEXT LARGE — COMPLETE READING IN PROGRESS` until the full document has been covered.
- **Report coverage for every full text.** List the abstract, introduction, methods, results, figures, tables, discussion and any available supplementary material. Mark unread or unavailable material. `Evidence depth: full text reviewed` requires `coverage_status: complete_fulltext_read`.
- **Audit author and registry duplicates after the first read.** Use dedicated tools or technical text search during the horizontal pass.
- **Read in two passes.** First, a neutral vertical pass examines the paper on its own and captures epistemic labels and anchors before consulting LEGEND. Second, a horizontal pass checks duplicates, effects on claims, meta and the working model, wiki links and tensions.
- **Reserve subagents and orchestration for multi-paper batches, large cross-reference files and group analysis.** The pipeline is `wwox-scout → research-group-analyst → fulltext-dossier → legend-deepdive`.

### 6.3.3 Reviews and secondary sources

A review can corroborate the baseline; it does not create primary DATO. Queue each relevant primary study summarized by the review for its own full-text deep dive. A recent review by the source group can carry high importance as a current synthesis.

### 6.3.4 Tension pass (mandatory)

Look for confirmations and actively identify weakened claims, superseded framing and findings in tension. These discrepancies often yield the least obvious insights.

### 6.3.5 Transfer to the reference genotype by mechanism

For each relevant mechanism, assess transfer along three dimensions:

- **Genotype** — missense allele plus the c.1057-2A>G null allele, classified as N/M, intermediate class 2.
- **Model** — human, mouse, organoid or Drosophila.
- **Developmental stage** — state uncertainty when translating from a neonatal model window to a clinical window.

### 6.3.6 Methodology log

End an advanced deep dive with a short log of which steps added value and which yielded little. Use the record to improve the protocol empirically.

## 7. Required output structure

Include all of the following sections for the analysis to be valid.

---

### 7.1 Evidence depth

Include:

- title;
- year;
- study type;
- source;
- model (human, animal, organoid, in vitro or other);
- type of WWOX alteration;
- species;
- developmental stage;
- genotype relevance;
- evidence strength;
- full-text status;
- evidence depth.

---

### 7.2 Core message

Explain what the paper demonstrates directly, within the scope of its own findings.

---

### 7.3 Deep biological dive (mandatory core)

Analyze:

- protein domains;
- specific gene regions;
- the structure of the functional loss;
- activated or inhibited pathways;
- cellular compartments;
- cell types;
- timing across development and adulthood;
- the principal biological node;
- implied or explicit causal links.

Explain why the paper is biologically interesting. If this section is weak, the whole analysis is considered failed.

---

### 7.4 Data

Record what the study directly demonstrates.

---

### 7.5 Inference

Make each inference logical and traceable to data from the paper or its integration with the existing corpus.

For L2, translational inference, describe:

- what the paper suggests for the reference genotype;
- biological coherence;
- limits;
- compatibility with established findings.

---

### 7.6 Hypothesis and expansion

Include speculative ideas, new directions, second-order inferences and inferences drawn from earlier inferences.

For L3, pathway-driven expansion, a robust pathway can justify searching beyond WWOX to learn how it works, what alters it, how it has been modulated elsewhere and whether it suggests useful strategies or biomarkers. Label exploratory signals.

---

### 7.7 Context integration (LEGEND system)

Compare the paper with:

- working_model_current.md;
- claim_registry_current.md;
- paper_registry_current.md;
- literature_tracking_log_current.md;
- relevant meta and research lines present in the project.

State whether it confirms, strengthens, refines, challenges or contradicts existing work, or opens a new line.

---

### 7.8 Relevance to the reference genotype

Assess genotype, pathway, phenotype, developmental timing, therapeutic, biomarker and strategic relevance. Use the final classifications HIGH / MODERATE / LOW / BACKGROUND.

State whether the result changes a decision, supports only the rationale, constitutes a safety signal or has no direct impact.

---

### 7.9 Research expansion (mandatory)

Generate new research lines, pathways to explore and connections across domains. Consider relevant work in oncology, metabolism, neurodegeneration, immunology, mitochondria, glia, neural development, oxidative stress and bioenergetics.

---

### 7.10 Strategy space

Ask whether the evidence suggests:

- drugs already used elsewhere;
- modifiable targets;
- measurable biomarkers;
- plausible combinations;
- low-noise approaches compatible with the reference genotype;
- supplements or cofactors with a plausible biological rationale;
- drugs approved in other settings that could enter a theoretical repurposing project;
- combined or sequential strategies that warrant a dedicated deep dive.

Keep this work at the level of strategic exploration.

### Additional requirement

For each relevant paper, actively develop disciplined therapeutic inferences. Where appropriate, include supplements, cofactors, nutraceuticals with a biological rationale, small molecules, existing drugs for repurposing, theoretical repurposing approaches and biomarkers that could monitor a strategy.

Build those inferences in the context of the system. Keep current files as the source of truth and integrate relevant conversation history, current Markdown files, meta files, research lines, research candidates and the queue.

### Integration requirement

For each therapeutic inference, ask:

- Does the paper support a rationale already in the working model?
- Does it extend a rationale to a new intervention class?
- Does it make a theoretical repurposing project more plausible?
- Does it suggest biomarkers or readouts for a contemplated strategy?
- Does it correct or weaken a therapeutic idea already in conversation history or current files?

### Epistemic rule

- Label each proposal as rationale support, candidate idea, repurposing hypothesis or non-operational hypothesis.
- Keep strategy-space entries at the level of research hypotheses. Never turn strategy space into a direct clinical recommendation.
- If support for the reference genotype comes only from analogy, state that explicitly.
- Record biologically interesting and traceable ideas even when the signal is noisy.

---

### 7.11 Limits and uncertainty

Always state:

- study limitations;
- inference limitations;
- unresolved points;
- conflicts with other data;
- risk of overextending translation to other settings.

---

### 7.12 Commit impact

Assess effects on claims, the working model and research.

Permitted outputs:

- no update;
- Working Model BLOCK 2 only;
- flag for review;
- direct update potential.

Include a CHANGE LOG.

---

## 8. Advanced inference (mandatory)

Go beyond first-order inference. Attempt second-order inferences, connections across papers, hidden patterns, biological convergence, implicit pathway relationships and generative, traceable insights.

---

## 8.1 Hidden-message extraction (mandatory)

For relevant papers, systematically look for:

- the primary message stated by the authors;
- secondary findings they did not emphasize;
- latent biological implications;
- peripheral results that change the model;
- methodological details that raise or lower the paper's weight;
- cross-cutting signals opening a new research line.

Ask what an experienced researcher would recognize that a routine reading might miss.

## 9. Cross-domain inference

Seek analogies outside the paper's immediate domain, such as:

- tumors → metabolism;
- immunology → neuroinflammation;
- mitochondria → neural development;
- glia → excitability;
- myelin → bioenergetics.

Keep the chain traceable from pathway to WWOX claim to the original paper. An untraceable expansion is invalid.

---

## 10. Guard against excessive conservatism

Generate hypotheses, explore and draw defensible inferences beyond the explicit text. Label the epistemic level each time.

---

## 10bis. Figure retrieval

Inspect figures as images at their original resolution.

### Retrieval order

1. **OA package service** — `https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=<PMCID>`. If it returns `idIsNotOpenAccess`, proceed to the next route. An announced `href` may still return 404 on the HTTPS mirror. This occurred on 2026-08-10 for `PMC10770339`, which is CC BY and in the OA subset.
2. 🔴 **`https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/supplementaryFiles`** returns a ZIP containing figures and supplements. This route succeeded when the OA package and publisher CDN failed.
3. **Publisher CDN.** For Springer Nature use `https://media.springernature.com/full/springer-static/image/art%3A<DOI-encoded>/MediaObjects/<filename>`. This can supply the original at around 2000 px where PMC serves a display copy.

### Observed failure modes

- 🔴 **The XML may name the wrong file extension.** For `PMID 38182577`, JATS named `Fig1_HTML.jpg` but the CDN served `.png`. Requesting `.jpg` yielded seven HTML error pages. For `PMID 29724996` from the same publisher and journal, `.jpg` was correct. Verify the extension.
- 🔴 **A download may save error pages under figure filenames.** Twice on the same day, a download loop returned seven same-size HTML files that would otherwise have been fingerprinted and counted as figures. Check after each set of downloads:

  ```bash
  md5sum <dir>/*.png | cut -d' ' -f1 | sort -u | wc -l      # must equal the number of figures
  file -b <dir>/*.png                        # require PNG/JPEG
  ```

  If all digests are identical, no figure was downloaded. Identical digests have exposed failed downloads. This check already prevented two false readings.
- ⚠️ **PMC can supply a resized copy.** The `supplementaryFiles` endpoint also returns images at around 790 px. A panel can be recognizable at that size while an asterisk or axis label remains illegible. Use the original when reading significance markers. Record the resolution used in the locator's `anchor`.

---

## 11. Failure conditions

An analysis fails if it consists only of a summary or omits any of the following:

- deep biological analysis;
- distinction among data, inference and hypothesis;
- research expansion;
- strategy space;
- full-text status;
- context integration;
- reference-genotype relevance;
- commit impact.

---

## 12. Final check (mandatory)

Ask whether the result reflects a specialist researcher's analysis or only catalogs the study. Repeat the analysis if it only catalogs the study.

---

## 13. Required final output

End each DEEP_DIVE with:

1. Core scientific verdict.
2. Biological significance.
3. Reference-genotype relevance verdict.
4. Research expansion signals.
5. Strategy-space signals.
6. Therapeutic, supplement or repurposing signals.
7. Working-model and claim impact.
8. Change log.
9. Note on integration with conversation history and current files.
10. Next papers or research lines to investigate.
11. `FULLTEXT_READ_RECEIPT` for every paper analyzed. Read-only subagents return their receipts and the main session persists them before closing. A complete reread requires `reread_reason`. Retrieval or RAG alone does not count as reading.

---

## 14. Final principle

> Extract knowledge, develop inferences, test what extends beyond the authors' conclusions, read each paper in the context of the system, and look beyond pathways to therapeutic options, biomarkers and repurposing hypotheses.
