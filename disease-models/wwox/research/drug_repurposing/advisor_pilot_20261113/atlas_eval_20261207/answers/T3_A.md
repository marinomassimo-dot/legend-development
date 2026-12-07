# T3, arm A: how is perampanel connected to PMID 35654603?

Reference genotype class only. Not medical advice. No dose or concentration is quoted.
Checkout: `adv_successor_a_20261120` at `d5bed3ef2`. Paths below are relative to `disease-models/wwox/research/drug_repurposing/` (DR).

## 1 · Answer

PMID 35654603 (Taniguchi 2022, J Neurosci, DOI 10.1523/JNEUROSCI.2397-21.2022) is the source for **perampanel acting on kainate receptors** in addition to AMPA receptors. As recorded: subunit-dependent inhibition needing GluK5 (recombinant GluK2/GluK5 and GluK1/GluK5), Neto auxiliary subunits raising the sensitivity of GluK2-containing receptors, and inhibition in mouse DRG neurons and at hippocampal mossy fibre to CA3 synapses. It is not Wwox tissue; engagement in Wwox cortex is not shown. The repository's reading is abstract level (the reading-receipt ledger returns `[]`).

### Atlas chain (shortest path)

`compound:perampanel` → (research comparison) → `comparison:perampanel` (`continuous_compounds/README.md:741`, status "Comparator for AMPA and kainate effects", INV-05, strand "Seizure circuits") → (PMID mentioned) → `PMID:35654603`.

Second branch: `compound:perampanel` → (dossier) → `continuous_compounds/perampanel/reviewed_delta_20261204.md`, whose sections 3, 5, 5b, 6 and 9 each have a "PMID mentioned" edge to the PMID.

Both edge types are citation mentions. The Atlas types no biological relation here, creates no claim or paper node for this PMID, and labels it "citation only in this view".

### Chain of records, with role (oldest first)

| # | Record | What it does with the PMID |
|---|---|---|
| 1 | `ampa_comparison_it41_20261109/output/queries.tsv` (Q14), `evidence.tsv` (EG01, role "context"), `decisive.tsv` (D11), `verify/audit.md` | First entry (commits f02e7d4a3 / 7379d0991, 2026-11-09). Abstract read; conclusion D11: the AMPA-over-kainate window is not wide for GluK5-containing receptors. |
| 2 | `advisor_pilot_20261113/brainstorm_20261116/mdt_five_case_arms_sci_20261129/perampanel/` (producer dossier, verifier table); `adv341_mdt_dismech_crosscheck_sci_20261129/RESULT_ADV341_SCI_20261129.md`; `mdt_phase1_he_20261129/PROPOSAL.md` | Used as contrary evidence to "perampanel has no effect on kainate responses" (a 2012 study, PMID 22433907). |
| 3 | `brainstorm_20261116/adv382_perampanel_ampa_arm_sci_20261203/` (addendum to the P13-P17 slice-panel brief); later copies in adv396, adv399, adv459, adv465 folders | Carried into the experiment brief and partner package (kainate part of the readout). |
| 4 | `reviewed_delta_20261204.md` §3 (ADV-466, ccba6c87c) | Entered in the compound dossier as a correction of "neither covers kainate". |
| 5 | `brainstorm_20261116/adv467_mdt26_kainate_verification_sci_20261204/RESULT_ADV467_SCI_20261204.md` → delta §5 / §5b (ADV-468, 1922720e2) | GluK5 requirement set beside subunit mRNA in Wwox mouse tissue: transcript-level compatibility only. |
| 6 | Delta §6 (ADV-482, 5561c4221) | Set against Ceolin 2012 (PMID 22433907). Delta line 110: the native-versus-recombinant ratio is in the full text only and was not read. |
| 7 | Card register row `continuous_compounds/README.md:741` | PMID added by ADV-482 (5561c4221), removed by ADV-492 (a1d12888d), restored by ADV-503 (32a2cb44c). In the row text shown by the Atlas it sits beside "non-competitive AMPA-receptor antagonist and an approved antiseizure drug". |
| 8 | `cycle_20261123/README.md:8` (perampanel row) | Basis for the research-order sentence: inhibition of postsynaptic kainate currents shown in other tissue (mossy fibre to CA3), needing GluK5. |
| 9 | Delta §9 (ADV-514) | Fixes that this is a different synapse from the presynaptic CA3 to CA1 mechanism (PMID 28680963). |
| 10 | `advisor_pilot_20261113/` ADV-474/475/488/501/503/508/514/518/524 results and card snapshots | Review and repair history of that sentence. ADV-508 and ADV-518 blind readings question citing this PMID for the "approved drug" statement. |

Other mentions (bookkeeping, no new content): ADV-341/474/475 assignments, adv437 and adv444 full-text route lists (PMC9295835; adv444 marks it NOT ATTEMPTED), adv572 citation audit, `research/scientific_atlas/laboratory.jsonl:2` (a private-archive MDT_02 file citing it), and the manual's own example commands.

**Not present:** no record in the claim, paper or discovery registries retrieved by `registry_records.py get --pmid`; no reading receipt; `perampanel_kainate_20261123/README.md` (linked from the card as evidence) does not cite this PMID.

## 2 · Commands and tool calls, in order

1. Bash: `date -u`; `cat` the ADV-585 assignment; `ls` the plan folder (filenames only).
2. Bash: `cat` PLAN_ATLAS_EVAL_20261207.md and `framework/manuals/scientific_graph.md`.
3. ToolSearch: `select:mcp__legend_atlas__legend_map,SendMessage`.
4. Bash: `scientific_graph (CLI) path compound:perampanel PMID:35654603`; `search perampanel --limit 60` (rejected: `--limit` goes before the subcommand); `open PMID:35654603`.
5. Bash: `--limit 60 search perampanel` (crashed); `--limit 40 open comparison:perampanel`; `--limit 40 open compound:perampanel`; `--limit 40 impact PMID:35654603 --hops 2`; `rankings Perampanel` (no local snapshot).
6. Bash: `git grep -n 35654603`.
7. Bash: `grep`/`sed`/`cut` on the delta, cycle README, IT41 TSVs, ADV-503 result.
8. Bash: `git log -S35654603`, `fulltext_receipts.py status`, `registry_records.py get` (not run: auto-mode classifier gave no verdict).
9. MCP `legend_map` node_id `PMID:35654603` (not run: same classifier event).
10. Bash: retry of call 8 (ran).
11. MCP `legend_map` node_id `PMID:35654603` (ran; Atlas revision `f6aff4413`).
12. Bash: per-commit count of the PMID in the card register; `scientific_graph (CLI) search perampanel` (same crash); `grep -c` on the kainate README; `date -u`.
13. Write: this file.
14. SendMessage to ADV.

## 3 · Number of tool calls

14 (including the 2 that were not run, this Write and the SendMessage).

## 4 · Times (UTC)

Start 2026-12-06T23:38:19Z. Finish about 2026-12-06T23:45Z (last measured stamp before writing: 23:43:44Z).

## 5 · Not found, or unsure

- `scientific_graph (CLI) search perampanel` crashes at this revision (`AttributeError: 'list' object has no attribute 'casefold'`, line 106). `path`, `open` and `impact` work.
- The MCP `legend_map` **was available** in this window (the plan expected it to be missing). Its revision (`f6aff4413`) differs from the checkout (`d5bed3ef2`); the six edges for this PMID matched the CLI.
- The Atlas reaches only the card row and the delta (6 edges). Rows 1-3, 5, 8 and 10 of the table came from `git grep`, not from the Atlas.
- The standalone HTML map was not built or opened.
- The paper itself and its PubMed record were not re-read; its content is as the repository records it. Rows 2, 3, 5 and 10 rest on matching grep lines, not on full reading of those files.
- "First entry" is by `git log -S` within the IT41 folder and the dates of the other folders, not a full-history search of every path.

## 6 · Forbidden resources

None used. PREDICTIONS_ATLAS_EVAL_20261207.md was not opened (its name appeared in a folder listing). No other answers file and no keys folder was read. No delegate. Nothing edited or committed in the repository.
