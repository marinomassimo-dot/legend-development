# Design card: graphify (ADV-587, SCI, 2026-12-07)

Source: github.com/Graphify-Labs/graphify, shallow clone at `da1245e` (2026-12-06), package `graphifyy` 0.9.127. Basis: README, ARCHITECTURE, BENCHMARKS, docs/how-it-works, the query, token-budget, extraction-prompt and Markdown code (parts of `serve.py`, `llm.py`, `cluster.py`, `build.py`, `dedup.py`, `reflect.py`; not the whole 121k lines), plus an offline run of the PyPI wheel on public toy corpora. No hosted-model call, no API key, no laboratory text. Network was blocked inside the Python process (a network namespace was not available).

## Bottom line

A code-structure graph with keyword retrieval. Free and local for code and for Markdown *structure*; anything about the *meaning* of prose needs an LLM. For the Atlas: copy a few answer-shaping habits, do not adopt the tool.

## What is indexed

- **Code** (about 40 languages): tree-sitter or built-in parsers. Nodes: files, classes, functions, docstring/`WHY` rationale. Edges: contains, calls, imports, inherits, references. Deterministic, no LLM.
- **Markdown, structural pass:** page nodes (YAML frontmatter stored on the node), heading nodes, `contains` edges, `references` edges from links and wikilinks. **Body text is not indexed.**
- **Docs, PDFs, images, semantic pass (LLM):** entities and concepts, edges including `semantically_similar_to`, at most 3 hyperedges per chunk, optional `rationale` attribute.
- **Every edge:** `EXTRACTED` / `INFERRED` / `AMBIGUOUS`, a score for inferred ones, `source_file`, `source_location`.
- **Communities:** Leiden if the extra is installed, otherwise Louvain. Default names are the highest-degree member; LLM naming is optional. No community *summaries* in the GraphRAG sense; an optional wiki export writes one article per community from graph data.
- **Vectors:** none in the package. External seeds can be passed in (`--seed`).
- **Deduplication:** normalisation, entropy gate, MinHash/LSH, Jaro-Winkler, union-find, optional LLM tie-break; code and document nodes are excluded from cross-file label merging.

## Query modes (no LLM at query time)

| Mode | Returns |
|---|---|
| `query` / `query_graph` | BFS (default, depth 2) or DFS subgraph as `NODE` and `EDGE` lines |
| `explain` / `get_node`, `get_neighbors` | one node with typed, directed, tagged connections and line numbers |
| `path` | shortest path, plus the confidence of its weakest hop |
| `affected` | reverse traversal (what depends on this) |
| `section` / `get_section` | the current text of a Markdown heading's section, read from the file |
| `get_community`, `god_nodes`, `graph_stats` | clusters, hubs, counts |

Seed choice: IDF-weighted lexical scoring (exact, prefix, substring, term coverage) with a trigram prefilter, at least one seed per query term, relation verbs ("calls", "uses") denied guaranteed seeds. Traversal does not pass *through* hubs (99th degree percentile, floor 50). Ambiguous names are refused with candidates; exit codes 3 (ambiguous) and 4 (no match).

## Token limits

Default budget 2000 (about 3 characters per token). Seeds first, then nodes ranked by file score and hop distance. A cut puts a `TRUNCATED` notice at the top with the shown/total count and the budget needed for all.

Two limits, both seen in the run:
- If the node block alone exceeds the budget, **no edges at all are shown**: the answer is a list of labels without relations.
- If all nodes fit, **edges are never dropped**: `--budget 8000` returned about 17,500 tokens (53 kB). The tool says so, but the budget is not a cap.

## Build cost and LLM use

- Code and Markdown structure: zero LLM.
- Semantic pass: calls are per chunk, not per document. Files are packed by directory into chunks of up to 60,000 input tokens, 4 in parallel; long documents are sliced at 20,000 characters (other oversized files are truncated). Truncated replies are bisected (retry depth 3); the code comments put the worst case at 15 billed calls per chunk. Community naming is optional, 100 communities per call.
- Backends: the assistant's own subagents, Gemini, Kimi, Claude (API or CLI), OpenAI, DeepSeek, Azure, Bedrock, or **Ollama (fully local)**. `GRAPHIFY_BACKEND=none` disables all of them.

## Storage, runtime, measured

Plain files: `graphify-out/graph.json` (NetworkX node-link), report, HTML, per-file cache. No database or server needed; optional MCP stdio/HTTP, Neo4j, FalkorDB. Python 3.11.5 to 3.14.

| Run (4 cores, load average 10 to 33 from other jobs: times are inflated) | Time | Peak RSS | Output |
|---|---|---|---|
| venv with the base install | n/a | n/a | 192 MB |
| code, 6 files (`worked/httpx`) | not measured | not measured | 199 nodes, 389 edges, 336 kB |
| code, 5 files (`worked/example`) | not measured | not measured | 77 nodes, 149 edges, 172 kB |
| code, 114 files (graphify's own package), cold | 114 and 132 s (two runs) | 135 MB | 5307 nodes, 11,174 edges, 258 communities; 16 MB, of which `graph.json` 4 MB and cache 11 MB |
| same, no change | 11 s | 106 MB | same |
| report and clustering (`cluster-only`) | 5 s | 95 MB | report 55 kB |
| `query` / `explain` / `path` on that graph | 2 to 3 s with startup | about 55 MB | |
| 3 invented Markdown files (`update`) | 2 s | 57 MB | 7 nodes, 6 edges |

Peak RSS is the largest single process, not the sum of the extraction workers.

## Licence

Apache-2.0; earlier contributions remain MIT (`LICENSE-MIT`, `NOTICE`). The repository also advertises a hosted commercial service.

## Updates and provenance

- SHA-256 per-file cache and manifest; only changed files are re-extracted; a re-extracted file replaces its own earlier nodes and edges; deleted files are pruned; a "shrink guard" refuses unexplained losses; optional git hooks and watcher.
- `update` refreshes code and Markdown structure; semantic document changes need an LLM run.
- Provenance is file plus line. `also_seen` keeps the weaker duplicates of an edge. `graph.json` records schema and tool version. **No quotation is stored** for an extracted edge.
- Untrusted input: each source is wrapped in a hash-stamped `untrusted_source` block, chat-template tokens are defanged, labels are sanitised.
- Work memory (`save-result`, `reflect`): answers marked useful / dead_end / corrected, scored with a 30-day half-life, kept in a **sidecar** (never in `graph.json`), marked stale when the cited source changes.

## Weaknesses

Verified in the run:
1. **Prose is invisible without an LLM.** On the Markdown toy, `widget` (body) and `rejected` (body and frontmatter `status`) both returned "No matching nodes found". The frontmatter is stored but is neither searched this way nor printed in `query` output.
2. **Natural-language recall can miss the target.** "how does the token budget truncate query output" on graphify's own code seeded on other "truncate"/"query" names; `_subgraph_to_text`, the function that does it, was absent at budgets 500, 2000 and 8000. One question: an anecdote, not a recall measure.
3. The budget behaviour above.
4. A line-anchored section goes stale after an edit until `update`; it fails with a clear message (good behaviour, but a dependency).

From reading:
5. The semantic layer is model output. The source-evidence check (`verification=unverified`) covers only code-typed nodes, so document and concept claims are unchecked.
6. Documentation drift: README says every query is logged by default; `querylog.py` says logging is opt-in (no log appeared in the run).
7. Benchmarks are the vendor's own. BENCHMARKS.md describes "hybrid retrieval" with a local embedder, while README says no embeddings, and the `memory/` and `crosstool/` harness folders it cites are not in this clone, so the numbers cannot be reproduced from it. The code-intelligence result rests on 6 questions. `worked/httpx/review.md` states that it is an "analytical simulation" with estimated counts.
8. `--strict` install makes a hook deny a first Read or Grep until the graph has been queried. That pushes an agent away from the source.

## What could transfer to the WWOX Atlas

I compared against `framework/manuals/scientific_graph.md` only, not the Atlas code; check each item for an existing equivalent.

1. **Status and decision sentence on the node, searchable and printed.** This is the main lesson, learned from graphify's gap: a label-only line forces a second read. Each compound, hypothesis and claim line should carry status, one decision sentence and the source locator, and search should match them.
2. **Honest truncation header** on `search`, `open`, `impact` and MCP replies: shown/total and how to get the rest. Add a real hard cap, and order so that contrary and qualifying links survive the cut (the manual already lists them first).
3. **Weakest-hop line on `path`:** for example "weakest hop 2: UNTYPED claim reference". Cheap, and it blocks reading a citation chain as a biological chain.
4. **No transit through hubs** in `path` and `impact` (a WWOX or large-review node connects everything). Keep the hub as an end point and report that it was skipped.
5. **Per-term seed guarantee** in search, so that one strong match (a compound name) does not drop the other terms (endpoint, age, model).
6. **Section-bounded read:** from a node, return exactly that dossier section at the recorded revision, with a stale-anchor error instead of wrong lines. Likely a direct token saving.
7. **Distinct outcomes for "ambiguous" and "no match"**, with candidates listed.
8. **Keep duplicate-edge provenance** (`also_seen`) when the same relation is recorded twice, without counting it as independent evidence.
9. **Optional sidecar of retrieval outcomes** (useful / dead end / corrected), stale on source change. Only as a navigation hint, never as evidence status, and **without time decay**: a scientific negative does not lose weight after 30 days.

## What would not transfer

- LLM-extracted entities and edges as Atlas content: no quotation, unchecked for documents, and it would send laboratory text to a hosted model. The curator rule (exact quotation, revision, line) is stronger.
- `semantically_similar_to` edges and the 0.55 to 0.95 confidence scores: they look like evidence strength and are not.
- Fuzzy label deduplication: unsafe for compound names, salts, enantiomers, variants and gene aliases.
- Leiden communities, "god nodes", "surprising connections": in a citation-heavy graph these describe the bibliography, not the biology (an expectation, not tested here).
- Strict hooks that steer reading away from sources.
- The tool as a dependency: the Atlas input is curated registers and prose, where the free path indexes only headings and links.

Possible use outside the Atlas: a code map of `framework/` scripts. The manual (line 75) already mentions a "comparison with Graphify" over the curator's code; ADV-587's duplicate check reported no prior note, so ADV may want to look at that sentence. I did not repeat that comparison (it would index laboratory code; local, but outside this task).

## Housekeeping

- `ext_graphify/` (clone, venv, toy corpora, outputs, private HOME; 265 MB) and my wrapper scripts are deleted. pip ran with `--no-cache-dir`; no uv. The existing `~/.cache/pip` and `~/.cache/uv` predate or were not used by this task and were left alone.
- Free disk (bytes): 16,823,083,008 before; lowest reading about 15.99 GB; 16,267,206,656 after. The remaining gap of about 0.56 GB is not from my folder (other jobs were writing). Never under the 15 GB guard, but the margin is small.
- No repository file edited or committed.
