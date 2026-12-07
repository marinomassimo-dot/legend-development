# Design card: NebulaGraph (vesoft-inc/nebula)

Assignment ADV-587. Read on 2026-12-07. Source: shallow clone at commit
`426266b5c3df856d27f747b55b916dec542b7b59` (2026-09-08). **Read only: nothing was built or run.**
The server is C++ (about 1,600 `.cpp`/`.h` files plus a separate third-party toolchain download), has
no pip-installable form, and Docker is not present on this host. No time, memory or query-quality
figure below is measured. The repository holds no user documentation (`docs/` has only an RFC
template; the README links to an external site that was not read), so behaviour is taken from code
and shipped configuration.

## What it is

**It is not a RAG or knowledge-extraction system.** It is a distributed property-graph database. It
stores the vertices and edges you give it and answers structured queries. A search of `src/` and
`conf/` finds no LLM, embedding, vector-index or community-detection feature (the word "embedding"
appears only for pushing a limit into a plan node).

Three services: `graphd` (parse, validate, plan, optimise, execute; stateless), `metad` (schema,
partitions, jobs, sessions), `storaged` (RocksDB replicated by Raft). A single-process
`nebula-standalone` target also exists (`src/daemons/CMakeLists.txt`).

## What is indexed, and how

- **Data model:** a "space" holds typed vertices (one or more *tags* with typed properties) and
  typed, directed, ranked edges. Schema is declared up front; tags and edge types can carry a comment.
- **Storage keys** (`src/common/utils/NebulaKeyUtils.h`):
  - vertex tag: `type, partition, vertexId, tagId`
  - edge: `type, partition, srcId, edgeType, rank, dstId`

  Neighbours of one vertex, optionally of one edge type, are therefore a single prefix scan. `rank`
  lets several edges of the same type join the same pair.
- **Secondary indexes** on properties, declared explicitly and rebuilt by an admin job. `LOOKUP`
  fails with "No valid index found" when none fits.
- **Full text:** delegated to an external **Elasticsearch**. A listener replica tails the Raft log and
  copies indexed *string* properties (`src/kvstore/listener/elasticsearch/ESListener.cpp`), so the
  text index follows writes asynchronously.
- **Vectors, communities, summaries:** none.

## Query modes and what each returns

| Mode | Returns |
|---|---|
| `GO [N [TO M] STEPS] FROM ids OVER types WHERE ... YIELD ...` | rows of chosen columns from an N-hop expansion |
| `MATCH` (openCypher-like) | pattern matches, variable-length paths, shortest paths |
| `FETCH PROP` | properties of named vertices or edges |
| `LOOKUP ON schema WHERE ...` | ids found through a property or full-text index |
| `FIND [SHORTEST / SINGLE SHORTEST / NOLOOP / ALL] PATH ... UPTO N STEPS` | paths between two sets of vertices |
| `GET SUBGRAPH` | vertices and edges within N steps, with in / out / both edge types chosen per query |
| `es_query(index, "...")` | ids plus a relevance score (Elasticsearch `query_string`) |
| `EXPLAIN` / `PROFILE` | the plan and per-node cost |

## How an answer is bounded

There is no notion of tokens. Bounds are on rows, fan-out and memory:

- `LIMIT` / `OFFSET`, with many optimiser rules that push the limit down into the storage scan
  (`src/graph/optimizer/rule/PushLimitDown*`).
- `GO` accepts a `LIMIT` or `SAMPLE` truncate clause at the expansion itself.
- `YIELD` returns only the named columns.
- `UPTO N STEPS` bounds path search.
- `max_edge_returned_per_vertex` (default `INT_MAX`, so off) caps hub fan-out.
- Memory watermark 0.8 of system memory kills work rather than shrinking the answer; statement size
  and count are capped (4 MB, 512).

## Build cost

No LLM and no per-document call: loading is plain `INSERT` / `UPSERT`. The whole cost of turning text
into entities and relations stays with the caller. Building the server itself is a heavy C++ build
(`package/package.sh`, `third-party/install-third-party.sh`); its size and duration were not measured.

## Storage and runtime footprint

Three long-running services (or the standalone process), RocksDB data and Raft write-ahead log
(`wal_ttl` 14400 s), `minimum_reserved_bytes` 256 MB per data path in the standalone config, plus an
Elasticsearch cluster and a listener if full text is wanted. Designed for large graphs on several
machines.

## Licence and local operation

Apache 2.0 (`LICENSE`). Can run fully local with no external model. Full text needs a local
Elasticsearch, which has its own licence (not assessed here).

## Updates and provenance

- `INSERT` writes by key (`IF NOT EXISTS` skips existing); `UPDATE` / `UPSERT ... WHEN condition`
  allows conditional change; deletes are supported; TTL expiry is applied during compaction.
- Schema is versioned (each row records its schema version). **Data values are not**: the code read
  shows no history of a property and no "as of" query. Snapshots and backups exist for recovery.
- **No provenance model.** Source, revision, line or evidence status exist only if the user models
  them as properties.

## Known weaknesses (for our use)

1. No extraction, no semantic search, no summarisation: it solves none of the retrieval-for-an-agent
   problem by itself.
2. Operationally large for a graph that a Python process rebuilds from a Git revision in memory.
3. Full text depends on a second system and lags writes.
4. No value history; our Git-revision rebuild is stronger here.
5. Unbounded hub fan-out by default.
6. Schema-first: new record kinds need DDL and index rebuilds.

## What could transfer to the WWOX Atlas

Ideas only; no code or service needed. The Atlas-side statements come from reading
`framework/scripts/scientific_graph.py`, `framework/graph_curator/agent_access.py`, `curator.py` and
`catalog.py`; none was run or measured here.

1. **Rank the private full-text search (small, direct).** `curator.search` queries an FTS5 table with
   `limit ?` and no `ORDER BY`, so the first N hits are not ranked by relevance. Adding
   `ORDER BY bm25(search)` (or `ORDER BY rank`) is a one-line change. This comes from comparing with
   Nebula's scored text search. Check it with a known query before and after.
2. **Score in the public map search.** `legend_map` text search keeps nodes where every token is a
   substring and sorts by match class, then alphabetically. With the default limit of 8, the order
   among equal-class hits is alphabetical. A small BM25 or field-weighted score would fix this without
   vectors.
3. **Filter by relation type when expanding** (Nebula `OVER edgeType`). `legend_map` filters by
   direction only, and `path` / `impact` take no relation filter. A `relation=` parameter would allow
   "only contrary / qualifying links" or "exclude citation and UNTYPED links", which also keeps a
   biological path from running through shared citations.
4. **Per-relation counts plus a per-type cap on a node** (adjacency by type, fan-out limit). Return
   `{relation: count}` for the centre node and at most k neighbours per type, contrary evidence first,
   so one hub type cannot fill the page. The CLI already reports counts by type; check whether the MCP
   reply should too (it returns only `total_relations`).
5. **Field selection** (`YIELD`). Let the caller name the fields wanted on neighbours (for example
   label, status, qualification) instead of the full public record. This is the cheapest token saving.
6. **Path and subgraph as MCP tools.** `path` and `impact` exist in the CLI; the MCP tool list
   (`legend_overview`, `map`, `sources`, `rankings`, `compound`, `dossier`, `history`, `evidence`)
   has no path query. A bounded one (`max_hops`, relation filter, at most n routes) would save an
   agent several `legend_map` calls. Measure on real questions before adding it.
7. **Say when an answer was cut.** The Atlas already returns `total` and `offset`; keep that in any
   new tool. A truncated list must not read as a negative result.

## What would not transfer

- Running NebulaGraph (or any graph server) behind the Atlas: it adds services, a schema, a loader and
  a second source of truth beside Git, with no gain at this size.
- Raft, partitioning, replication, the cost-based plan layer, role-based access control.
- A general query language for agents: a few typed, bounded tools are safer and cheaper than letting a
  model write nGQL or Cypher.
- Elasticsearch for text search: SQLite FTS5 is already in place.
- Anything about entity extraction, communities, summaries or vector search: Nebula has none, so this
  card gives no evidence for or against them.

## Recommendation

**Reject NebulaGraph as a component.** Take items 1, 3, 4 and 5 as small candidate changes, with item 1
first; 2 and 6 only if a measured Atlas task shows the need.
