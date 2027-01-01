# WWOX Research Atlas

## Choose the lookup

Use this route across LEGEND roles and runtimes, including SCI_CODEX. Scientific judgment and choice of hypothesis stay with the reader.

| Task | First action |
|---|---|
| Blind review or SOURCE_FIRST | Complete independent observations first. Use the graph only once comparison is allowed. Respect any continuing blind or control condition. |
| Known source, fact, registry ID or PMID | Go straight to the source or `registry_records.py get`. For a known rank, use the relevant ranking row. |
| Discovery across records, comparison of alternatives, dependencies or scientific handoff | Make one focused Atlas lookup at the relevant revision. Reuse an existing lookup for the same question and revision. Follow the decision and strongest available objection to their source records. |
| Infrastructure, editing or unrelated work | Skip the graph unless it is the subject of the work. |

Use `legend_map(node_id="RP-054", limit=3)` or the local `brief` below. For an unknown ID use `legend_map(query="microglia", limit=3)` or local search. Expand only when an omitted edge could affect the decision. A stale release, absent hit, unavailable tool or uncommitted source calls for a direct check. Never interpret a missing link as a negative result. Maintain the required global, registry and source reading coverage.

For a comparison or handoff, include one line in the existing decision record with the node and revision, verified source locator, and what it changed or confirmed. If the route failed, name the gap and direct source used. A lookup alone does not count as verification. ADV checks this when consuming results. Leave this line out of blind materials and do not create an extra report.

## Optional consultation views

Use the original paper, a direct registry lookup or an Atlas view according to the question. The optional CLI `consult` and MCP `legend_consult` use the same projection. Keep the revision fixed across pages. Both return JSON. Use `--rev` on the graph CLI or `revision` on MCP to check a specific edition. The default page holds three items. Use `limit` up to 30 and advance `offset` by the number returned. `omitted` counts all items outside this page. The graph CLI's `--measure` reports wall time and bytes. Use actual provider usage for token comparisons.

```bash
python3 framework/scripts/scientific_graph.py consult brief finding:relay-reserve
python3 framework/scripts/scientific_graph.py consult locators finding:relay-reserve
python3 framework/scripts/scientific_graph.py consult evidence PMID:34190042
python3 framework/scripts/scientific_graph.py consult dependencies finding:vesicle-reuse-reverse --family pmid-42971968
python3 framework/scripts/scientific_graph.py consult history finding:vesicle-reuse-reverse
python3 framework/scripts/scientific_graph.py consult search --query 'second response at matched work'
python3 framework/scripts/scientific_graph.py consult unresolved finding:relay-reserve
python3 framework/scripts/scientific_graph.py consult brief combination:b2-ubiquinol-creatine
python3 framework/scripts/scientific_graph.py consult combination b2-ubiquinol-creatine
python3 framework/scripts/scientific_graph.py consult changes finding:relay-reserve --since HEAD~1
```

For MCP use `legend_consult(view="locators", node_id="finding:relay-reserve", limit=3)`. The existing `brief ID --locators` and `legend_map(node_id=ID, locators=true)` add a short preview. An older edition can lack consultation metadata. In that case consult the source at the pinned revision. The local Atlas reader accepts `--atlas-dir DIR --view locators --node ID`. To compare two Atlas exports start it with `--previous-atlas-dir OLD` and supply the exact previous revision in `since`. The graph CLI resolves both revisions directly from Git.

- **Locators.** `cited` identifies the finding and its own passage. Figure references come from the text immediately following its declared PMID. A shared PMID alone never transfers panels. `verified` requires a direct locator link, an exact panel in the citation and figure anchor, an explicit found status, a matching active receipt with figures read and the same source fingerprint. Caption-only coverage leaves verification open. The citation lists independently verified and outstanding panels. The check concerns the documented link. `recorded` leaves verification open. `sought` marks a search. Use the reading depth and limits alongside each reference.
- **Evidence.** Use a PMID or a linked finding for the indexed passage inventory in manifest order. It exposes recorded anchors, surfaces and available comparator or sample fields. Open the full document for missing material. Order and selection may still anchor a reader. A blind pass requires its own authorized packet.
- **Dependencies.** Inspect direct contrary links, dossier risks, declared assumptions and shared inputs. `family` shows records affected by excluding that declared input and lists their remaining inputs. Check the context and actual overlap before judging replication. A missing input leaves the counterfactual open.
- **History and changes.** Linked decisions retain their dossier or portfolio origin. A combination ID prefixed with `combination:` retrieves dated mechanism reviews with their original limits and reopening tests. `changed_fields` identifies changes since the previous edition even when `rank_changed` is false. Older exports may lack the historical fields. Compare revisions for changed limits, explicit withdrawals, supersessions and corrections. A missing record without a recorded reason is marked removed.
- **Search and unresolved.** Search by a question, measure or name. Exact matches come first. Related names retain the type and relation, including Miro1 and RHOT1. CoQ10 suggestions preserve formulation differences. Related measures expose unmatched terms and each result's context. Supply an anchor ID to compare contexts. The unresolved view retrieves observations with recorded limits and open questions for reconsideration. Check whether the original explanation survives.
- **Combinations.** Expand the exact combination ID to compare the original assessment, functional comparison, timing, omission pairs and delivery constraints. Component references preserve the stated form, route, exposure, bottleneck and pediatric limits. Catalogue membership alone leaves the actual comparison open.

### Scientific memory

Start where the question calls for it. For fresh discovery, preserve an initial assessment and an alternative before exposing earlier decisions. Use the passage inventory (`evidence`) if only study and panel anchors are wanted. Functional search includes finding titles and can reveal conclusions. Keep it outside a blind packet. A known target can go straight to its dossier or registry.

Check `legend_overview()` or `python3 framework/scripts/scientific_graph.py --json overview`. The reader, data edition and coverage of an individual record can differ. An older reader may lack `legend_consult` altogether. Use the linked source at its stated revision if a view is unavailable. An unknown ID gives an error. Empty selections can report `empty_reason` with a source when available. They cannot establish a biological null.

Use the same view names with `legend_consult` and the CLI. Ask for `limit` and `offset` when expanding a result.

| Question | View and example argument | Interpretation |
|---|---|---|
| Why did we change our view? | `why dismissal_ledger_current:DIS-001` | Read the premise, evidence boundary, objections and disposition with passage lines. Check `history` for context. Reopening an assay is narrower than reopening a therapeutic claim. |
| Which deferred idea does a new observation touch? | `revive --query "chloride electrophysiology"` | Compare matched words, missing words, recorded triggers and later restrictions. A match suggests a review. Some triggers were already reviewed. |
| What if a premise or input failed? | `what_if dismissal_ledger_current:DIS-020` or `what_if finding:par-spent394 --family allen-r21` | Select one `premise_id` using `--query` if several are available. Follow other conclusions attached to that passage. Other bases may overlap. |
| Was it a different experiment? | `conflicts PMID:20418874 --query "5c after"` | Compare explicit count pairs in dossiers by cited panel set, phase and unit. Read group order and exclusions at source. A joint citation cannot allocate counts to a single panel. |
| Does another branch ask the same functional question? | `analogies --query "riparte poi decade"` or `analogies finding:par-branch391` | English and Italian cues retrieve possible analogies. Compare time, work, endpoint and source overlap. The transfer check may suggest a control. Similarity establishes neither cause nor independent replication. |
| What actually changed for a combination? | `turning_points combination:gln-pyruvate` | Expand `history` at `history_offset` for the full review. Separate changes in tests and limits from rank movement. The first page summarizes up to two mechanism rank changes in `recent_rank_changes` and up to two independent delivery movements in `recent_delivery_only_changes` when the mechanism rank stayed fixed. An exact dated match supplies the original delivery impact, not a causal explanation for the other ranking. Untimed reviews remain separate. |

For example, run `python3 framework/scripts/scientific_graph.py consult why dismissal_ledger_current:DIS-001` or ask `legend_consult(view="why", node_id="dismissal_ledger_current:DIS-001")`. Map shows recorded notes and linked premises. Atlas previews selected changes above the complete combination history. All views are derived from existing records. No ranking is updated by a search.

When an important judgment changes, a short sentence in the existing dossier may preserve what mattered. “We expected X because P. D weakens this part, leaves Y open and makes Z worth revisiting if T appears.” Ordinary prose remains valid. Optional headings such as `**Necessary premise.**`, `**Contributory premise.**`, `**Accessory premise.**`, `**Alternative.**`, `**Deferred.**`, `**Correction.**`, `**Restriction.**`, `**Comparator change.**` and `**Reopen.**` expose explicit notes. Include the reason for deferral and the observation that could change it when known. Dossier scope stays visible on every related finding. A premise key refers to a particular passage within an edition. Similar wording elsewhere does not merge premises. Missing roles remain unspecified. Quoted notes can be truncated or limited to a source link. Chronology alone cannot recover the reason for a decision.

#### A note for one finding

To keep a decision local to one finding, start a line in its existing Markdown source with the exact ID in brackets. A date, when present, dates the review. The finding keeps its own version. The source link and blob identify the reviewed text. A short example follows.

```text
[finding:example] 2027-01-01 **Contributory premise.** Workload was comparable. **Decision.** Defer the pair after the workload check failed. **What remains.** The single agent still merits review. **Reopen.** Compare at equal work.
```

Use only the parts you know. A lone `**Reopen.**` is useful. Other labels include `**Premise.**` (unspecified role), `**Necessary premise.**`, `**Accessory premise.**`, `**Prior.**`, `**Evidence.**`, `**Alternative.**`, `**Deferred.**` and `**Correction.**`. Use a separate line for another decision. The reader never joins separate lines to complete an argument. Keep ordinary prose for complex or ambiguous links. Unrecognised or repeated labels in a scoped line leave it unindexed. Fenced examples are skipped. Refresh the existing source hashes for all classifications citing the edited file after reviewing their locators.

[The short-pulse reassessment](../../disease-models/wwox/research/protection_activation_recovery/three_rates.md#strategy-lead-reassessment-of-the-measurement-choice) illustrates the distinction between measurement and biology. Try `python3 framework/scripts/scientific_graph.py consult why finding:par-pulse-width --limit 8` or `legend_consult(view="why", node_id="finding:par-pulse-width", limit=8)`. In `what_if`, select one premise ID with `query` if needed. Read `survives` for explicitly retained conclusions. In `revive`, each scoped condition travels with its own line. Empty fields leave the issue open. Keep the date of any new reassessment explicit when revisiting older evidence.

### Reading the same records in the browser

In Map, use the search selector for a measurement, a recorded limit or the passage index by PMID. Related wording is opt-in. The paper link with `?view=evidence` hides previous interpretations until requested. A numeric panel listed as a `receipt mention` is tied to both a declared study and the exact dossier output. An explicit declaration of non-inspection is displayed separately from unknown coverage. A more precise dossier reference requires a matching study URL and supplement number. The receipt and dossier remain separate sources. The full record can document additional qualifications. Free prose cannot enter the panel field.

Explicit dossier checks on specificity, sensitivity or counterexamples retain the original text and line. Treat these as leads for review. From a finding, follow related questions up to two steps and inspect the route, shared inputs and context. For example, try `consult dependencies finding:vesicle-reuse-sv2a --family shi-2026-whole-brain-perturb`. Overlap can be unknown even between records with different identifiers. In the combinations view, check each omission against exact component names. A missing pair in this catalogue leaves its value open. Expand individual entries for exposure evidence.

When comparing older exports, a `coverage` change concerns fields newly available or absent in the projection. Compare the underlying source before interpreting any index difference. The CLI rebuilds both commits with the current reader. MCP compares the two supplied snapshots as exported. For combinations, a change in catalogue membership alone carries no reason for entry or removal.

The public Atlas includes working rankings and curator annotations and applies publication filters. The Git view uses the committed records. For like-for-like checks, compare common IDs at one revision and inspect missing fields and extra record kinds separately. Keep the publication filters in force even if this prevents exact parity. The MCP reader reuses one combination edition for successive consultation requests. The release revision is checked on each call and a replaced local file invalidates the cached copy.

## Short local lookup

`brief` returns the source, status, decision fields and at most ten typed links. Direct qualifications and objections come first. Check omitted counts, labels marked as excerpts and dated notes before relying on a summary. Correction flags are keyword hints. Notes are sections starting with a dated ADV heading in the portfolio next-action field. Undated text and other fields still require the full row. Request the exact note again for each ID you need. The curator prepares an index from committed content before private overlays. Other checkouts rebuild it on demand when the revision or reader differs.

```bash
python3 framework/scripts/scientific_graph.py brief RP-054
python3 framework/scripts/scientific_graph.py brief RP-054 --note ADV-380 --note ADV-390 --note ADV-395
python3 framework/scripts/scientific_graph.py brief finding:wu-ich-microglia
```

## Check usefulness

In the existing review, sample eligible handoffs. Count those with an actual verified source, a changed decision, confirmation or fallback. Check whether a missed objection would reverse the decision. Compare time and returned text on the same task and revision, including cold starts. Use provider token counts only where recorded. Local `usage --worktrees --since YYYY-MM-DD` aggregates CLI events across available worktrees, excluding new `--measure` trials. It excludes MCP and deleted worktrees and cannot distinguish every historical test. It records no query text or actor. Treat counts as diagnostics. A higher call count is no success criterion.

## Further navigation

```bash
python3 framework/scripts/scientific_graph.py overview
python3 framework/scripts/scientific_graph.py search perampanel --kind 'compound comparison'
python3 framework/scripts/scientific_graph.py open comparison:perampanel
python3 framework/scripts/scientific_graph.py path compound:perampanel PMID:35654603
python3 framework/scripts/scientific_graph.py impact PMID:35654603 --hops 2
python3 framework/scripts/scientific_graph.py search myelin --context oligodendrocyte
python3 framework/scripts/scientific_graph.py search Q230P
python3 framework/scripts/scientific_graph.py search recall --kind tool
```

Each record shows available source, location, identity, and status. Arrows retain their recorded direction when followed backward. The symbols ! and ≈ denote explicit contrary evidence and qualifications, respectively. These links appear first. Counts by type include entries beyond the display limit. `UNTYPED` denotes a reference between claims. Paths may traverse citations, questions, and hypotheses. Inspect the declared type and source before interpreting a relationship biologically. Check whether entries reuse the same experiment before treating them as independent evidence. Graph proximity and the number of paths describe graph structure. Open the source for experimental conditions and contrary evidence. Missing information remains unknown.

Science and SCI_CODEX can start with a question and a subset of relevant findings. When making a decision or synthesis, open the complete records, including negative findings and conditions for reopening. For an independent first reading, record observations from the source before opening the graph. Use the model and full registers for a wider audit. The `registry_records.py get` command retrieves records from the checkout when the graph is unavailable.

The overview groups records by domain terms in their titles or by record type. Open a line between groups to see the registered relationships and their sources. Selecting a node opens its neighborhood. Select **+** on a neighbor to expand a branch while keeping the current anchor. Open branches persist when you change grouping or return to the overview. **Find related mentions** searches titles, targets, recorded contexts, and outcomes beyond the immediate neighborhood. A text match is a discovery aid with a source link. Registered relationships are displayed separately. Bookmarks persist during the visit. Outcome direction comes from structured fields. Directed cycles can include documentary references.

## Publish a classified finding

The scientist or ADV closing a WWOX question records the finding with the reviewed source in the same change. This includes negative results, corrections and hypotheses. Apply the usual publication and scientific checks. Keep confidential work in the private review channel. Preserve the underlying registers and reading receipts.

1. For a public note under `disease-models/wwox/research/`, put its repository path in the portfolio's semicolon-separated `sources` field where applicable. A uniquely resolved Markdown path creates a citation link. If classification is pending, the private curator receives the note for review.
2. Once classified, add one `*.finding.json` per result beside the Markdown note. Follow [the microglia example](../../disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/wu_ich_20261215/microglia.finding.json). Keep the ID stable. Give the source filename, exact Git blob from `git hash-object <note>`, line, context, endpoint, finding, limits and topics. Reuse existing topic labels. Include a portfolio ID and a PMID only when applicable. Write the PMID explicitly in the source. Optional `related` IDs link to existing questions for navigation only.
3. Choose `DATA`, `INFERENCE`, `HYPOTHESIS` or `EXPANSION`. Preserve the documented reading depth (`dataset_only`, `abstract_only`, `queried_not_full_read`, `partial_fulltext_read`, `complete_fulltext_read`). A complete read requires a [full-text receipt](../protocols/fulltext_read_receipt.md) with `verbatim_locators` captured while the paper is open. A reanalysis remains distinct from study passages. No automatic causal claim, ranking or evidence upgrade follows.
4. After committing, check the exact finding and topic with `python3 -B framework/scripts/scientific_graph.py open finding:<id>` and `open topic:<slug>`. Publication on main rebuilds the public Atlas. Verify the revision and the finding in `legend_map` and, for studies, the separate `derived_findings` in `legend_evidence`.
5. On a source edit the old finding disappears from the rebuilt graph. Recheck the conclusion, limitations, line and blob before renewing it. Remove a withdrawn record. The private refresh records gaps in `status.json` under `finding_review`. Daily review prioritizes changed and unclassified portfolio sources in bounded batches. Reviewers flag missing or withdrawn files separately. The responsible scientist decides which classifications to publish.

### Provenance and reuse

Use one stable finding ID for a claim across corrections. A distinct analysis can reuse the same material. Record the original research team, input accession, samples or pools, and the analysis method in the approved public note. Keep the date, reason for a correction and version it replaces there. Publish only approved extracts. Do not copy private review locations into the public files.

The classification supports these optional fields.

| Field | Meaning |
|---|---|
| `attribution` | Approved credit for the analysis, up to 160 printable characters. Credit the original investigators separately in the note. |
| `version` | Printable string up to 40 characters. Keep the same ID when updating the note and classification together. |
| `evidence_sets` | Up to 32 unique public identifiers for shared inputs. Use lowercase letters, digits and hyphens, starting with a letter or digit, up to 96 characters. Reuse an existing ID when the material matches. |
| `show_limits` | Set to `true` when the entire reviewed `limits` text should accompany the linked compound in compact summaries and ranking results. |

Open `evidence-set:gse158684-syn1-p17-hippocampus` to see several analyses of the same pools. Inspect the sample lists before counting independent observations. Different identifiers can still overlap. An absent identifier leaves overlap unknown. The compound summary reports how many linked findings declare inputs (`findings_with_inputs`) and how many unique identifiers occur among them (`declared_input_count`). Neither counts independent experiments. The shared input warning includes reuse across compounds. The full record lists these other compounds under `also_used_for`. Missing declarations leave the overlap unknown. Follow the `related_findings` IDs on the full card to audit the assignments.

On 17 December 2026 we checked the source notes for the earlier glial, selector and redox analyses. The graph now groups the shared hippocampal nuclei, bulk tissue, cortical libraries and organoids by preparation. This metadata addition leaves the deposited claims and rankings unchanged.

A finding must explicitly link a compound via `related`. The ranking catalogue must resolve to one registered compound through its dossier README. The resulting research links are for navigation only. They never assign a score. Check the full compound card, brief, both goals and scenarios in the new edition. Review any change to a ranking rationale separately. A superseded or withdrawn finding should disappear from active views. Preserve its history in Git.

### Intervention cards and physiological packages

The graph accepts a single `disease_assertion` or a list of `disease_assertions`. Both formats expose one node per assertion. The input digest covers the sorted JSON input encoded by the bridge. The card URL and the original assertion source and locator have separate fields in the reader. A matching digest verifies the input representation only. Rebuild the card and compare the entire result before relying on its interpretation.

For conflicting exact matches, the bridge returns `UNRESOLVED` with the candidate identifiers. Reconcile contexts and competing results before reuse. Within a physiological package the reader rejects duplicate primary keys and repeated identical consumer links. Local IDs can recur in other packages.

Keep only current rows in the active inputs. When marked withdrawn or superseded via `withdrawn` or `superseded_by`, a classified finding leaves active views and its source enters review. Affected bridge packets and hypothesis tables require a reviewed replacement before import. Keep prior versions and the reason for the change in the source history. These checks do not infer a replacement from similar wording.

## Reviewed portfolio corrections

When a review clarifies an existing register entry, keep the dated original. Record the interpretation and its limit in [portfolio_corrections.tsv](../../disease-models/wwox/research/drug_repurposing/portfolio_corrections.tsv), one row per question. Identify the reviewed fields and any supporting paths and lines. Compute `correction_digest(row, fields)` in `scientific_graph_sources.py` from the portfolio row and the list of field names. Check the support again before renewing a digest. A changed field suppresses the summary and places the question ID in the portfolio review queue.

Open `correction:RP-005` for an example. The portfolio brief and map show the reviewed text separately from keyword matches. The link documents interpretation of the existing record. A new scientific finding still follows the classification and receipt process above.

## Local map

The server supplies an updated view on reload. The standalone HTML works offline for search, records, and internal relationships. Links to GitHub and PubMed require network access.

```bash
python3 framework/scripts/scientific_graph.py serve
python3 framework/scripts/scientific_graph.py map files/wwox-atlas.html
python3 framework/scripts/scientific_graph.py diff HEAD^
python3 framework/scripts/scientific_graph.py map files/atlas-changes.html --since HEAD^
```

The local server listens on `127.0.0.1:8765` and signals new revisions. A diff shows added, revised, and removed nodes, together with changes to relationships. Line movement alone leaves the scientific record unchanged. All ordinary commands accept `--rev`, `--limit`, and `--json` before the subcommand. Search reports the size of the full result set. The graph uses regular versioned files. Save the commit SHA, question, node IDs, and source references to reproduce a decision. Changes to inputs or the graph reader invalidate the local cache.

## Lab rankings and coverage

The publication and private working scores have separate sources. `rankings` reads the latest numbered lab snapshot and reports its round and digest. Use `--directory` to choose another snapshot directory. The round's catalog explicitly links compounds to dossiers, including associations across translated names. The catalog digest and row accompany each link. Unlinked names remain searchable, and normalized names link directly only when the match is unique. The working-rankings HTML contains private scores.

```bash
python3 framework/scripts/scientific_graph.py rankings Perampanel --goal crisi
python3 framework/scripts/scientific_graph.py map files/internal-atlas.html --with-working-rankings
```

Coverage counts registers, dossiers, cards, endpoint comparisons, stated biological windows, open questions, located evidence, hypotheses, and tools separately. Dossier sections include an orientation excerpt and a source link. Experimental claims retain their available context, direction, reading depth, and source. Tool records come from the routing table and skills that cite them. Unresolved links are counted by type. Other directories and unintegrated private research can hold further evidence.

`python3 framework/scripts/scientific_graph.py usage` reports query counts, median time, and median bytes by operation in the current checkout. The local log records time, operation, latency, and response size. `--measure` reports the individual measurement. Actual token counts require model telemetry. To evaluate comprehension, compare the researcher’s decisions with the source dossiers, including handling of contradictions, incompatible ages or models, and the discriminating experiment. Viewing a record establishes access. A reading receipt documents scientific reading.

## Graph curator and internal atlas

Open `files/atlante-legend.html` to search the lab catalog. From a source, follow identifiers to related documents, open table rows that declare relationships, or enter the research map. The map exposes research areas, biological domains, contrary evidence, compounds, and interventions. Each edge preserves its recorded direction and qualification.

The catalog indexes the requested Git tree, changes in registered worktrees, and private lab archives. New paths appear on the next scan. Document history is available through Git. Attachment coverage separates indexed text, archive entries, images, large datasets, and material that needs inspection. Source counts include entries indexed only by path. Credentials, caches, links to external directories, and the curator’s generated output are excluded. Add external archives with `refresh --include label=/path`.

The curator preserves revisions, qualifications, contradictions, and stated evidence strength. A hypothesis table retains its status when it includes directional columns. Shared citations connect documents. Validate the scientific interpretation against the register and primary source.

Install the Linux user services from a checkout with the current code:

```bash
python3 framework/graph_curator/install.py --root /path/to/lab --review-thread CURATOR_THREAD_UUID
systemctl --user start legend-graph-curator.service
```

The installer copies the program to `files/graph-curation/bin`, schedules a scan every ten minutes, and enables private text search. The private service binds to loopback and uses the access form generated in the lab. The public site has a separate release cycle. The 07:00 Europe/Rome review uses the curator’s read-only session and private review history. Reports are stored in `files/graph-curation/output/reviews/`. The curator alternates between recent and earlier material. Proposed relationships include an exact quotation, revision, and line. If a source version changes, the annotation is removed from the current display and counted for review. The first review can be carried out in the curator’s conversation. `status.json` reports the last completed revision, time, scopes, coverage, and errors. `history.jsonl` records previous scans and `change_log` tracks individual sources.

Verify an update by opening a known source by identifier. The private service also searches contents. The offline catalog searches names, paths, and identifiers. The command `python3 framework/graph_curator/curator.py --root /path/to/lab find "search text"` returns references, lines, and excerpts. Scientific readers remain responsible for recording readings and evaluating evidence strength.

## Public atlas and agent access

The dashboard links to the [LEGEND Atlas](https://marinomassimo-dot.github.io/legend-development/atlante/). The home page gathers the current model, research strands, chains of evidence, open questions, reconsidered hypotheses, and SCI_CODEX rankings. Open a compound for its score, barrier, decision, and source. Catalog search accepts names, paths, and identifiers. Bibliographic records link to the publication. ADV review notes and SCI_CODEX decisions retain their provenance.

`atlante/orientamento.json` provides entry points. `atlante/indice.json` identifies each compound file. `atlante/fonti/PMID<id>.json` gives sample locators, supporting qualifications, and contrary links. Each result includes its revision. Run the read-only MCP server with the Python MCP v2 SDK using `python framework/graph_curator/agent_access.py`. It provides `legend_overview`, `legend_map`, `legend_sources`, `legend_rankings`, `legend_compound`, `legend_dossier`, `legend_history`, and `legend_evidence`.

In `legend_map`, search by name or identifier, or open an exact node to see its neighbors, directions, sources, and qualifications. Supply both `node_id` and `query` to search outside the node’s immediate neighborhood. The optional `field` accepts `title`, `target`, `model`, `endpoint`, or `provenance` (credit, version or input ID). `legend_sources` and `legend_rankings` accept a zero-based `offset` and return the total across all pages in the selected scope. Advance by the number of returned rows, including ties. Keep the revision fixed while paging. The dedicated lookup index is `atlante/mappa/indice.json`. Adjacency files are partitioned by the first two hexadecimal digits of SHA-256 on the UTF-8 node ID. Without MCP, `python3 framework/graph_curator/agent_access.py --node RP-019` reads the same public neighborhood. Use `--query` and `--field` for text search and `--atlas-dir` to read a local build.

`legend_compound` with `brief=true` returns the rank, score, status, limitation, and deciding evidence for both goals. Follow a dossier ID to its citations. Integrated documents link to the source line at the recorded revision. Indexed studies can have separate evidence records. The comparison with Graphify can be repeated by indexing the curator's code through its local extractor and querying that graph over MCP.

For a read-only local edition, build from a clean checkout of one approved public commit into a **new** directory. Use the complete directory, including the catalogue assets. Keep `agent_access.py`, `map_assets.py`, `consultation.py` and `consultation_context.py` from that commit together. With the Python MCP v2 SDK installed, configure the local stdio process to run the second command with absolute paths.

```bash
python3 -B framework/graph_curator/pages.py /path/to/edition
python3 -B framework/graph_curator/agent_access.py --atlas-dir /path/to/edition
```

Check the distributed file hashes before launch. The reader pins the local revision and rejects mixed revision records. It does not authenticate the files. Give it read-only access to the snapshot. Omitting `--atlas-dir` selects the public web service. Client prompts and tool results may still reach the chosen model provider. Verify the revision with `legend_overview`, check a known finding and its limits, and test a compound and its history. Stage updates separately and restart the reader with the new path. Keep the previous directory for rollback.

On a lab host with the MCP SDK installed, register the server in Claude Code from the project root using `claude mcp add --scope local --transport stdio legend_atlas -- /path/to/lab/files/graph-curation/bin/public-atlas/venv/bin/python /path/to/lab/files/graph-curation/bin/public-atlas/agent_access.py`. Fresh sessions can discover the project server from linked worktrees. Check the connection with `claude mcp get legend_atlas`. The Python command provides an alternative for isolated configurations.

### Compare verified public editions

For a managed reader, inspect `legend_overview().capabilities`. When
`comparison_available` is true and `previous_revision` is present, use
`legend_consult(view="changes", node_id="finding:par-pulse-width")`.
The default baseline is the preceding distinct edition accepted by this
host. A skipped publication may lie between the two revisions. Pin both
`revision` and `since` from the response when paging. An explicit `since`
may also name an older verified comparison snapshot listed in
`comparison_revisions`. The current side always follows the public Atlas.
`reconstructed_revisions` distinguishes historical snapshots rebuilt from
their exact released commits with the public exporter and its checks.
The standalone two-directory mode still requires an explicit `since`.

The guard retains compressed comparison inputs under its local `editions`
directory. The public revision, main index, orientation, full map index
and combination history must agree on revision, counts and unique IDs.
The first verified edition initializes storage. A second distinct edition
enables comparison. The active manifest binds the pair to its SHA-256
digests. A failed switch restores the previous manifest alongside the
reader. If Pages advances ahead of verification, comparisons stay unavailable
until the new edition passes. Ordinary lookups remain available.
No private catalog or source documents enter these snapshots.

Check changed fields before interpreting a difference. A shared document
edit can affect multiple fingerprints. Check the finding-scoped premise
and dated decision separately. A newly documented rationale may describe
a choice already made. A change in observability does not measure a change
in inhibition.

### Restore the MCP reader check

PLAN owns this user service. On a new Linux host, use a clean checkout of `main`
with a `development` remote, systemd user
services, Codex CLI with `queue`, and Python 3.11 or later with the MCP v2 SDK.
Run from the checkout root. Use the same interpreter for the service and the
shared Codex reader. For a fresh host with an existing SDK environment:

```sh
reader="$PWD/files/graph-curation/bin/public-atlas/agent_access.py"
python="$(python3 -c 'import sys; print(sys.executable)')"
codex mcp add legend-atlas -- "$python" -B "$reader"
"$python" -B framework/graph_curator/reader_guard.py --install "$PLAN_THREAD"
systemctl --user status legend-atlas-mcp-guard.timer
```

Set `PLAN_THREAD` locally to the current PLAN chat UUID. If `files/hfl20.plan`
exists, the two bindings must agree. For an existing managed installation, use
its interpreter and pass `--state-dir` pointing to the directory containing
`activated.json` and the complete versioned packages. For an existing regular
reader file, preserve the old installation outside the shared path before
bootstrapping. Keep bindings, local paths and state outside Git.

The installer checks the public edition before enabling the timer. Every five
minutes it checks for a new revision. It compares Pages with the remote and
local Git modules, tests the nine tools, eleven consultation improvements,
six memory views and scoped premises, and compares CLI and MCP results.
If the remote has advanced only this manual, the guard verifies that the
Pages revision is its ancestor and that this file is the sole difference.
It tests the published revision and records that revision in the comparison.
The check can fetch missing objects for a published data update. It verifies
the reader modules against local `main` before using them. Identical packages
are tested in place. A changed package passes in isolation
before the shared link is replaced and the checks run again. A failed switch
restores the previous package. An interrupted switch is recovered on the next
run. A fresh installation has no previous package to restore.

The default state directory is `~/.local/state/legend/atlas-reader`.
Read `guard-state.json` for the last passing edition and `guard.log` for
scheduled runs. Rollback or repeated failure queues one alert to PLAN per
failure episode. Use the same interpreter and state directory with `--check`
to repeat the full test. To pause, run
`systemctl --user disable --now legend-atlas-mcp-guard.timer`.

### Verify a reader update in an open Codex chat

A running client can fetch the latest Atlas through an older reader. Check
the guard's passing **data revision** against Pages and inspect the active
**reader package** separately. A data-only refresh can reuse the package.
During publication, wait for the guard to validate the edition.

In the same open chat, compare a real response with a fresh process at the
same revision. For example, check both dated impacts in
`turning_points combination:gln-pyruvate` at limit 1 and the independent
delivery movement for `combination:b2-naca`. With a verified pair, check
that `changes` for `finding:par-pulse-width` returns the same result with
and without an explicit `since` set to `previous_revision`. Use a current
reference case if later movements displace these summaries. A tool count
alone cannot verify which code answered.

If only existing chats lag after a normal MCP reload, an authorized operator
can test a connector-only refresh and rollback in an isolated profile.
On the tested Codex host, changing only the `LEGEND_ATLAS_RELOAD_TOKEN`
environment value for `legend-atlas` refreshed the cached reader. The value
was the SHA-256 of the verified module digest map serialized with
`json.dumps(modules, sort_keys=True).encode()`. Verify the live process
separately. Preserve existing environment entries. Use the supported configuration
writer with the expected version, then reload MCP and repeat the same
queries in the open chats. If the check fails, restore the previous value
or remove it if originally absent, reload and verify. Leave unrelated
connectors, chat state and permissions intact. No token change is needed
for a data-only update.

### Public synchronization

Pages builds the map from the release revision. Add `--publish-atlas` when installing the curator on a publishing host. Source scans run every ten minutes. Public synchronization checks hourly. On a publishing host, `sync_pages.py` sends the snapshots and current annotations through the public repository gate. Changes to a source version supersede its annotations. The public catalog indexes research cards, bibliographic references, and repository sources. Full-text copies acquired by the lab stay in the local catalog.

Run the reading comparison using `python3 framework/graph_curator/compare_readings.py Ganaxolone --slot 1`. Independent sessions with the same model receive the two filtered register rows, the complete record, or the compact summary. Eight fields are checked against the source. Times include session startup. Provider token counts include context and distinguish cached input. The test measures retrieval after documents have been located.

Compound records and `legend_history` show the rank, score, and qualification by goal and round. Consecutive rounds with identical values are grouped. A missing round breaks the sequence. Each snapshot has a checkable SHA-256 in `storia/fonti.json`. The history records the original SCI_CODEX snapshot digest. The public snapshot applies reviewed English wording only where the source text digest matches `rank_notes_en.json`. Scores, order and qualifications come from the original ranking. A reviewed key whose source text was reworded no longer applies and would leave the surface in the untranslated source; `published_inputs.py` therefore refuses to build while any reviewed key matches no current source text, and `python3 framework/graph_curator/published_inputs.py <root> disease-models/wwox/research/scientific_atlas --audit` counts, per translated field, the keys applied, orphaned, dormant (source held but not published this round) and untranslated, writing nothing.

Each indexed study has a public record at `fonti/PMID<id>.html` with its recorded passages. `legend_evidence` accepts `status`, `offset`, and `limit` to page through results or distinguish passages marked as found or sought. Surface type and the relationship between panel and text come from the register.

`legend_sources(query, scope, limit)` searches the public source index. The page and MCP use the same checksummed records. Results identify a path match or a match to a linked identifier. If a molecule is missing from the rankings, `legend_compound` can surface ADV documents with that molecule in their paths.

For **Neuronal Resilience & Recovery**, use `legend_rankings(goal="combinations", limit=25, offset=0)` or `atlante/combinations.json`. Use `scenario="delivery"` for the separate, delivery-adjusted order when available. It includes the original rank, paired assessment and component exposure sources. History and directional changes always refer to the mechanism order. Page through the total to include holds (null rank). Each record includes its assessment, mechanism, limitations, proposed test, references and earlier reviews in `history`. Read the [assessment method](../../disease-models/wwox/research/resilience_combinations/README.md) before interpreting movement.

Open **Score breakdown** on a compound record for six criteria and their plausible ranges. The MCP `legend_compound` accepts `scenarios=true`, and `legend_rankings` accepts `base`, `preclinical mechanism`, or `access and feasibility` for `post-spasm epilepsy` and `development`. The goals retain separate rankings.

Public pages check `revisione.json` on opening and every ten minutes while visible. Reloading preserves the path, search, or node in the address.
