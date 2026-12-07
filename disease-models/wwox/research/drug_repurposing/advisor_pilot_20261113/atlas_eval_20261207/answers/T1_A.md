# T1, arm A (with the Atlas): compound cards that name PMID 30290271

Worktree HEAD `d5bed3ef23e1`. Reference genotype class only. Not medical advice.

## 1. Answer

Root: `disease-models/wwox/research/drug_repurposing/`

`cards_early/`: **no file names PMID 30290271.**

`continuous_compounds/`: three compound folders, five files.

| Folder | File (line) | How it is named | Role |
|---|---|---|---|
| `celecoxib/` | `first_comparison_20261127.md` (9) | PubMed link, "Hussain et al., abstract" | **Evidence**: WWOX starting observation (glial reactivity, cytokines, fewer inhibitory-interneuron-marker cells in global KO hippocampus), with a stated transfer limit |
| `celecoxib/` | `pretest_20261127.md` (5) | PubMed link, "Primary study abstract" | **Evidence + caution**: premise of the hypothesis; the joint observation allows several causal orders and cannot establish direction |
| `celecoxib/` | `evidence_and_disposition_20261127.md` (23) | only inside the dossier link path `PMID30290271.md` | **Caution** (WWOX stress test): glial-state premise; no seizure-burden measurement in those animals, order relative to activity unresolved |
| `minocycline/` | `matrix_activity_and_disposition_20261127.md` (7) | PubMed link, "Primary hippocampal counts" | **Evidence**: WWOX starting condition (fewer PV-marker-positive cells), with the caveat that loss and delayed expression are not separated |
| `folinic_acid/` | `held_audit.tsv` (34) | bare PMID row, all three term flags zero | **None of the three roles**: one row of a negative-search screening table (folate/CSF terms), linked from `decision.md` |

No file in either folder uses the paper as a **comparator** (a contrasting model, drug or arm). The "comparison" table in `first_comparison` lists it as the WWOX baseline row, which I read as evidence.

If "compound cards" means only prose records, the answer is `celecoxib/` (3 files) and `minocycline/` (1 file). `folinic_acid/` names the PMID only in a data table.

Outside the asked scope (seen through the Atlas): `cards/J01_glial_reactivity_modulation.card.json` and `cards/L01_nrf2_axis.card.json` also link to this PMID. I did not assess their role.

## 2. Commands and tool calls, in order

1. Bash: `date -u`; `cat` of `assignments/ADV-585.md`, a first (wrong) plan path, and `framework/manuals/scientific_graph.md`
2. ToolSearch: load `legend_map`, `legend_sources`, `legend_evidence`, `legend_overview`, `SendMessage`
3. Bash: `cat .../atlas_eval_20261207/PLAN_ATLAS_EVAL_20261207.md`
4. MCP `legend_map(node_id="PMID:30290271", limit=50)`: **error** ("Error executing tool legend_map")
5. Bash: `scientific_graph.py --limit 100 open PMID:30290271`; `... impact PMID:30290271 --hops 2`; `... search 30290271` (**search crashed**)
6. Bash: `scientific_graph.py --limit 100 --json open PMID:30290271`, source paths listed with an inline Python script; `grep -rnw 30290271` and `grep -rlw` over the two folders; `ls`
7. MCP `legend_map(query="30290271", limit=20)`: worked, returned source locators, no compound-folder record in the 20 shown (of 24)
8. Bash: `grep -rn 30290271` (without `-w`) over the two folders; `sed -n 21p` of the celecoxib disposition file; `grep -rniE` for DOI, receipt ID and "Hussain"
9. Bash: read context in the folinic acid, minocycline and celecoxib files
10. Bash: `mkdir -p` answers folder, `date -u`, `git rev-parse HEAD`
11. Write: this file
12. SendMessage to ADV

## 3. Number of tool calls

12 up to and including the first SendMessage. That send reported "unconfirmed" delivery, so three more followed: ListAgents, one retry (also unconfirmed) and this edit. Total 15.

## 4. Times (UTC)

Start 2026-12-06T23:37:22Z. Finish about 2026-12-06T23:40:30Z (last clock reading 23:40:19Z, before writing).

## 5. Limits, uncertainties, Atlas observations

- **The Atlas alone was incomplete for this question.** `open PMID:30290271` listed only one file under `continuous_compounds/` (`celecoxib/evidence_and_disposition_20261127.md`, reported at line 21 while the mention is on line 23). It missed `first_comparison`, `pretest`, `minocycline` and `held_audit.tsv`. These came from grep.
- `grep -w` also misses the disposition file, where the PMID appears only as `PMID30290271`.
- `scientific_graph.py search 30290271` fails with `AttributeError: 'list' object has no attribute 'casefold'` (`framework/scripts/scientific_graph.py:106`).
- The MCP `legend_map` **was available** in this window (the plan expected it to be absent). The node lookup failed and the query worked. The MCP served revision `f6aff4413bcc`, not the worktree HEAD.
- The standalone HTML map was not built or opened.
- Search was by PMID, DOI, receipt ID and the author name "Hussain". A mention of the findings with none of these would be missed. `carisbamate/` cites a different Hussain paper (PMID 36828035) and is excluded.
- `cards_early_it13_p22_20261031/` is a separate folder, outside the question, and was not searched.
- The role labels are my reading of the cited lines and their surrounding text; the files do not declare roles.

## 6. Forbidden resources

None. Arm A has no forbidden Atlas resource. I did not read the predictions file, the keys folder or other answer files.
