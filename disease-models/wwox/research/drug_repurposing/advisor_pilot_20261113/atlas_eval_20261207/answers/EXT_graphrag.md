# Design card: Microsoft GraphRAG (ADV-587)

Source: github.com/microsoft/graphrag, commit `ad2c4f33` (2026-11-30), package version 3.3.0.
Depth: README, indexing and query docs, and the core indexing, update and query code. **Read only: nothing was installed or run.** Standard indexing and every query mode need a completion model and an embedding model; no local model server is on this host, and free disk (about 15.6-16 GB) was just above the 15 GB floor. Behaviour described below comes from reading code, not from observing it. "Docs" marks a statement taken from documentation only.

## Bottom line

GraphRAG turns raw text into an LLM-extracted entity graph, clusters it, and pre-writes a report per cluster. Its useful ideas for the Atlas are structural (precomputed cluster reports with record-ID citations, fixed token shares per context section, "bring your own graph"). Its pipeline is not a fit: extraction is lossy, there is no keyword search, and updates are append-only.

The README states the project is **largely in maintenance mode**: no new features or PRs, bug and CVE fixes only.

## What is indexed and how

| Object | How it is built | Notes |
|---|---|---|
| Document | input file or row | identified by title on update |
| TextUnit | token chunks, 1200 with 100 overlap | provenance anchor |
| Entity | LLM extraction per chunk; default types organization, person, geo, event | merged by exact upper-cased title (and type at first build; title only on update) |
| Relationship | same call; source, target, free-text description, LLM "strength" as weight | untyped and effectively undirected for clustering; no predicate, no polarity |
| Covariate (claim) | optional LLM pass, **off by default** | status TRUE / FALSE / SUSPECTED, dates, source quote, text unit ID |
| Community | hierarchical Leiden, max cluster size 10, largest connected component only (`use_lcc=True`) | entities outside the main component get no community |
| Community report | one LLM call per community: title, summary, 0-10 rating, 5-10 findings with `[Data: Entities (ids); Relationships (ids)]` | up to 2000 words, input capped at 8000 tokens |
| Vectors | entity descriptions, text-unit text, report full content | LanceDB by default (also Azure AI Search, CosmosDB) |

Repeated descriptions of one entity or edge are merged into a single LLM summary (500 words max), so the per-source wording is lost from the node.

**FastGraphRAG** (`--method fast`): noun phrases (NLTK/regex, optionally spaCy) as entities, co-occurrence within a chunk as edges (PMI-weighted), graph pruned, no descriptions. No extraction calls, but community reports and embeddings still need models. Docs say the graph is noticeably noisier and that extraction is about 75% of standard indexing cost.

**Bring your own graph** (docs): supply `entities.parquet` and `relationships.parquet` (plus optional `text_units.parquet`) and run only `create_communities, create_community_reports` (add `generate_text_embeddings` for local, DRIFT, basic).

## Query modes

| Mode | Retrieval | Returns | Cost shape |
|---|---|---|---|
| Basic | top-k (10) text units by vector | answer over raw chunks | 1 embedding + 1 completion, 12k context |
| Local | query embedding -> 10 entities -> their relationships, claims, reports, text units | one answer with record-ID citations | 1 embedding + 1 completion, 12k context |
| Global | **all** reports at a chosen level, shuffled into batches; map step scores points; reduce step keeps the highest | corpus-wide synthesis | map calls grow with the number of reports |
| Global + dynamic selection | LLM rates reports top-down, descends only into relevant children | same, fewer reports | one rating call per visited community |
| DRIFT | top reports prime an answer and follow-up questions, each run as a local search | hierarchical Q/A, then reduced | defaults allow up to 3 depths x 20 follow-ups of 12k each (upper bound computed from defaults, about 720k context tokens before primer and reduce) |
| Question generation | local context | candidate next questions | 1 completion |

There is **no BM25, full-text or hybrid search** anywhere in the package or its vector layer (grep). Exact identifiers (a PMID, `Q230P`, `c.1057-2A>G`) depend on embedding similarity over entity descriptions.

## How it limits tokens per answer

- A fixed budget per mode (12,000 tokens by default), counted with a tokenizer.
- Local splits it into shares: 50% text units, 15% community reports, 35% entities, relationships and claims. Conversation history is subtracted first. Rows are added in rank order until the share is full.
- Global: batches of at most 12k for map; map answers limited to 1000 words; reduce takes points sorted by score, drops zero scores, stops at 12k; final answer 2000 words. If every score is 0 it returns a fixed "I do not know".
- The limit is on context per call, **not on total spend per question** (Global and DRIFT multiply calls).
- Truncation is silent apart from a log warning. With `return_candidate_context`, local search can mark which candidates were `in_context`; this is the one good transparency feature here.

## Build cost

- Standard: 2 completion calls per chunk with defaults (extraction plus one "gleaning" pass), 1 or more summary calls per entity or edge seen twice or more, 1 report call per community at every level, embeddings in batches of 16. Claims add further per-chunk calls.
- So a 10,000-token paper is about 9 chunks, about 18 extraction calls before summaries and reports (my arithmetic from the defaults, not measured).
- Responses are cached on disk (JSON cache), which makes re-runs cheaper.
- Defaults point to hosted OpenAI models (`gpt-4.1`, `text-embedding-3-large`).

## Storage and runtime footprint

- Parquet tables plus a LanceDB directory, plus the LLM cache and logs. No database server.
- Query code loads the tables into memory (pandas objects) and does linear scans over relationships per selected entity: fine at thousands of nodes, not designed for millions.
- Dependencies are heavy: pandas, pyarrow, lancedb, spaCy, NLTK, LiteLLM, FastAPI, several Azure SDKs. Install size **not measured**.
- The repository's test fixtures show parquet tables of roughly 0.1-0.9 MB each (reports largest); the corpus they come from was not verified.

## Licence and local operation

- MIT.
- Fully local is **possible in principle** through LiteLLM providers pointing at a local completion and embedding server; the model must return JSON-schema structured output. Docs say only OpenAI models are built and tested against. Not tried here. NLTK data and spaCy models are downloaded on first use.

## Updates and provenance

Provenance chain: report finding -> entity or relationship IDs -> text unit IDs -> document title. There is no page, figure or line locator, and no check that a cited ID supports the sentence; citation format is only a prompt instruction. `human_readable_id` values are per run, so citations are not stable across rebuilds.

Update pipeline (`update` methods), as read from code:

- New documents are detected **by title only**. A revised file under the same title is ignored.
- Deleted documents are computed (`deleted_inputs`) but **never used**: nothing is removed.
- The delta is clustered on its own and its communities are **appended** with shifted IDs. Old communities are not re-clustered and old reports are not rewritten, so a report can stay stale or contradicted while a second community covers the same entities.
- Entities merge by title, relationships by (source, target); merged edge weight becomes the mean, not the sum used at first build.

This is unsuitable for a record whose claims get corrected or retracted.

## Known weaknesses

1. Indexing cost and prompt-tuning dependence (docs and RAI note).
2. LLM extraction is lossy and untyped: no negation, direction, model system, dose, age or evidence grade on edges.
3. Entity resolution is exact string match: synonyms and allele notations split.
4. No keyword search.
5. Append-only updates, no deletion (above).
6. Reading of `summarize_communities/graph_context/context_builder.py` (`_prepare_reports_at_level`): edges are grouped per source and per target node with `agg "first"`, then combined, so **a node appears to contribute at most one relationship** to its community-report input. Not executed; verify before citing as a bug.
7. Basic search filters the chunk list by the set of hit IDs and then truncates in corpus order, so similarity rank is lost under truncation (code reading).
8. Report "rating" and claim status are model opinions, with prompts written for fraud and risk analysis.

## What could transfer to the WWOX Atlas

The Atlas already has typed, directed links with contrary (`!`) and qualification (`~`) markers, revision-pinned records, paging limits and a no-model build. Ideas worth proposing, in order of value over effort:

1. **Cluster cards (community reports, curated or deterministic).** One short card per research strand or domain group: decision sentence, status, strongest supporting record IDs, strongest contrary record IDs, open discriminating experiment, source revision. The overview already groups records; this gives each group an answer to "what do we currently think here" without opening dozens of nodes. Write them by a scientist or assemble them from structured fields; if a model drafts one, every sentence cites record IDs and is checked.
2. **Staleness stamp on every card.** Store the member record IDs and their content hashes; show the card as superseded when any member changes. This is the part GraphRAG lacks, and the curator already does it for annotations.
3. **A token budget with fixed shares for one "context pack" query.** `legend_map` limits rows (1-30), not tokens. A single call such as `legend_context(node_or_query, max_tokens)` could fill: decision and status, contrary evidence (reserved share, never truncated first), direct neighbours, source locators.
4. **Say what was left out.** Return the candidate list with `in_context` true or false (IDs only for the excluded ones), so an agent knows there is more and can page.
5. **Cheap relevance ordering for cluster cards.** Rank groups by how many query hits fall inside them, as local search does with matched entities. No model needed.
6. **Evaluation by question type.** Test the Atlas separately on entity-specific questions ("what do we know about X") and whole-corpus questions ("which strands are weakest"). The second kind is where cluster cards should show value; if they do not, drop them.

Optional, only if keyword search is shown to miss synonyms: a small **local** embedding index over node titles and decision sentences, merged with the existing keyword search. GraphRAG itself gives no model for the hybrid part.

## What would not transfer

- LLM entity and relationship extraction over the corpus: it would replace curated, typed, sourced links with untyped paraphrases, at cost, and laboratory text would go to a hosted model under the defaults.
- Description summarisation that fuses sources into one text: it destroys the independence and contradiction information the Atlas keeps.
- Automatic Leiden clustering as the organising principle: unstable under change, and drops disconnected nodes by default. At most a one-off curator diagnostic (on the existing curated edges) to spot groups that the domain terms miss.
- Global map-reduce and DRIFT: many model calls per question; the lab's agents can read a few cards directly.
- Model-assigned impact ratings and TRUE/FALSE claim status in place of recorded evidence strength.
- The incremental update design.
- Adopting the package as a dependency: maintenance mode, heavy install, no gain over the existing Git-built graph.
