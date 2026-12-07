# T1, arm B (without the Atlas): compound cards naming PMID 30290271

Reference genotype class only. Not medical advice. Research use.

Source: Hussain et al., 2019, Neurobiology of Disease (DOI 10.1016/j.nbd.2018.09.026, PMCID PMC7104842): two-week systemic Wwox-null mouse hippocampus, interneuron markers and glial reactivity.

All paths are under `disease-models/wwox/research/drug_repurposing/`.

## 1. Answer

Three compound folders under `continuous_compounds/` name the PMID: `celecoxib/`, `minocycline/`, `folinic_acid/`. `cards_early/` has none.

| Folder / file | How it is named | Role |
|---|---|---|
| `continuous_compounds/celecoxib/first_comparison_20261127.md` (line 9) | PubMed URL | Evidence (WWOX starting premise: glial reactivity, inflammatory cytokines, fewer interneuron-marker cells; abstract depth), with its own caution: cross-sectional, prostanoids and matched activity unmeasured |
| `continuous_compounds/celecoxib/pretest_20261127.md` (line 5) | PubMed URL | Evidence (premise of the prediction) plus caution: causal order between inhibitory deficit, activity and gliosis is open |
| `continuous_compounds/celecoxib/evidence_and_disposition_20261127.md` (line 23) | Dossier link `fulltext_dossiers/PMID30290271.md` (PMID only in the file name) | Evidence (glial-state premise) plus caution: no seizure-burden measure in those animals, order relative to activity unresolved |
| `continuous_compounds/minocycline/matrix_activity_and_disposition_20261127.md` (line 7) | PubMed URL | Evidence (primary hippocampal PV-marker counts, via the INV-15 audit) plus caution: lower counts can mean cell loss, delayed PV expression, or both |
| `continuous_compounds/folinic_acid/held_audit.tsv` (line 34) | PMID as a data row | None of the three: one row of a held-full-text screen for folate and CSF terms, all flags zero. A screened source with no hit, not support for the compound |

Same paper named by another identifier only (not by PMID):

| File | How | Role |
|---|---|---|
| `continuous_compounds/minocycline/README.md` (line 5) | PMC URL (PMC7104842), "WWOX primary" | Evidence (starting premise: lower PV and NPY immunoreactivity, reactive glia) |

No card uses the paper as a comparator (a contrasting arm or counter-example). It serves as the WWOX-side premise; the comparators in those cards are other studies.

Not counted:
- `losigamone/`, `proglumide/`, `safinamide/`, `valnoctamide/` and the programme `continuous_compounds/README.md` carry the tag `INV-15`. In the lines inspected it is a programme/theme tag, not a citation of this paper.
- "Hussain" in `carisbamate/reviewed_delta_20261205.md` is the 2023 P47T paper (PMID 36828035), a different study.
- `celecoxib/reviewed_delta_20261205.md` does not name the paper.

Outside the question (the plan's wording also says "registers"; files under `disease-models/wwox/registries/` with the PMID, roles not analysed except as visible in the matching line): `claim_registry_current.md` (CLAIM 005 source and genotype caution), `paper_registry_current.md` (PAPER 006 and a duplicate history record; a note on a different Cre driver), `literature_tracking_log_current.md`, `working_model_current.md`, `working_model_history.md`, `reading_state.md`, `batch_queue.md`, `fulltext_read_receipts.jsonl`, `corpus_seed_pubmed_20260705.tsv`, `corpus_seed_pubmed_20260805.tsv`, `corpus_seed_pubmed_20260806.tsv` and `.jsonl`.

## 2. Commands and tool calls, in order

Run from the worktree `adv_successor_a_20261120` (the shell moved into subfolders along the way).

1. Bash: `date -u`; `cat` of ADV-586.md; `ls` of the atlas_eval_20261207 folder (file names only).
2. Bash: `cat PLAN_ATLAS_EVAL_20261207.md`; `ls continuous_compounds cards_early`; `grep -rln "30290271" continuous_compounds cards_early`.
3. Bash: `grep -rn "30290271"` in both card folders and in `disease-models/wwox/registries`.
4. Bash: alias grep (DOI, PMCID, "Hussain", receipt id, PAPER 006) in the card folders; `head` of `held_audit.tsv`; `grep held_audit` in `folinic_acid/`; `ls` of the three folders.
5. Bash: `cat` of the citing files (failed: wrong relative path).
6. Bash: `cat` of the celecoxib and minocycline documents, `folinic_acid/held_audit.py`, `continuous_compounds/README.md` (head).
7. Read: the saved output of call 6.
8. Bash: grep for CLAIM 005, INV-15, pv_inv15, BK5, PMID30290271, PMC7104842, PAPER 006, DOI fragment; list of binary files and folinic receipts; `git status --short`; `date -u`.
9. Bash: `pdftotext` plus grep over the 7 PDFs (no hit); then a context grep for INV-15 that hit a regex complexity limit and hung.
10. ToolSearch: load TaskStop and SendMessage.
11. TaskStop: stop the hung command of call 9.
12. Bash: Python print of the INV-15 context.
13. Bash: write this file.
14. SendMessage: notify ADV (after this file is written).

## 3. Number of tool calls

14, counting the write of this file and the final SendMessage.

## 4. Times (UTC)

Start: 2026-12-06T23:37:13Z. Finish: 2026-12-06T23:42:00Z.

## 5. Not found / unsure

- `registry_records.py` was not used; plain grep covered the question.
- Cards that depend on the finding without any identifier (for example a sentence about fewer PV cells in the Wwox-null hippocampus with no link) would be missed.
- INV-15 context was inspected only for part of the tagged files.
- Roles are my reading of the citing sentence; the cards do not label them.
- The paper itself was not reopened; its description rests on the cards and register lines.
- `held_audit.tsv` was located by content; I did not rerun the screen.

## 6. Forbidden resources

None used: no `scientific_graph (CLI)`, atlas HTML, `scientific_graph.md`, graph_curator or `legend_map`. The predictions file, the keys folder and other answer files were not read (the predictions file name appeared in an `ls`).
