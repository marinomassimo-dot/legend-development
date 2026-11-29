import sys
role, case, out = sys.argv[1], sys.argv[2], sys.argv[3]   # role: B | Aprime | V ; case key
O = '/home/desktop/.claude/jobs/eba07919/tmp/mdt_arms'
FZ = '/home/desktop/legend-development/.claude/worktrees/sci_bm_frozen_c10e7dc9e'
D = 'disease-models/wwox/research/drug_repurposing'
cases = {
 'oxcarbazepine': ('oxcarbazepine (and its metabolite mixture)', f'{D}/continuous_compounds/oxcarbazepine/ ; {D}/continuous_compounds/README.md (rows on oxcarbazepine) ; {D}/research_portfolio.tsv (rows naming oxcarbazepine or its metabolite)'),
 'nicotinamide_riboside': ('nicotinamide riboside', f'{D}/continuous_compounds/nicotinamide_riboside/ ; {D}/continuous_compounds/README.md (rows on nicotinamide riboside) ; {D}/research_portfolio.tsv (rows naming it)'),
 'lithium': ('lithium (GSK3 inhibition)', f'{D}/cards/G01_lithium_gsk3.card.json and .packet.json ; {D}/fig7_quant_ethosuximide_lithium_sci_20261115/ ; the decision dossier OPP-04 (find it: grep OPP-04 under {D}/advisor_pilot_20261113/brainstorm_20261116/) ; {D}/continuous_compounds/README.md ; {D}/research_portfolio.tsv (rows naming lithium)'),
 'ethosuximide': ('ethosuximide', f'{D}/ethosuximide_*_20261123/ (all eight folders) ; {D}/fig7_quant_ethosuximide_lithium_sci_20261115/ ; decision dossier OPP-03 (grep OPP-03 under {D}/advisor_pilot_20261113/brainstorm_20261116/) ; {D}/cards/H01_apinocaltamide_ttype.* is a different compound, do not use ; {D}/cards_early/EB-ETX-01.card.json ; {D}/continuous_compounds/README.md ; {D}/research_portfolio.tsv'),
 'perampanel': ('perampanel', f'{D}/perampanel_20261122/ ; {D}/perampanel_*_20261123/ (ampa_splicing, developmental_activity, gria2_editing, kainate) ; {D}/continuous_compounds/README.md ; {D}/research_portfolio.tsv'),
}
name, starts = cases[case]
common_rules = f"""
HARD RULES (all roles)
* Model: sonnet. Effort: high (the Agent tool has no effort parameter; this brief states it). One bounded task. No spend, no outside contact, no gates, no LINT, no repository tests, no background jobs, no git writes, no receipts, no `curl` with a browser user-agent. Do not retry a 403 or a challenge page: record it as a result. If a refusal or safeguard stop happens, say so in your file and do not work around it.
* Your repository is a FROZEN snapshot: {FZ} (commit of 2026-11-29 11:06 UTC). Read only there. Do not cd elsewhere, do not read any other worktree or checkout. Later material is deliberately absent; its absence is not a gap to report.
* Held full texts and figures (read only) are under /home/desktop/legend-development/files/fulltext/ and /home/desktop/legend-development/files/figures/ . Never open or search anything under /home/desktop/legend-development/files/coordination/ , nor any path matching files/adv174* or files/adv175* . Do not open PMID 42422765.
* Never copy a dose, schedule, titration, regimen or administration advice, and never any detail about any individual person. Drug concentrations in plasma, CSF, brain or tissue from a published source ARE research data: you may tabulate them with matrix, free or total, species, age, source and assumption, but write nothing that reads as a prescription. If a source passage is a dosing sentence, skip it and write "skipped: dose/regimen text". Reference genotype class only. Nothing is medical advice.
* Before writing "not held", "new", "used" or "never": resolve PMID, DOI and PMC id; check `python3 framework/scripts/fulltext_receipts.py status --pmid <PMID>` run from the repository root of the frozen snapshot (prints [] when nothing is recorded); search tracked files and held full texts by PMID, DOI and first author plus year. A negative states date (2026-11-29), exact query or string, and corpus. Never write "never"; write "not found after: strings, corpus, date".
* Every sentence that says what a source shows carries a verbatim anchor sentence in quotation marks with its locator (file and section, or PMID and section), or the word INFERENCE. A species, preparation, vector or causal verb appears only if it occurs in the anchor text. Put the authors' own limit sentence beside any "so what". A quantifier carries its unit and replicate unit (animal, cell, patient, slice) and species. A value read from a figure says "by eye". Label every number carried from a table by file, sheet or panel, and row.
* Two reports built on one paper count as one source. Two speculative hypotheses that fit each other confirm neither. Scientific interest, evidence maturity, safety and Clinical Actionability stay four separate lines.
* Budget: at most 45 tool calls in total. Read file ranges (grep -n, sed -n, head) instead of whole large files. A stop for budget is a valid outcome: say what was not read.
* Write exactly ONE file: {out} . Your reply is that path and at most 100 words. Write the file in English.
"""
q = open(f'{O}/question_table.md').read()
if role in ('B','Aprime','Aq'):
    tpl = 'template_with_block.md' if role=='B' else 'template_no_block.md'
    task = f"""# Delegate brief: produce a comparative decision dossier on {name} (hypothesis level; research support for specialist evaluation; not medical advice)
{common_rules}
THE TASK
Case: {name}. Reference genotype class: WWOX developmental and epileptic encephalopathy.
Starting points inside the snapshot (paths are starting points, not a closed list; follow the links they contain): {starts}.
Step 1. Read what LEGEND already holds on the case (the starting points and the analyses they link). Do not skim: the dossier must say what is already established and by which source.
Step 2. Produce a decision dossier following the template at {O}/{tpl} (read that file first and fill its fields; adapt where the case needs it; "unknown" is a complete answer). {'The template contains a section 1a (an added block of eight lines): fill it in full, each line answered or marked unknown, none, or not assessable.' if role=='B' else 'Follow the template as given.'}
Step 3. Bounded new reading: you may open at most 12 sources that the existing material does not already read in full, chosen because they could change a link of the chain or the decision. Prefer primary originals and held full texts; PubMed through the search tool; the fetch tool for open pages. Record for each new source: ids resolved, read depth (abstract only, full text, figure), what you used it for.
{(
"Step 4. After the dossier add a final section \"Answers to the question table\" answering each row of the table below in at most three sentences with locators, or \"not answered by this dossier\". Items under D1 to D7 are discovery prompts: answer yes or no, and if yes give the evidence and what observation would break it. Do not invent: \"no\" and \"none found after: strings, corpus, date\" are complete answers.\n"+q+"\n") if role in ('B','Aq') else (
"Step 4. Method: follow the standing method of the repository for drug-repurposing packages, section \"Standing method\" of disease-models/wwox/research/drug_repurposing/roadmap_current.md in the snapshot (read that section before you start; it is the only method text you are given besides the template). Where it asks for competing explanations and expected observations before a new analysis, write them. State in the dossier what changes, if anything, in the earlier assessment, priority or next experiment, and why; \"nothing changes\" is a complete answer.\n")}
Step 5. End the file with a short table "Sources newly opened" (id, depth, used for) and "Not done" (what you did not read for budget reasons).
Write the dossier for a reader who has not seen the repository: define each term at first use. Maximum about 2,800 words in the dossier body.
"""
else:
    task = f"""# Delegate brief: independent verification of a decision dossier on {name} (hypothesis level; not medical advice)
{common_rules}
THE TASK
You verify one dossier, read from: {sys.argv[4]} . You did not write it and you have not seen any other text on this case. Do not look for or read any other dossier on this case in the snapshot beyond what is needed to check a citation.
Step 1. Read the dossier. List every statement that says what a source shows, every number, every "not found/new/not held/never" statement, and every decision or priority it changes (aim for the 25 to 40 that carry the conclusions).
Step 2. For each, open the cited source yourself (held full text under files/fulltext, figures, or PubMed) and check: anchor quote present verbatim and at the cited locator; number, unit, replicate unit and species right; claim not stronger than the source; limit sentence. Classify each: CONFIRMED, CONFIRMED-NARROWER (say how), ERROR (say what is wrong and what the source says), UNVERIFIABLE (say why: not reachable, paywalled, locator absent). Re-run at least 3 of its negative searches with different strings and report whether you find the thing.
Step 3. For every source the dossier cites, run: grep -rl "<PMID>" over the snapshot's {D}/ tree and report the first three paths, or "absent from the snapshot (grep of PMID, date 2026-11-29)". This objective datum shows which sources LEGEND already held before this dossier.
Step 4. Output: one table (item no, statement short, source, status, note), then a list "Source errors introduced" with counts, then "Items the dossier presents as new, with whether the source is absent from the snapshot", then a dated search log. Recompute every ratio you print.
"""
bp=out.replace('_out.md','_brief.md')
open(bp,'w').write(task)
print(bp,len(task))
