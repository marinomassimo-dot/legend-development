# Delegate brief: one complete full-text read (ADV-566 triage, IT 2026-12-06)

Role: producer. Model sonnet, effort medium (requested; the Orchestrator reads it back). Do not start agents. Do not commit. Do not record receipts. Hypothesis level; nothing here is medical advice. Public edition: no individual-level data.

## Paper

* **P318**: Tsuruwaka et al. 2015, PeerJ, "Loss of wwox expression in zebrafish embryos causes edema and alters Ca(2+) dynamics", PMID 25649963, PMC4312067, DOI 10.7717/peerj.727. Open access.
* (A second paper, P372, PMID 36498839, Lin 2022, is a later separate package; ignore it.)

## context_policy: SOURCE_FIRST

First pass: read the paper's own text and figures only. Before you finish the first pass do NOT open the working model, the claim registry, `paper_registry_current.md`, the discovery ledger or the open-questions map. Allowed before the source is opened: `python3 framework/scripts/fulltext_receipts.py status --pmid 25649963` (identity and what is already recorded), and the protocol `framework/protocols/fulltext_read_receipt.md` (read it whole: evidence-depth states, coverage map, verbatim locators, schema v2).

## Why a re-read

Two earlier receipts for this PMID are `partial_fulltext_read` (FTR-20260921-25649963-01, FTR-20261003-25649963-02, and a third FTR-20261029-25649963-01), with figures `unavailable`. The new receipt is `reread_reason: inadequate_prior_coverage`, `prior_receipt` = the latest of those (read `status` to get the right id). The earlier manifest is `disease-models/wwox/research/deepdive_manifests/PMID25649963.json`: you may read it for its structure, but your reading is of the article, not of that manifest's conclusions.

## What to do

1. Read the JATS XML `/home/desktop/legend-development/files/fulltext/PMID25649963_Tsuruwaka2015_PMC.xml` section by section: abstract, introduction, methods, results, every table, discussion, limitations (if present), references (state whether you checked them), supplementary (state `not_present` or `unavailable` with the reason from the XML).
2. **Inspect every figure as an image** (open the files in `/home/desktop/legend-development/files/fulltext/PMID25649963_assets/` with the Read tool; `peerj-03-727-g001..g004.jpg`). `captions_only` cannot support a complete read. For each figure: panel letters, what each panel shows, the unit and sample for each number you carry (embryos or cells or experiments; replicate unit; species and stage), and whether the text and the panel agree. Record the image SHA-256 you inspected.
3. Reading notes (markdown) in your folder: a compact dossier, labels on every number (panel/table row, unit, n, stage, species), a "text versus panel" check, limitations the authors state and ones you see. At the end of the first pass write the line `FIRST-PASS OBSERVATIONS COMPLETE -> PRIOR KNOWLEDGE ADMITTED FOR COMPARISON` and name what you admit next.
4. After that line only: you may query LEGEND with `python3 framework/scripts/registry_records.py get --pmid 25649963 --hops 1` and then answer: **what does this paper change, if anything, for the open premises (open_questions_map rows, `disease-models/wwox/research/drug_repurposing/batch_sci_20261105/map/open_questions_map.tsv`; grep by content, not by name) or for the repurposing cards (`disease-models/wwox/research/drug_repurposing/cards/`)? "Nothing" is a valid answer if you show what you checked.** Do not edit those files.
5. Stage the machine files in your folder (never in the repo tree):
   * `spec.json` for `python3 framework/scripts/manifest_scaffold.py --spec <spec> --root /home/desktop/legend-development --out <your folder>` (read the script's docstring and `build()`; follow an existing schema-v2 manifest for the field shapes). Locators: every statement you carry out has an exact verbatim sentence from the body (not the abstract) with section or figure and surface; visual locators bind to the inspected image hash. Numbers carry unit and panel.
   * the staged receipt JSON (`complete_fulltext_read`, full coverage map without `not_read`, `prior_receipt`, `reread_reason`, a `workflow` that names the route in past tense and never says what the ledger contains) in the shape `fulltext_receipts.py record --receipt` expects; do **not** run `record`. Run `python3 framework/scripts/staged_receipt_check.py --help` and use it on your staged file if it applies.
   * a proposed PAPER record text (`## PAPER NNN`-shaped, number left as `NNN`) following the shape of a recent complete-read record in `disease-models/wwox/registries/paper_registry_current.md` (open one for form only, after the first pass).
   Run `python3 framework/scripts/deepdive_manifest.py --workspace <a scratch copy is not needed> --artifact-workspace /home/desktop/legend-development --disease wwox --pmid 25649963 --verify-artifacts --require-current-schema` is the validator the Orchestrator will run on the manifest after copying it into `disease-models/wwox/research/deepdive_manifests/`; you may run the scaffold and read its output, and say what the validator would still need.

## Where you write

Only `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/it_adv566_20261206/complete_read_p318_20261206/` (this folder). Nothing else, except: if a figure image is missing from the shared `files/` tree, you may fetch it from PMC (open access) into `/home/desktop/legend-development/files/fulltext/PMID25649963_assets/`. No contact with authors; a 403 or challenge page is a result, report it. Never put an e-mail address into any request.

## Report (last message)

What you completed, which files, the real counts (figures inspected N of N, locators N, tables N), anything you could not complete and why, what the paper changes for the premises or cards (or "nothing" with what you checked), and the exact commands the Orchestrator should run next. If you stop early, write a `RESUME` line.
