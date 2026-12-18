#!/usr/bin/env python3
"""Print the cheap guard suites that the paths changed by a branch can turn red. Advisory and print-only: it runs nothing, writes nothing and gates nothing.

Why this exists. A gate run on main takes more than an hour, and a landing runs the publication gate and the committed-view checks, not these suites, so a defect in one's own diff was
learned about an hour after it landed, with other landings stacked on a red main (ADV-237, measured on gate runs of 2026-11-22 to 2026-11-24; the numbers are in the HE record beside the
checkpoint). A SELECTION, never the release battery: running what it prints means "the suites these paths usually break did not break", nothing more.

    python3 framework/scripts/landing_suites.py                  # the diff since the merge base with development/main: the suites, then one command that runs them
    python3 framework/scripts/landing_suites.py --base <rev>     # another base

The change judged is `merge-base(base, HEAD)..HEAD`, the author's own work, not what others landed since; only committed changes are seen. The rules are RULES below, one line each, with the
red run that earned it. A suite already red on main stays red here too (`ci_runs.py status <sha>` says which). Not selected on purpose: the whole of `test_repurposing_view.py` (about 20 minutes; the
landing tool already checks the committed views; one 2-second class of it is selected for card, needs and ranking changes) and the other long suites.
Exit codes: 0 the selection was printed (possibly empty) · 2 invalid invocation or the base cannot be resolved.
"""
from __future__ import annotations

import argparse
import fnmatch
import subprocess
import sys
from pathlib import Path

def _any(paths: list[tuple[str, str]], *patterns: str, status: str = "") -> bool:
    return any((not status or st.startswith(status)) and any(fnmatch.fnmatch(p, pat) for pat in patterns) for st, p in paths)


# (suite path, predicate over [(git status letter, path)]); the comment names the red runs that earned the rule
RULES = [
    # the two quick suites of the README's pre-freeze habit that no 2026-11-22..24 episode needed: a link, a shebang without +x, a wrong relative path (2026-11-21)
    ("scripts/test_release_surface.py", lambda c: _any(c, "*", status="A")),
    ("scripts/test_fresh_clone_reader_journey.py", lambda c: _any(c, "*.md")),
    # #2237, #2277, #2285: a new document or script naming a command that does not exist
    ("scripts/test_documented_commands.py", lambda c: _any(c, "*.py", "*.md")),
    # 2026-12-15 (gate runs #3946 to #3951 red from 7566d6942, about 70 minutes each): a manual named the depth `complete_fulltext_read` and no landing ran this 0.1 s suite. The paths are its INSTRUCTION_SURFACES
    ("scripts/test_locator_obligation_reaches_every_route.py",
     lambda c: _any(c, "CLAUDE.md", "AGENTS.md", ".claude/skills/*/SKILL.md", ".claude/agents/*.md", "framework/manuals/*.md", "framework/protocols/*.md", "framework/instruction/*.md", "scripts/test_locator_obligation_reaches_every_route.py")),
    # 2026-12-15 (gate runs #3954, #3955 red, second cause): a new skill was not in the full-text route registry. A new or removed skill or agent, or the registry itself (0.4 s)
    ("scripts/test_fulltext_trace_contract.py",
     lambda c: _any(c, ".claude/skills/*/SKILL.md", ".claude/agents/*.md", "framework/config/fulltext_route_registry.json", "scripts/test_fulltext_trace_contract.py")),
    # 2026-12-15 (ADV): a classified finding with a 691-character `limits` (bound 600) landed green and broke the Atlas read; the class builds the real graph, 2 s
    ("framework/scripts/test_scientific_graph.py LiveFindings", lambda c: _any(c, "*.finding.json", "framework/scripts/scientific_graph_sources.py")),
    # #2067: a ragged TSV
    ("scripts/test_structured_data_integrity.py", lambda c: _any(c, "*.tsv", "*.csv", "*.json", "*.jsonl")),
    ("scripts/test_link_targets.py", lambda c: _any(c, "*.md")),
    ("scripts/test_section_references.py", lambda c: _any(c, "*.md")),
    ("scripts/test_tool_routing.py", lambda c: _any(c, "framework/scripts/*", "scripts/*")),
    # #2322, #2325 (ADV-252): a new test asserted an absence in a body naming a registry path. The paths are the guard's own SCOPES
    ("scripts/test_no_closed_world_assertions_on_live_state.py",
     lambda c: _any(c, "framework/scripts/test_*.py", "scripts/test_*.py", "disease-models/wwox/analysis/scripts/test_*.py")),
    # 2026-12-05 (#3548 to #3576, 29 gate runs of about 90 minutes red): framework/graph_curator/test_curator.py and test_pages.py called `unittest.main()` without `verbosity=2`, and the check
    # that names such a suite (this class of the verdict suite, 2 s) ran only in CI: no rule selected it and the suite-naming clause below covers disease-models/ only. Any test file a change adds or edits, anywhere
    ("scripts/test_release_runner_verdict.py EverySuiteCanBeAskedWhyItSkipped",
     lambda c: any(st[:1] in ("A", "M") and Path(p).name.startswith("test_") and p.endswith(".py") for st, p in c)),
    # 2026-12-07: the cache proof pins the size of the gate suite; tests added from 8c6c01624 on left main red and no landing ran the proof. Only the class that counts, never the 2-minute proof
    ("scripts/test_public_release_gate_cache.py BaseSuiteSize", lambda c: _any(c, "scripts/test_public_release_gate.py")),
    # 2026-12-07: a widened privacy vocabulary passed the tree gate and test_pages.py while the real atlas build failed on its own generated page (it scans its output and stops on a BLOCK);
    # only the publication would have said so. 74 s alone on 2026-12-07 (peak about 450 MB), so for these two paths only (23 such commits from 2026-11-30 to 12-07)
    ("framework/graph_curator/pages.py --check", lambda c: _any(c, "scripts/public_release_gate.py", "framework/graph_curator/*")),
    # #2289-#2297: debt_report.py imported the Advisor
    ("framework/scripts/test_strategic_advisor.py", lambda c: _any(c, "framework/scripts/*.py")),
    # #1981, #2289-#2297: a registry changed and the batch queue or the pathograph was not satisfied or not regenerated
    # #2370 (ADV-274): the queue also scans every `*_current.md` (a retracted PMID cited in the discovery ledger), not only the registries
    ("framework/scripts/test_batch_queue.py", lambda c: _any(c, "disease-models/*/registries/*", "disease-models/*_current.md")),
    ("framework/scripts/test_pathograph.py", lambda c: _any(c, "disease-models/*/registries/*", "disease-models/*/analysis/*")),
    # 2026-11-28: BATCH_20261128_005 added a rat clause to a CLAIM 005 field; test_trace_claim_foundation stayed red on main for every later push (#2835 on), because no landing ran it.
    # The suites below open the live claim or paper registry and assert on it, each under 4 s (timed 2026-11-28 on a loaded host, about 15 s together)
    *[(suite, lambda c: _any(c, "disease-models/*/registries/claim_registry_current.md", "disease-models/*/registries/paper_registry_current.md"))
      for suite in ("framework/scripts/test_trace_claim_foundation.py", "framework/scripts/test_growth_anchors.py", "framework/scripts/test_generate_semantic_graph.py",
                    "framework/scripts/test_build_evidence_index.py", "framework/scripts/test_dependency_integrity.py", "framework/scripts/test_locator_count_crosscheck.py",
                    "scripts/test_canonical_structure.py", "disease-models/wwox/analysis/scripts/test_dismech_independent_protocol.py")],
    # #2811-#2826 (2026-11-28): BATCH_20261128_004 changed CLAIM 016 and the sealed DisMech sidecar stopped reproducing; the suite selected above passes on that tip (e8f112188),
    # this one test does not. It alone, named in full so that a rename fails loudly (about 6 s). Its inputs are the two registries, the receipt ledger and the authored data files
    ("disease-models/wwox/analysis/scripts/test_derive_dismech_sidecar.py SerialisationTests.test_committed_sidecar_reproduces_byte_for_byte",
     lambda c: _any(c, "disease-models/*/registries/claim_registry_current.md", "disease-models/*/registries/paper_registry_current.md", "*fulltext_read_receipts.jsonl",
                    "disease-models/*/analysis/data/dismech_*")),
    # #2962-#2973 (2026-11-28, 17:34Z to 19:04Z): a manifest landed whose receipt did not name its producer; all twelve gate runs were red on this one suite
    # and no landing ran it. It reads the live manifest folder and the receipt ledger (about 3 s)
    ("framework/scripts/test_manifest_receipt_provenance.py",
     lambda c: _any(c, "disease-models/*/research/deepdive_manifests/*", "*fulltext_read_receipts.jsonl", "framework/scripts/manifest_receipt_provenance.py")),
    # #1994, #2109: a receipt recorded and the two derived pages not regenerated
    ("framework/scripts/test_coverage_report.py", lambda c: _any(c, "*fulltext_read_receipts.jsonl", "*coverage_report*")),
    ("framework/scripts/test_reading_state.py", lambda c: _any(c, "*fulltext_read_receipts.jsonl", "*reading_state*")),
    # #2404: a card changed and the suite that keeps its reviewed copy went red (0.1 s)
    ("disease-models/wwox/research/drug_repurposing/cards_early_it13_p22_20261031/test_cards_early_it13_p22.py",
     lambda c: _any(c, "disease-models/*/drug_repurposing/cards_early/*", "framework/scripts/repurposing_bridge.py")),
    # 2026-11-25: a unit value in a packet's card text turned test_documented_commands red at IT's landing; a change of .json files only selects no document suite. Each checker reads
    # its own folder (under 1 s) and compares the stored cards with what the bridge builds
    ("disease-models/wwox/research/drug_repurposing/cards/check_cards.py",
     lambda c: _any(c, "disease-models/*/drug_repurposing/cards/*", "framework/scripts/repurposing_bridge.py")),
    ("disease-models/wwox/research/drug_repurposing/cards_early/check_cards.py",
     lambda c: _any(c, "disease-models/*/drug_repurposing/cards_early/*", "framework/scripts/repurposing_bridge.py")),
    # #2404: a card named a PMID the title cache does not hold. Only this class of the long view suite (about 2 s)
    ("framework/scripts/test_repurposing_view.py Titles",
     lambda c: _any(c, "disease-models/*/drug_repurposing/cards*", "disease-models/*/drug_repurposing/needs/*", "disease-models/*/drug_repurposing/ranking_it8*",
                    "disease-models/*/drug_repurposing/view/source_titles.json")),
    # #2353: needs.json changed and the ranking was not regenerated (about 30 s and 95 s)
    ("framework/scripts/test_candidate_tree_freshness.py", lambda c: _any(c, "disease-models/*/drug_repurposing/needs/*")),
    ("disease-models/wwox/research/drug_repurposing/ranking_it8_p9_20261029/test_ranking_it8.py",
     lambda c: _any(c, "disease-models/*/drug_repurposing/needs/*")),
    # #2421 (ADV-274): a PMID added to a mechanism-map record became the first evidence row of its query. Only the class that reads it (about 10 s)
    ("framework/scripts/test_repurposing_join.py CuratedLink", lambda c: _any(c, "disease-models/*/analysis/mechanism_intervention_map.md")),
]


def git(root: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    if done.returncode:
        raise ValueError((done.stderr or done.stdout).strip().splitlines()[0] if (done.stderr or done.stdout).strip() else f"git {args[0]} failed")
    return done.stdout


def changes(root: Path, base: str) -> list[tuple[str, str]]:
    fork = git(root, "merge-base", base, "HEAD").strip()
    out = []
    for line in git(root, "diff", "--name-status", "--no-renames", fork, "HEAD").splitlines():
        parts = line.split("\t")
        out.append((parts[0], parts[-1]))
    return out


# ADV-660 (2026-12-18): a test file a push adds or edits is run by the landing wherever it lives, EXCEPT these. 24 of the 29 test files that eleven commits touched that day were never named by the
# landing (the selector named a changed test file only under disease-models/), and five gate runs were red on a test of the day's own. The seconds are the gate runner's, from `ci_runs.py times` on the
# green run of 938ae6f4; a suite over about 90 s there is held back and PRINTED by name ("changed, not run here, run by the gate"), so the smaller population is said and not silent.
SLOW_SUITES = {
    "framework/scripts/test_repurposing_view.py": 668,
    "scripts/test_repository_surface_determinism.py": 383,
    "framework/scripts/test_safe_push.py": 103,
    "framework/scripts/test_self_test_coverage.py": 95,
}


def is_test_file(path: str) -> bool:
    return Path(path).name.startswith("test_") and path.endswith(".py")


def select(changed: list[tuple[str, str]], root: Path) -> list[str]:
    """Suites for the changed paths: a path, or a path and one class of it. A rule whose suite is not in this checkout is skipped; a `test_*.py` the change adds or edits, anywhere, is named itself unless it is
    in SLOW_SUITES (then `held_back` lists it). A deleted file is never named."""
    picked = [suite for suite, wanted in RULES if (root / suite.split()[0]).is_file() and wanted(changed)]
    picked += [path for st, path in changed if st != "D" and is_test_file(path) and path not in SLOW_SUITES and (root / path).is_file()]
    return list(dict.fromkeys(picked))


def held_back(changed: list[tuple[str, str]], root: Path) -> list[str]:
    """The slow suites this change adds or edits: named by the push as "changed, not run here, run by the gate"."""
    return [path for path in dict.fromkeys(p for st, p in changed if st != "D") if path in SLOW_SUITES and (root / path).is_file()]


def command_for(picked: list[str]) -> str:
    return " && ".join(f"python3 -B {path} < /dev/null" for path in picked)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default="development/main", help="the branch the change will land on (default: development/main)")
    parser.add_argument("--repo", default=None, help="repository root (default: the checkout holding this file)")
    args = parser.parse_args(argv)
    root = Path(args.repo).resolve() if args.repo else Path(__file__).resolve().parents[2]
    try:
        changed = changes(root, args.base)
    except ValueError as error:
        print(f"REFUSED: cannot read the change against {args.base}: {error}")
        return 2
    picked = select(changed, root)
    print(f"LANDING SUITES (advisory) — {len(changed)} committed path(s) since the merge base with {args.base}; {len(picked)} suite(s) selected, none run")
    for path in picked:
        print(f"  {path}")
    if picked:
        print("run them: " + command_for(picked))
    for path in held_back(changed, root):
        print(f"  CHANGED, NOT RUN HERE, RUN BY THE GATE: {path} (about {SLOW_SUITES[path]} s on the runner)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
