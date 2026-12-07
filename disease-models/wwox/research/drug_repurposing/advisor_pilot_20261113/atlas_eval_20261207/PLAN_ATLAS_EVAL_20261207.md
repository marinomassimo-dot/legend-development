# Atlas evaluation (ADV host, 2026-12-07, operator mandate: 8 hours autonomous)

Operator questions: (1) is the Atlas (the WWOX knowledge graph: `scientific_graph.py`, the standalone `atlante/` HTML, the read-only MCP `legend_map`) actually used? (2) systematically or opportunistically? (3) does it help (fewer tokens, more generative capacity)? (4) can it be improved? Optional: mine external graph-RAG systems (nebula, graphrag, LightRAG, graphify), install and try, then delete.

## Method (fixed before any result)
- E1 usage mining: structured tool calls (not word mentions) in the local session transcripts: CLI `scientific_graph.py <subcommand>`, MCP `legend_map`, `atlante` HTML opened or grepped; by session, role, date; compared with the instructions that mention it (CLAUDE.md router row, scientific_graph manual, skills).
- E2 paired benchmark: six tasks (below), each answered by two fresh sonnet/medium windows that do not see each other: arm A starts from the Atlas (CLI and HTML; MCP is not configured in background windows and is recorded as such), arm B is forbidden the Atlas files and tools and uses registers, grep and sources. Metrics from the transcripts: turns, tokens (input new, cache read, output), wall time. Quality: blind grading against a key made by ADV from exhaustive search, plus a blind rubric for the generative task. Pre-registered predictions: PREDICTIONS_ATLAS_EVAL_20261207.md.
- E3 external mining: four fresh windows each read one system (repository cloned shallow into its own temporary folder, deleted afterwards) and write a design card; no paid API call, no data of the laboratory leaves the machine (no indexing of our corpus by a hosted model). Installation allowed only inside a temporary virtual environment, removed afterwards.
- E4 synthesis (ADV): answers to the four questions with measured numbers, a ranked list of Atlas improvements with cost.

## The six tasks (identical text to both arms; the key is held by ADV outside the repository)
- T1 consumers: Which compound cards or registers in this repository cite PMID 30290271 and in which role (evidence, comparator, caution)? List files.
- T2 source inventory: What do the held sources and registers contain that measures parvalbumin-positive cell counts in Wwox loss? Give the PMIDs and what each measures.
- T3 path: How is perampanel connected to PMID 35654603 in the repository? Give the chain of records.
- T4 impact: If the claims of PMID 34268881 were withdrawn, which cards, claims and open questions would need review? List with files.
- T5 open questions: Which open questions or needs concern the chloride gradient or GABA-A polarity in Wwox models, and what is each one's status?
- T6 generative: Propose three testable hypotheses linking GSK-3 signalling and myelination in Wwox loss, each with the repository records that support it, the closest existing statement it could duplicate, and one finding that would refute it.

## Rules for arm windows
No drug dose or concentration in any file you write; reference genotype class only; not medical advice; answer in the folder named in the brief, never in the repository; record the exact commands used, the number of tool calls and the time you started and finished; declare any use of a forbidden resource. Arm B must not open `scientific_graph.py`, `atlante/`, `files/wwox-atlas.html`, `framework/manuals/scientific_graph.md` or call `legend_map`; it may use grep, the registers (via `registry_records.py`), cards and sources.
