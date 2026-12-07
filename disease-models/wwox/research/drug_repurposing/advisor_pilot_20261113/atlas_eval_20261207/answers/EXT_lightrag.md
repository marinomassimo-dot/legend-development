# Design card: LightRAG (ADV-587)

Source: github.com/HKUDS/LightRAG, shallow clone, commit `0c1b5e7b2403` (2026-12-07), package version 1.5.9 pin.
Depth: README, parts of docs, and the core extraction, merge, query and budget code (`lightrag/operate.py`, `base.py`, `constants.py`, `prompt.py`, parts of `lightrag.py`). Not a full read of about 59k lines in the top-level modules. **Read only: nothing was installed or run**, because indexing and querying need an LLM and an embedding model (brief rule). All behaviour below is from code and docs, not measured.

## In one line
Chunks are turned by an LLM into an entity and relation graph; entities, relations and chunks are each embedded; a query is turned into two keyword lists, matched by vector similarity, expanded one hop in the graph, and packed under a token budget.

## What is indexed
- **Chunks**: token-sized splits (env template `CHUNK_SIZE=1200`, overlap 100; several chunking strategies). Embedded.
- **Entities** (nodes): name, type, free-text description, source chunk ids, file paths, timestamp. Embedded.
- **Relations** (edges): two entity names, keywords, description, weight, source chunk ids. Embedded. Treated as **undirected**, one edge per pair.
- **Merge rules**: identity is the normalised name string. I found no fuzzy or alias resolution in the merge code (manual `amerge_entities` exists). Type is chosen by majority vote. Descriptions are deduplicated and concatenated; at 8 or more fragments, or above about 1200 tokens, an LLM rewrites them (map-reduce).
- **Provenance caps**: 200 source ids per entity and per relation (default keeps the oldest); file paths are capped with a placeholder.
- **No communities.** No clustering and no community reports. "Global" means searching relations, not summarising the corpus.

## Query modes (`QueryParam.mode`, default `mix`)
| Mode | Search | Returns |
|---|---|---|
| local | low-level keywords against entity vectors, then their edges ranked by degree and weight | entities, relations, linked chunks |
| global | high-level keywords against relation vectors, then their end entities | relations, entities, linked chunks |
| hybrid | both, interleaved | both |
| mix | hybrid plus direct vector search on chunks with the raw query | the widest context |
| naive | chunk vectors only | chunks |
| bypass | no retrieval | plain LLM answer |

- Keywords come from one LLM call, skipped if the caller supplies `hl_keywords` or `ll_keywords`.
- If one keyword list is empty, the other stands in on the same store.
- Output options: answer with up to 5 references, `only_need_context`, `only_need_prompt`, or `aquery_data` (structured rows, no answer generation).
- Optional reranker applies to chunks.
- No BM25 or other lexical channel in the main retrieval path (full-text label search exists only in the Neo4j backend). Exact strings such as variant names or PMIDs depend on embeddings.

## Token limits per answer
- `top_k=40` entities or relations, `chunk_top_k=20` chunks, cosine threshold 0.2.
- Caps: entities 6,000 tokens, relations 8,000, **total 30,000** (including system prompt and query). Chunks get what is left.
- About 5 related chunks per entity or relation, picked by vector similarity.
- Records are kept or dropped whole, in rank order, entities and relations interleaved.
- The budget is a ceiling on context, not an economy target: a default query can send close to 30k tokens.

## Build cost
- LLM needed for indexing. Per chunk: 1 extraction call plus 1 "gleaning" second pass by default (skipped when the input is too large). Plus summary calls for heavily repeated entities.
- Embedding calls for every chunk, entity and relation (batched).
- Per query: 1 keyword call (cached) plus 1 answer call, plus embeddings.
- Extraction is capped at 100 records and 40 entities per response.
- README advice: a fast non-reasoning extraction model; for local use a 30B-class model as a reasonable minimum.

## Storage and runtime
- Defaults: JSON key-value files, NanoVectorDB, NetworkX graph, JSON document status. All held **in RAM**; the README says these are for testing, not production.
- Production backends: PostgreSQL, Neo4j, Memgraph, Milvus, Qdrant, Faiss, MongoDB, Redis, OpenSearch.
- Python 3.11+ (README). Base dependencies are moderate (numpy, pandas, networkx, tiktoken, nano-vectordb, google-genai and others). Clone 48 MB. Install size, time and memory: **not measured**.
- The template configuration points to OpenAI (3072-dimension embeddings).
- The server binds 0.0.0.0 with authentication off by default (README warning).

## Licence and local operation
- MIT.
- Can run fully local with an OpenAI-compatible or Ollama endpoint for LLM, embedding (README suggests bge-m3) and reranker. On this machine that would need model downloads and compute; not attempted, and the disk margin (about 16 GB free, guard 15 GB) rules it out.

## Updates and provenance
- Incremental insert: new documents merge into the existing graph; no global rebuild.
- Delete by document: affected entities and relations are rebuilt from cached extraction results; a missing cache entry triggers a new LLM call.
- A "corpus version" invalidates cached answers when the corpus changes.
- Changing the embedding model means re-embedding everything (a rebuild tool exists).
- `ainsert_custom_kg` accepts a hand-built graph without LLM extraction (embeddings still needed). Documented as outside the crash-recovery guarantee.
- Provenance stops at chunk id and file path. No quote locator, no evidence grade, no status, no contradiction marker.
- In the code read, entity and relation rows are stripped of `file_path` and `created_at` before they are placed in the prompt; only chunks carry reference ids. So a statement taken from a graph description cannot be cited from the prompt alone.

## Known weaknesses (from the design)
1. Descriptions are LLM paraphrases, re-summarised as they grow: qualifiers such as dose, model, age or "not significant" can be lost silently.
2. Contradicting findings about one pair are merged into one edge description. Direction ("A lowers B") survives only as prose.
3. Exact-name identity splits synonyms (gene, protein, compound codes) and can merge homonyms.
4. Weight counts supporting chunks, not independent experiments or evidence quality.
5. Ranking by degree favours hub entities (in this corpus: WWOX itself).
6. The published comparison (README, `docs/Reproduce.md`) is an LLM judging comprehensiveness, diversity and empowerment. It does not measure factual accuracy or citation correctness. Against GraphRAG the margins are narrow in several cells and reversed in some.
7. Quality depends on the extraction model; the docs describe output loops and timeouts with local models.

## What could transfer to the WWOX Atlas
Current state seen: `scientific_graph (CLI) search` requires every query term as a substring; the curator catalog already has an SQLite FTS5 table. The Atlas already keeps direction, contrary evidence, qualifications and status, which LightRAG lacks.

Candidates, in order of expected value over cost (all untested):
1. **A hard token budget on query output.** A `--max-tokens` option that keeps whole records in rank order, reports what was omitted, and **reserves room for contrary and qualifying links first** (LightRAG has no such reservation; the Atlas needs it).
2. **Two-level query without an LLM.** The calling agent already is the LLM: let it pass specific terms (compound, variant, PMID) matched on nodes and theme terms matched on edge or relation text, as `--ll` and `--hl`, then interleave the two lists.
3. **Ranked lexical search.** Use BM25 (FTS5) for the graph search so that one missing term no longer empties the result. No model needed.
4. **Relations as searchable objects.** Return edges as first-class search hits (type, direction, qualification, source), not only as neighbours of a node.
5. **A structured "context pack" call**: matched nodes, one-hop typed edges and the source locators in one response, like `aquery_data` / `only_need_context`, replacing several search/open round trips.
6. **A short description per node**, if added, should be written from the register (decision sentence plus status), never machine-merged, and carry its source id on the same line.
7. **Optional local vector channel**, only if a test with real Atlas questions shows that lexical search with a synonym list misses things. Try the synonym list first.

## What would not transfer
- LLM extraction of the graph from registers or papers: it would replace curated, typed, sourced links with unverified paraphrases, and per-chunk calls cost tokens.
- Automatic description merging and re-summarising: conflicts with keeping contradictions and conditions of reopening visible.
- Undirected single edge per pair.
- Evidence weight as a count of mentions, and ranking by node degree.
- The server, storage backends and WebUI: the Atlas is built from a Git revision and is reproducible; a mutable database would lose that.
- A 30k-token default context.
- Community summaries are not available here to copy (see the GraphRAG card for that idea).

## Proposed test before adopting anything
Take about 10 real Atlas questions with known answers (including contrary-evidence cases). Compare current search with BM25 plus budget: recall of the needed nodes, whether the contrary link appears, output tokens.

## Housekeeping
Nothing installed; no virtual environment, no pip or uv cache; no model or API call; no laboratory text left the machine. No repository file edited. Clone deleted after writing this card; free disk figures are in the closing report.
