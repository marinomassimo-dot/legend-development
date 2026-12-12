# Operator manual — running LEGEND

> **Public edition — de-identified, generic.** The day-to-day operating guide: session types, what to load, which mode to declare, when a batch commit is allowed, and the safety gates around it. It contains method only — no individual, no clinical content, no case history. Paths refer to the public three-layer structure (`framework/`, `disease-models/<disease>/`); the private N-of-1 overlay is not part of this repository. **Not medical advice.**

---

# OPERATOR_MANUAL.md
# Operating guide for LEGEND
# Version: v1.1 — freeze-ready

---

## Purpose

Keep operational effort as low as possible while maintaining system quality.

> LEGEND reasons through the work. The operator performs clear, simple, verifiable steps.

---

# 1. Session profiles

Choose and declare `SESSION_PROFILE` based on the task. The profiles are `HARNESS`, `MINIMAL`, `STANDARD` and `FULL`. Use `MINIMAL` when the task is unspecified. A mixed task applies the relevant scientific profile before starting scientific work. Load the new profile's context if the task changes.

## 1.0 HARNESS session — technical maintenance

**When to use**
- Code, tests, documentation, skills, governance or tools, with work limited to technical maintenance.

**Load**
- The startup chain in `AGENTS.md` and `CLAUDE.md`, including the state manifest, instructions and governance, assigned role contract, protocol index and required startup and closing skills.
- Implementation files, protocols and tests relevant to the task.
- Scientific registries only when required for technical inspection. Find the relevant identifiers or structure and read the complete relevant records or sections. Expand the reading as far as the dependency requires.

**Verify**
- Run structural LINT. The program reads files from disk without loading their contents into the model context. Scientific reading requires a separate pass.
- Run the checks and regressions required by `LEGEND_CORE.md` §21e.

Before analyzing a study, reaching scientific conclusions or propagating evidence, switch to the relevant scientific profile and load its context. Full-text reads, receipts, locators and `BATCH_COMMIT` follow their own requirements.

## 1.1 MINIMAL session — focused work

**When to use**
- Study triage.
- A single analysis.
- A local finding.

**Load**
- For WWOX orientation, discovery and ranking, researchers can consult the [scientific graph](scientific_graph.md) at any point or follow an external lead. Open the complete record to verify context, counterevidence and decisions. Load the working model and claim registry in full when comparing against the overall state. In the [historical benchmark](../eval/benchmarks/BENCH-I-CLAIM-RETRIEVAL/I3_DECISION.md), PMID retrieval omitted relevant claims. Empty searches and individual graph paths have limited coverage. Follow the order below for the first read of a source.
- Retrieve `paper_registry_current.md` and `literature_tracking_log_current.md` **by record**. They were 402 KB and 480 KB on 2026-09-11 and grow with each commit. Retrieve complete records with:

  ```bash
  python3 framework/scripts/registry_records.py get --pmid <PMID> --hops 1
  ```

  The command distinguishes record identity from incidental mentions. It returns each full record with its path, identifier and digest, resolves declared links and reports ambiguities, unresolved links and exclusions. Empty results return a nonzero exit code and an explicit message, leaving scientific completeness unestablished.
- For a first read (`context_policy: SOURCE_FIRST`, [full-text reading receipt](../protocols/fulltext_read_receipt.md#before-reading-context-policy)), begin with `paper_packet.py packet --pmid <PMID>`, the stated question or analytical lens and the source integrity facts. Load the registries for comparison **after** the initial pass through the source.

**Scope**
- Omit meta, commits and the research layer in this profile.

---

## 1.2 STANDARD session — scientific work

**When to use**
- Relevant new studies.
- Structured findings.

**Load**
- For a research question, start with the graph (§1.1). Open the full working model and claim registry for a global comparison or scientific modification.
- Retrieve `paper_registry_current.md` and `literature_tracking_log_current.md` **by record** with `registry_records.py get`, as in §1.1. Use `--hops 2` or `--theme` if comparison raises a new question. Expand the context explicitly at that point.
- The meta index and relevant meta files.
- For a first read, load the above material **after** the initial pass through the source as in §1.1.

**Do**
- Update claims.
- Update meta.

---

## 1.3 FULL session — commit

**When to use**
- End of a cycle.
- New meta.
- A change to the model.

**Load**
- Every file across all layers. FULL requires both large registries in full because propagation of a `BATCH_COMMIT` affects records that queries alone cannot identify in advance. Use selective record retrieval in other profiles.

**Do**
- Complete the commit.
- Apply the propagation checklist.

---

## Profile selection

> Reserve FULL for work that requires its scope.

---

# 2. Files to use

## Scientific core (MINIMAL / STANDARD / FULL. See §1.0 for HARNESS.)
- Working model and claim registry. Use the graph to orient and search. Read the full files for global verification or a FULL session.
- `paper_registry_current.md`. Retrieve complete records with `registry_records.py get`. Load the entire file in FULL.
  > See [framework/scripts/README.md](../scripts/README.md) for tool selection.
  > 🔴 Read the two large registries through the record tool. A `grep` fragment can omit adjacent caveats, conflate `identity` with `mention` and omit the commit.
- `literature_tracking_log_current.md`. Retrieve complete records. Load the entire file in FULL.

> Both large registries remain canonical on disk. Selective retrieval derives each response from the current file at the time of the request and reports its source digest, so a stale citation is detectable.

## Meta, as needed
- `meta_index_current.md`
- The relevant `meta_*.md` files.

## Research, advanced use
- `research_lines_current.md`
- `research_candidates_current.md`
- `full_text_queue_current.md`

---

# 3. File management on Android

## Suggested structure

Keep all of the system's Markdown files in one folder, `WWOX_LEGEND/`.

---

## Starting with files in separate locations

On Android:

1. Open File Manager.
2. Create the `WWOX_LEGEND` folder.
3. Move each file into it.

---

## File selection

> Verify files selected from Recents before using them.

---

# 4. After a commit

When LEGEND produces output:

1. Download the file. It appears in Downloads.
2. Open it.
3. Choose Move or Copy to.
4. Select `WWOX_LEGEND`.
5. Overwrite the existing file.

---

## Replacement

> Replace the previous file with the new version.

---

# 5. Errors to avoid

## In priority order

### 1. Wrong version
Loading an old file from Recents can corrupt the system state.

### 2. Duplicate files
Examples:
- file (1).md
- file_new.md

### 3. Updates left in Downloads
The system continues reading an older copy and falls out of sync.

### 4. Partial commit
Updating only some files creates inconsistencies.

### 5. Manual edits outside the system
The system cannot use an updated file until it is reloaded.

---

# 6. Checks before a FULL session

## CURRENT
- Confirm all files are present.
- Check for duplicates.

## META
- Confirm consistency with the meta index.

On Android:

1. Open `meta_index_current.md`.
2. Read the names of the active meta files.
3. Go to `WWOX_LEGEND/`.
4. Confirm each listed meta file exists.

A missing file listed in the meta index indicates an inconsistency.

## FILESYSTEM
- Use the correct folder.
- Keep working files outside Downloads.

## COMMIT
- Confirm the most recent commit has been applied.

---

## Decision

- Checks pass → FULL
- Uncertainty → STANDARD
- A problem → STOP

---

# 7. Recovery

If uncertain, load `working_model_current.md`, `claim_registry_current.md` and `meta_index_current.md`. Retrieve the relevant records from both large registries using `registry_records.py get`. Then ask:

> “Check the loaded files for consistency and tell me whether I can commit or need to reconcile them.”

---

# 8. LEGEND output and operator actions

LEGEND lists the files to create, files to update and files it did not modify.

Save, replace and reload the files it specifies.

---

## Required change log

LEGEND produces a change log for every modified file. It records additions, changes and any anomalies, such as nonstandard claim statuses.

Read the change log to see what changed. The operator must not interpret or modify it: zero interpretation, zero manual editing. Include the change log with the commit.

---

# 9. Operating principle

> Prefer STANDARD when the state is uncertain.

---

# 10. System responsibilities

The system depends on its files staying consistent and in sync. LEGEND is responsible for file contents. The operator is responsible for the state of the files.

---

# SESSION TYPES — AUTOPILOT-ERA ADDITIONS

*(Workflow additions to the context profiles in §1. Profile selection and load lists live
there; this section adds the applicable scientific workflow.)*

**Always read the state manifest first**, in every session type. It is the first load target, not
an optional extra, and `current_state: READY` is confirmed before analytical work begins.

Every profile applies `legend-start`, `legend-capability-scout` and `legend-session-takeaways`.

**Harness** — technical maintenance follows §1.0 and the harness lifecycle in `LEGEND_CORE.md`
§21e. A framework change does not by itself require a Full scientific session.

**Minimal** — if studies are supplied, apply intake triage, the batch inferential
sweep and the priority matrix. No commit required.

**Standard** — with a study list, use
the autopilot by default and continue autonomously through ingest / full-text / deep-dive /
discovery / therapeutic fan-out where the gates allow. Produces commit candidates; propagation
happens only through `BATCH_COMMIT`.

**Full** — scientific bootstrap, scientific recovery, batch consolidation and meta propagation.
Rigorous commit mandatory. First-run laboratory setup follows `BOOTSTRAP.md`.

> Prefer a clean Standard session over a Full session on uncertain state.

---

# Final principle

> Better to block a commit than to lose months of research.
