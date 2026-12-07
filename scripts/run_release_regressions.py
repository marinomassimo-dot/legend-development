#!/usr/bin/env python3
"""Run the complete public-release regression inventory from repository root."""

from __future__ import annotations

import argparse
import atexit
import fnmatch
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIORITY_TESTS = (
    "scripts/test_public_release_gate.py",
    "scripts/test_independent_privacy_scan.py",
    "scripts/test_losslessness_manifest.py",
    # Enrolled with the rule it guards, in the same commit: an operating rule whose test is
    # added later is unenforced for exactly as long as that gap lasts.
    "scripts/test_stop_policy.py",
    # `test_stop_policy` pins the two sections and checks the router links to their FILE.
    # This one checks the router links to the two SECTIONS, in the part of the surface read
    # before acting — the gap a session fell through on 2026-09-04 with every check green.
    "scripts/test_stop_policy_is_reachable.py",
    "scripts/test_documented_commands.py",
    "scripts/test_fresh_clone_reader_journey.py",
    "scripts/test_mission_contract.py",
    "scripts/test_link_targets.py",
    # Beside `test_link_targets` because it closes the gap between it and
    # `test_fresh_clone_reader_journey`: fragments and wikilinks are checked, inline paths are
    # checked, and a `§NN` citation into a named normative file was checked by neither. A live
    # misattribution of the anti-gate rule to a nonexistent `LEGEND_CORE` §26 sat on `main` for
    # six days after being caught once, in two files, with every suite green.
    "scripts/test_section_references.py",
    "scripts/test_public_claims_contract.py",
    "scripts/test_skill_packages.py",
    "scripts/test_agent_pipeline_contract.py",
    "scripts/test_provenance_coverage.py",
    "scripts/test_freeze_scope.py",
    "scripts/test_release_runner_verdict.py",
    # The runner names any suite that writes a tracked file under a guarded tree -
    # 54 dossiers were overwritten during an unattended battery on 2026-09-10 and
    # nothing could say by which suite. Enrolled beside the verdict suite it extends.
    "scripts/test_release_runner_guard.py",
    "scripts/test_repository_surface_determinism.py",
    "scripts/test_locator_obligation_reaches_every_route.py",
    "scripts/test_no_closed_world_assertions_on_live_state.py",
    "scripts/test_abstract_corpus_is_not_evidence.py",
    "scripts/test_release_surface.py",
    "scripts/test_generated_surfaces_are_regenerated.py",
    "scripts/test_structured_data_integrity.py",
    "scripts/test_external_manifest.py",
    "scripts/test_cli_smoke.py",
    "scripts/test_canonical_structure.py",
    "scripts/test_analysis_package_contract.py",
    "scripts/test_scientific_consistency.py",
    # Beside `test_scientific_consistency` because it is the same question one layer down: a
    # detection rule cited from a live surface must resolve to a row a reader can open. Added
    # 2026-10-21 after `D-31`, `D-33`, `D-35` and `D-36` were found cited and never minted.
    "scripts/test_detection_rule_citations_resolve.py",
    "scripts/test_public_prose_quality.py",
    "scripts/test_deepdive_method_contract.py",
    "scripts/test_fulltext_trace_contract.py",
    "scripts/test_phenotypic_neighbors.py",
    # The commit wrapper three concurrent actors depend on. Enrolled in the same
    # commit that versions the tool, because a wrapper that lived in a scratchpad
    # and shipped defective twice (2026-09-09 retrospective § 4.1) is exactly the
    # kind of infrastructure whose absence from the suite is how it stayed broken.
    "scripts/test_legend_commit.py",
    "launch/test_legend_launch.py",
    "framework/scripts/test_legend_lint.py",
    # The LIT Status validator LINT calls: vocabulary parsed from the log's own table, the
    # grandfather snapshot by identity AND exact value, and a migration that writes nothing
    # without --write. Enrolled in the commit that activates the check on main.
    "framework/scripts/test_lit_status.py",
    "framework/scripts/test_batch_commit.py",
    "framework/scripts/test_generate_semantic_graph.py",
    "framework/scripts/test_scientific_graph.py",
    "framework/scripts/test_coverage_report.py",
    "framework/scripts/test_batch_queue.py",
    "framework/scripts/test_pubmed_clipboard_to_seed.py",
    "framework/scripts/test_pubmed_corpus_harvest.py",
    "framework/scripts/test_fulltext_receipts.py",
    # Measures whether a reading that contradicted a persisted locator was audited
    # blind - the fourth Annex C.1 R4 trigger, added 2026-09-10. It reports a ratio
    # and never blocks; what the suite pins is that the ratio is honest.
    "framework/scripts/test_locator_contradiction_audit.py",
    # No gate reads a count a registry record asserts ABOUT a manifest against the manifest it
    # describes — which is how D-40 happened on 2026-10-20: an integrator ran
    # `len(d['verbatim_locators'])` over a MAPPING, got its six key names, and wrote 6 into two
    # records whose candidate had declared 11 and 9 correctly. A checker already existed and was
    # green, because its pattern wanted the count as the first token inside the parenthesis and
    # both records write `(schema v2, **11** persisted verbatim locators`. Enrolled now that the
    # parse reaches the measured variety of the wordings and carries a baseline: a ratchet, never
    # red on a repair, because repairing a registry sentence is the integrator's BATCH_COMMIT act.
    "framework/scripts/test_locator_count_crosscheck.py",
    # Parses the required ATTRIBUTION_CENSUS block and the two §21c keys. Also a
    # ratio, never a block: a measurement that can fail a build gets written to
    # pass the build.
    "framework/scripts/test_attribution_census.py",
    # Resolves a lot's internal edges before assignment. Offline in the suite;
    # its network routes are stubbed, because a regression that needs NCBI to be
    # up is a regression that will be disabled the first week it is not.
    "framework/scripts/test_lot_internal_edges.py",
    # A number in an orchestration record sits beside its producer or is listed - the
    # instrument for SPECIFICATION_NUMBER_PROVENANCE_GATE, after two quoted numbers in one day.
    "framework/scripts/test_record_number_provenance.py",
    # The P7 event ledger, enrolled in the commit that builds it. It reuses the receipt
    # ledger's chain-and-lock pattern, so the two suites go red together if that pattern
    # is broken — which is the point of not having invented a second one.
    "framework/scripts/test_event_ledger.py",
    "framework/scripts/test_session_self_eval.py",
    "framework/scripts/test_deepdive_manifest.py",
    # Two screens exited 0 over nothing screened (Mirror REV-EXPOST-20260911-001 F6, MF-6);
    # this suite drives both through the real subprocess and reads the exit code a gate reads.
    "framework/scripts/test_screen_exit_codes.py",
    # Derived surfaces bind to committed inputs or refuse (2026-09-09 C22): the guard and the
    # generator entry point that carries it, in a throwaway git repository.
    "framework/scripts/test_derived_inputs.py",
    # The per-paper work packet and the one-call check run, with the firewall test that asserts
    # no claim, dossier or prior locator reaches a reading through them.
    "framework/scripts/test_paper_packet.py",
    "framework/scripts/test_pubmed_identity_check.py",
    "framework/scripts/test_staged_receipt_check.py",
    "framework/scripts/test_record_staged_receipts.py",
    "framework/scripts/test_repurposing_bridge.py",
    "framework/scripts/test_discovery_lead.py",
    "framework/scripts/test_eutils.py",
    "framework/scripts/test_figure_legend_pairs.py",
    "framework/scripts/test_docx_to_text.py",
    "framework/scripts/test_docx_media_extract.py",
    "framework/scripts/test_pmc_bucket_fetch.py",
    # The clinical census connector, enrolled in the commit that adds it. Four states, no
    # pre-filter on phase or masking, and an empty answer that can never read as "no study
    # exists" — the properties the 2022 spectrum-drug-tracker audit showed a census can lose
    # in code while still looking like a census (_external_repos/MANIFEST.md).
    "framework/scripts/test_clinical_census.py",
    # The delegate census reads back the model and effort the dispatch asked for.
    "framework/scripts/test_session_model_census.py",
    # The repurposing adapter seam: discovery by directory listing, one-file removal measured by
    # deleting each adapter in turn, three states that stay three facts, and no score key in any
    # output. Offline through canned responses; the live measurement is recorded by hand.
    "framework/scripts/test_repurposing_adapter.py",
    # The join: every query names its origin record, a locator count is len(entries), the
    # evidence table keeps NO_RECEIPT / UNAUDITED / NO_MANIFEST apart, cards are bridge-built
    # hypotheses with an abstention, the run is byte-deterministic and reports its own diff.
    "framework/scripts/test_repurposing_join.py",
    "framework/scripts/test_phase_handoff.py",
    # Record-level access to the two large registries, with the Aqeilan adverse cases: identifier
    # ambiguity, identity versus incidental mention, a caveat mid-record, expansion by hop, and
    # an empty result that must not read as "the laboratory does not know this paper".
    "framework/scripts/test_registry_records.py",
    "framework/scripts/test_claim_retrieval_bench.py",
    "framework/scripts/test_claim_attention_bench.py",
    # Three suites that passed standalone and were in no battery (2026-09-11 self-evaluation,
    # question 19): the OA-index dissent screen, the manifest flag-drift screen, the self-test
    # coverage meta-test.
    "framework/scripts/test_oa_status_dissent.py",
    "framework/scripts/test_manifest_flag_drift.py",
    "framework/scripts/test_self_test_coverage.py",
    "framework/scripts/test_dependency_integrity.py",
    "framework/scripts/test_benchmark_input_surface.py",
    "framework/scripts/test_regenerate_adjudications.py",
    "framework/scripts/test_lease_state.py",
    "governance/scripts/test_governance_fingerprint.py",
    "framework/scripts/test_repo_root.py",
    # The suite above imports check_needles and never calls run(); every fail-open state
    # lived in run(). This one drives the script as a subprocess and asserts the exit code
    # a gate would read. It needs no PDF corpus — it builds its own single-page source.
    "framework/scripts/test_regenerate_adjudications_fails_closed.py",
    "governance/scripts/test_consolidate_approval_queue.py",
    "governance/scripts/test_consolidate_approval_queue_cli.py",
    "framework/scripts/test_growth_anchors.py",
    "framework/scripts/test_integration_matrix.py",
    "framework/scripts/test_record_conventions.py",
    "framework/scripts/test_artifact_index.py",
    # Tracked and passing, but absent from this inventory until 2026-08-23 — found by
    # test_release_runner_verdict.py's own "every tracked suite is actually run" check,
    # which was failing for this one reason before DISCOVERY was added beside it.
    "governance/scripts/test_candidate_content_hash.py",
    "framework/scripts/test_trace_claim_foundation.py",
    "framework/scripts/test_legend_handoff.py",
    "framework/scripts/test_build_evidence_index.py",
    "framework/scripts/test_pathograph.py",
    "framework/scripts/test_surface_census.py",
    "framework/scripts/test_locator_audit.py",
    "framework/scripts/test_dossier_quote_audit.py",
    "framework/scripts/test_reading_state.py",
    "framework/scripts/test_sync_epochs.py",
    "framework/scripts/test_figure_ppi_preflight.py",
    "framework/scripts/test_pmc_pow_fetch.py",
    "framework/scripts/test_recapture_snippets.py",
    ".claude/skills/legend-study-intake-triage/scripts/"
    "test_study_dedup_triage.py",
    ".claude/skills/legend-batch-inferential-sweep/scripts/"
    "test_batch_inferential_sweep.py",
    # The P2 upgrade of the Monarch/DGIdb thin slice: entity resolution with type and
    # species, pathways typed apart from gene symbols before the DGIdb request, offset
    # pagination with an explicit truncation statement, actions and sources preserved, the
    # error/incompleteness states kept distinct from zero results, and the approved-only
    # view as a stated choice rather than a silent default.
    ".claude/skills/legend-hypothesis-forge/scripts/test_kg_thin_slice.py",
    "disease-models/wwox/analysis/scripts/test_derive_dismech_sidecar.py",
    "disease-models/wwox/analysis/scripts/test_dismech_independent_protocol.py",
    "disease-models/wwox/analysis/scripts/test_export_dismech_dryrun.py",
    "disease-models/wwox/analysis/scripts/test_structural_analysis.py",
    "disease-models/wwox/analysis/scripts/test_md_q230p_pilot.py",
    "disease-models/wwox/analysis/scripts/test_md_helix_screen.py",
    "disease-models/wwox/analysis/scripts/test_md_helix_analyze.py",
    "disease-models/wwox/analysis/scripts/test_md_status.py",
    "disease-models/wwox/analysis/scripts/test_md_run_matrix.py",
)


def discover_tests(root: Path) -> tuple[str, ...]:
    """Include uncommitted suites; exclude ignored files and other worktrees.

    Source archives have no index: walk them while pruning dependency/cache directories
    and nested checkouts. Git failures in an actual checkout remain errors.
    """
    if (root / ".git").exists():
        result = subprocess.run(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard",
             "*test_*.py"], cwd=root, capture_output=True, text=True, check=True)
        return tuple(sorted({p for p in result.stdout.split("\0")
                             if p and Path(p).name.startswith("test_")}))
    found = []
    for directory, children, files in os.walk(root):
        children[:] = sorted(child for child in children
                             if child not in {".git", "__pycache__", "node_modules", ".venv", "venv"}
                             and not (Path(directory) / child / ".git").exists()
                             and not (Path(directory) / child).is_symlink())
        found.extend((Path(directory) / name).relative_to(root).as_posix()
                     for name in files if name.startswith("test_") and name.endswith(".py"))
    return tuple(sorted(found))


#: An exclusion is a decision with a reason, never a name silently absent from the battery.
#: Keys are repo-relative paths that exist; `test_release_runner_verdict.py` checks both.
NOT_RUN_BY_DESIGN: dict[str, str] = {
    "disease-models/wwox/research/drug_repurposing/memantine_20261123/test_wwox.py":
        "a command-line dossier script (arguments: files, gene_info, pairs, out), not a suite: run without "
        "arguments it exits 2 (argparse); imported by matching_sensitivity.py in the same folder",
}


def battery(priority: tuple[str, ...], discovered: tuple[str, ...],
            excluded: dict[str, str]) -> tuple[str, ...]:
    """Established order first, then every discovered suite, minus recorded exclusions."""
    return tuple(name for name in dict.fromkeys((*priority, *discovered))
                 if name not in excluded)


DISCOVERED_TESTS = discover_tests(ROOT)
# Preserve the established execution order, but no suite needs manual enrollment.
TESTS = battery(PRIORITY_TESTS, DISCOVERED_TESTS, NOT_RUN_BY_DESIGN)


#: Used only with `--jobs` above 1 (default: serial). A suite named here runs by itself after the parallel ones, and each entry says what it would collide on.
RUN_ALONE: dict[str, str] = {}

#: Started first with `--jobs`, longest first, so that no long suite begins near the end (CI times of #2460, 2026-11-25).
LONGEST_FIRST = (
    "framework/scripts/test_repurposing_view.py",
    "scripts/test_repository_surface_determinism.py",
    "framework/scripts/test_self_test_coverage.py",
    "framework/scripts/test_safe_push.py",
)


def plan_parallel(selected: tuple[str, ...], alone: dict[str, str]) -> tuple[list[str], list[str]]:
    """(suites that share the workers, in start order; suites that run by themselves afterwards, in inventory order). Every selected suite is in exactly one."""
    shared = [name for name in selected if name not in alone]
    shared.sort(key=lambda name: LONGEST_FIRST.index(name) if name in LONGEST_FIRST else len(LONGEST_FIRST))
    return shared, [name for name in selected if name in alone]


def worker_count(flag: int | None, environ) -> int:
    """`--jobs`, else `LEGEND_REGRESSION_JOBS`, else 1. Anything that is not a positive integer is an error, never a silent serial run."""
    raw = str(flag) if flag is not None else environ.get("LEGEND_REGRESSION_JOBS", "") or "1"
    if not raw.isdigit() or int(raw) < 1:
        raise ValueError(f"the number of jobs must be a positive integer, not {raw!r}")
    return int(raw)


def run_suite(relative: str, stdin=None):
    """One suite in its own interpreter: (name, completed process, start, end)."""
    started = time.time()
    result = subprocess.run(
        [sys.executable, relative], cwd=ROOT, stdin=stdin,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return relative, result, started, time.time()


SKIP_REASON_RE = re.compile(r"\.\.\. skipped ['\"](.+?)['\"]\s*$")
SKIP_SUMMARY_RE = re.compile(r"OK \(skipped=(\d+)\)")


def extract_skip_reasons(output: str) -> list[str]:
    """Return one reason per unittest skip, retaining unknown reasons explicitly."""
    reasons = [match.group(1) for line in output.splitlines()
               if (match := SKIP_REASON_RE.search(line))]
    declared = sum(int(value) for value in SKIP_SUMMARY_RE.findall(output))
    if declared > len(reasons):
        reasons.extend(["reason unavailable"] * (declared - len(reasons)))
    return reasons


STARTUP_ERROR_RE = re.compile(r"^(?:ImportError|ModuleNotFoundError|SyntaxError|IndentationError|TabError)\b", re.MULTILINE)
RAN_RE = re.compile(r"^Ran (\d+) tests? in ", re.MULTILINE)


def classify_suite(returncode: int, output: str) -> str:
    """Name what a suite run was, so "exit 0" is never read as "tests passed".

    EXECUTED, EXECUTED_WITH_SKIPS, ZERO_TESTS (expected but nothing ran: an emptied file prints
    nothing, a discovery that found no case prints "Ran 0 tests"), STARTUP_ERROR (non-zero
    a module-level import or syntax error before any "Ran N tests" summary) and FAILED. Suites that
    are plain scripts are not forced into the unittest format: any output at all counts as
    having run something.
    """
    ran = RAN_RE.search(output)
    if ran and int(ran.group(1)) == 0:
        return "ZERO_TESTS"
    if returncode:
        tail = "\n".join(output.strip().splitlines()[-3:])
        return "STARTUP_ERROR" if not ran and STARTUP_ERROR_RE.search(tail) else "FAILED"
    if not output.strip():
        return "ZERO_TESTS"
    return "EXECUTED_WITH_SKIPS" if extract_skip_reasons(output) else "EXECUTED"


def format_success_verdict(target_count: int,
                           skips: list[tuple[str, str]]) -> list[str]:
    if not skips:
        return [f"REGRESSION VERDICT: PASS ({target_count} targets)"]
    lines = [
        f"REGRESSION VERDICT: PASS WITH SKIPS "
        f"({target_count} targets, {len(skips)} skipped)"
    ]
    # 🔴 THE COUNT STAYS EXACT; ONLY THE PRINTING COLLAPSES. One suite can skip every case it
    # owns for a single reason — 27 identical lines, on 2026-09-18 — and a verdict nobody reads
    # to the end is a verdict that hides the one distinct reason further down. Repeats are
    # folded with their multiplicity, in first-seen order; the header's total is unchanged.
    folded: dict[tuple[str, str], int] = {}
    for pair in skips:
        folded[pair] = folded.get(pair, 0) + 1
    lines.extend(f"- {target}: {reason}" + (f"  [x{count}]" if count > 1 else "")
                 for (target, reason), count in folded.items())
    return lines


def format_timing_summary(durations: list[tuple[str, float]], top: int = 5) -> list[str]:
    """The slowest suites of this run, slowest first, plus the battery's summed suite time.

    Measurement only: nothing here reaches the verdict or the exit code. Until 2026-09-24 the
    runner knew each suite's start and finish (the guard uses them) and printed neither, so the
    first question about a slow battery — which suite — needed a hand-built timing loop.
    """
    if not durations:
        return []
    ranked = sorted(durations, key=lambda item: item[1], reverse=True)[:top]
    total = sum(seconds for _, seconds in durations)
    return ([f"SUITE TIME: {total:.1f}s over {len(durations)} suite(s); slowest {len(ranked)}:"]
            + [f"  {seconds:7.1f}s  {relative}" for relative, seconds in ranked])



def format_timing_annotation(durations: list[tuple[str, float]], environ, top: int = 15) -> list[str]:
    """One GitHub `::notice` line with the slowest suites, only inside Actions.

    Measurement only, like the summary above. A job's log needs a login to read; annotations are served without one, so this is the
    only way a per-suite CI time can be read from outside (`ci_runs.py times <sha>`). 2026-11-25: a speed-up measured locally could
    not be confirmed or refuted in CI because only the whole step's duration was public.
    """
    if environ.get("GITHUB_ACTIONS") != "true" or not durations:
        return []
    ranked = sorted(durations, key=lambda item: item[1], reverse=True)[:top]
    parts = [f"total {sum(s for _, s in durations):.0f}s over {len(durations)} suite(s)"]
    parts += [f"{seconds:.0f}s {relative}" for relative, seconds in ranked]
    return ["::notice title=suite time::" + "; ".join(parts)]


def format_failed_annotation(failed: list[str], environ) -> list[str]:
    """One GitHub `::notice` line naming EVERY failed suite, only inside Actions.

    GitHub keeps 10 error annotations per step, so the workflow's repeated failure lines are cut without saying so. 2026-12-07: four
    suites were repaired from a list of ten lines, "one red left" was reported, and the next run showed three failures of a fifth suite.
    """
    if environ.get("GITHUB_ACTIONS") != "true" or not failed:
        return []
    names = sorted(set(failed))
    return [f"::notice title=failed suites::{len(names)} failed; " + "; ".join(names)]


FAILED_TEST_RE = re.compile(r"^(?:FAIL|ERROR): (\w+) \(([\w.]+)\)", re.MULTILINE)


def extract_failed_tests(output: str) -> list[str]:
    """`Class.method` of every failed or erroring unittest case in one suite's output."""
    names = []
    for method, where in FAILED_TEST_RE.findall(output):
        where = where.removeprefix("__main__.")
        names.append(where if where.endswith("." + method) else f"{where}.{method}")
    return names


def format_failed_tests_annotation(failed: list[tuple[str, str]], environ, limit: int = 100) -> list[str]:
    """One GitHub `::notice` line naming EVERY failed test, only inside Actions.

    The suite names alone do not say what to repair, and the workflow's `FAIL:` lines share GitHub's 10 error annotations with the
    assertion and TIME lines: runs 3679 and 3680 filled all ten with four test names.
    """
    if environ.get("GITHUB_ACTIONS") != "true" or not failed:
        return []
    names = list(dict.fromkeys(f"{Path(suite).name}::{test}" for suite, test in failed))
    head = f"{len(names)} failed" + (f", first {limit} named" if len(names) > limit else "")
    return ["::notice title=failed tests::" + "; ".join([head] + names[:limit])]


def print_timing_annotation(durations: list[tuple[str, float]]) -> None:
    """Printed LAST: the workflow shows only the tail of the log, and a command line it does not show is no annotation."""
    sys.stderr.flush()
    for line in format_timing_annotation(durations, os.environ):
        print(line, flush=True)


# Trees a regression suite may READ and must never WRITE. On 2026-09-10, during an
# unattended run, 54 tracked dossiers under disease-models/ were overwritten with the seven
# bytes "touched" while three suites were being exercised, and no suite, tool or transcript
# contained that literal. The runner had no way to say which suite did it, because it
# measured exit codes and nothing else. It now hashes every tracked file under these trees
# before the battery and after each suite; a suite that changes one is named in the output
# and fails the verdict on its own, whatever its exit code. Cost, measured 2026-11-24 (HE,
# ADV-220): about 1.0 s per suite, almost all of it `git hash-object` reading the content of
# about 14,900 files (398 MB) in the working tree; the file listing is 0.03 s. It reads content
# because the index blob does not move when the working tree is written. Over 272 calls that is
# about 283 s of a 94-minute run; see checkpoint_he_20261120/HE_MEASUREMENT_RUNNER_OVERHEAD_20261124.md.
GUARDED_TREES = ("disease-models", "governance", "roles", "framework/protocols",
                 "framework/instruction", "framework/state", "learning", "ledger")


def mtime_verdict(path: Path, started: float, finished: float) -> str:
    """Was the file written inside this suite's window, or by someone else outside it.

    The guard cannot tell a suite's write from a concurrent peer edit by content. It can by
    time, when the edit falls outside the suite's own run: an mtime before `started` or after
    `finished` exonerates the suite by arithmetic. Inside the window stays ambiguous and says
    so — the first false attribution, on 2026-09-11, was a peer's edit inside the window.
    """
    try:
        mtime = path.stat().st_mtime
    except OSError:
        return "mtime unavailable (deleted?)"
    clock = lambda t: time.strftime("%H:%M:%S", time.gmtime(t))  # noqa: E731
    window = f"suite ran {clock(started)}-{clock(finished)} UTC"
    if mtime < started - 1:
        return f"WRITTEN BEFORE THE SUITE at {clock(mtime)} - not this suite ({window})"
    if mtime > finished + 1:
        return f"WRITTEN AFTER THE SUITE at {clock(mtime)} - not this suite ({window})"
    return f"written INSIDE the window at {clock(mtime)} - this suite or a concurrent editor ({window})"


def path_is_declared(path: str, declared: list[str]) -> bool:
    """Did the caller warn that a CONCURRENT actor is writing this path?

    A declared write is excluded from the verdict and still printed, every time: the runner's
    whole value is that it names what changed, so an exemption that also silences the line would
    be the defect this guard exists for. Matched as an exact repo-relative path or as a glob, and
    a declaration that matches nothing is simply inert.

    🔴 The glob is matched COMPONENT BY COMPONENT, because bare `fnmatch` lets `*` cross `/`:
    `disease-models/wwox/*.md` would then also exempt `disease-models/wwox/a/b.md`, so a
    declaration naming one directory would silently cover a whole subtree. `**` is the only way to
    span directories and it has to be written. Caught by this guard's own suite while that suite
    was being written, which is the only reason it is not the shipped behaviour.
    """
    parts = path.split("/")
    for item in declared:
        if path == item:
            return True
        if "**" in item:
            head, _, tail = item.partition("**")
            if not path.startswith(head):
                continue
            leaf = tail.strip("/")
            if leaf and not fnmatch.fnmatch(parts[-1], leaf):
                continue
            return True
        pattern = item.split("/")
        if len(pattern) == len(parts) and all(
                fnmatch.fnmatch(part, glob) for part, glob in zip(parts, pattern)):
            return True
    return False


def tracked_state(trees: tuple[str, ...], root: Path = ROOT) -> dict[str, str]:
    """{path: blob-or-worktree hash} for every tracked file under the guarded trees.

    `git ls-files -s` reports the INDEX blob, which does not move when the working tree is
    written, so the working tree is hashed through `git hash-object --stdin-paths`: what a
    suite wrote is what a later commit would carry, and that is the thing to detect.
    """
    # Tracked files AND untracked creations: Mirror REV-EXPOST-20260911-001 F1(c) showed a new
    # file created under a guarded tree was invisible to a tracked-only state. `--others
    # --exclude-standard` lists what git would call untracked, honouring .gitignore, so files/
    # stays out and a suite that plants a dossier is caught.
    listing = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *trees],
        cwd=root, stdout=subprocess.PIPE, text=True, check=False).stdout
    paths = [p for p in listing.split("\0") if p]
    if not paths:
        return {}
    hashed = subprocess.run(
        ["git", "hash-object", "--stdin-paths"], cwd=root, input="\n".join(paths) + "\n",
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, check=False).stdout
    digests = hashed.split("\n")
    return {path: digest for path, digest in zip(paths, digests)}


# 🔴 THIS RUN HAS AN IDENTITY, AND IT SAYS SO — BECAUSE `pkill -f` DOES NOT HAVE ONE.
#
# Measured 2026-09-28: a session ran `pkill -f run_release_regressions.py` to stop its own stale
# battery. That pattern matches EVERY session's battery on a shared checkout, so it killed a peer's
# run mid-flight, and the peer saw a truncated output with no failing target — which is exactly the
# shape of a real failure, and exactly the shape of the environment explanation that hid four real
# failures this week. The killer had no way to name its own run, and the victim had no way to tell
# what happened.
#
# `framework/scripts/process_wait.py` already exists for precisely this — "process-name matching is
# not identity" is its opening line, and it reads `PID:START` from `--identity` or a pid file. So
# nothing new is built here: this prints the identity in that tool's own format, and `--pid-file`
# writes it where that tool reads it. The trap is named in the banner because the fix is behavioural
# and a banner is where a session looks.
def announce_identity(pid_file: str | None) -> str:
    """Print this run's `PID:START` identity, optionally writing it where `process_wait` reads it."""
    sys.path.insert(0, str(ROOT / "framework" / "scripts"))
    try:
        import process_wait  # noqa: PLC0415

        start = process_wait.start_ticks(os.getpid())
    except (ImportError, OSError):
        start = None
    identity = f"{os.getpid()}:{start}" if start is not None else str(os.getpid())
    print(f"BATTERY IDENTITY: {identity} — stop THIS run with `kill {os.getpid()}`, or wait on it "
          f"with `python3 framework/scripts/process_wait.py --identity {identity} --timeout <s>`. "
          f"NEVER `pkill -f run_release_regressions.py`: that pattern matches every session's "
          f"battery on this checkout, and on 2026-09-28 it killed a peer's run.")
    if pid_file:
        path = Path(pid_file)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(identity + "\n", encoding="utf-8")
        atexit.register(lambda: path.unlink(missing_ok=True))
    return identity


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the complete public-release regression inventory."
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="print the ordered test inventory without executing it",
    )
    parser.add_argument(
        "--only",
        action="append",
        metavar="RELATIVE_TEST_PATH",
        help="run only the named regression target; repeat for more than one",
    )
    parser.add_argument(
        "--expect-write",
        action="append",
        default=[],
        metavar="PATH_OR_GLOB",
        help="a path a CONCURRENT actor is known to be writing while this battery runs (a batch "
             "writing its own report, say). Declared writes are still printed, and are never "
             "silently exempt, but they do not fail the verdict. Repeatable.",
    )
    parser.add_argument(
        "--pid-file",
        metavar="PATH",
        help="write this run's `PID:START` identity here, in the format "
             "`framework/scripts/process_wait.py --pid-file` reads, and remove it at exit. "
             "Untracked paths only; the identity is printed either way.",
    )
    parser.add_argument(
        "--jobs", type=int, metavar="N",
        help="run suites on N workers (default 1, serial; LEGEND_REGRESSION_JOBS sets it where "
             "the command line cannot change). Suites in RUN_ALONE still run one at a time, "
             "after the others. A tracked write during the shared phase fails the run and is "
             "attributed only by a serial re-run.",
    )
    args = parser.parse_args()

    if args.list:
        print("\n".join(TESTS))
        return 0

    try:
        jobs = worker_count(args.jobs, os.environ)
    except ValueError as error:
        parser.error(str(error))

    announce_identity(args.pid_file)

    selected = tuple(args.only) if args.only else TESTS
    unknown = [relative for relative in selected if relative not in TESTS]
    if unknown:
        print("ERROR: --only target is not in the release inventory:", file=sys.stderr)
        for relative in unknown:
            print(f"- {relative}", file=sys.stderr)
        return 2

    missing = [relative for relative in selected if not (ROOT / relative).is_file()]
    if missing:
        print("ERROR: missing regression targets:", file=sys.stderr)
        for relative in missing:
            print(f"- {relative}", file=sys.stderr)
        return 2

    failures = []
    failed_tests: list[tuple[str, str]] = []
    skips: list[tuple[str, str]] = []
    writers: list[tuple[str, list[str]]] = []
    durations: list[tuple[str, float]] = []
    baseline = tracked_state(GUARDED_TREES)

    def check_writes(label: str, started: float, finished: float) -> None:
        nonlocal baseline
        after = tracked_state(GUARDED_TREES)
        if after == baseline:
            return
        changed = sorted(set(after.items()) ^ set(baseline.items()))
        paths = sorted({path for path, _ in changed})
        declared = [path for path in paths if path_is_declared(path, args.expect_write)]
        undeclared = [path for path in paths if path not in declared]
        verdicts = {path: mtime_verdict(ROOT / path, started, finished)
                    for path in undeclared}
        if undeclared:
            writers.append((label, undeclared, verdicts))
        print(f"TRACKED_FILES_WRITTEN_BY_SUITE {label}: {len(paths)} path(s)"
              + (f" ({len(declared)} declared with --expect-write)" if declared else ""),
              flush=True)
        for path in declared[:20]:
            print(f"  wrote {path}  DECLARED CONCURRENT WRITE — excluded from the verdict, "
                  f"printed anyway ({mtime_verdict(ROOT / path, started, finished)})",
                  flush=True)
        for path in undeclared[:20]:
            print(f"  wrote {path}  {verdicts[path]}", flush=True)
        baseline = after

    def account(relative: str, result, started: float, finished: float) -> None:
        sys.stdout.write(result.stdout)
        durations.append((relative, finished - started))
        print(f"TIME {relative}: {finished - started:.1f}s (exit {result.returncode})",
              flush=True)
        skips.extend((relative, reason) for reason in extract_skip_reasons(result.stdout))
        status = classify_suite(result.returncode, result.stdout)
        if status in ("ZERO_TESTS", "STARTUP_ERROR"):
            print(f"SUITE_STATUS {relative}: {status}", flush=True)
        if result.returncode or status == "ZERO_TESTS":
            failures.append((relative, result.returncode, status))
            failed_tests.extend((relative, name) for name in extract_failed_tests(result.stdout))

    one_by_one = list(selected)
    if jobs > 1:
        shared, one_by_one = plan_parallel(selected, RUN_ALONE)
        print(f"PARALLEL {len(shared)} suite(s) on {jobs} workers, then {len(one_by_one)} alone",
              flush=True)
        phase = time.time()
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            # A suite's block is printed whole when it ends, so two outputs never interleave.
            for done in as_completed([pool.submit(run_suite, name, subprocess.DEVNULL)
                                      for name in shared]):
                relative, result, started, finished = done.result()
                print(f"RUN {relative}", flush=True)
                account(relative, result, started, finished)
        print(f"PARALLEL PHASE: {time.time() - phase:.1f}s wall", flush=True)
        check_writes("(a suite of the parallel phase: re-run serially to name it)",
                     phase, time.time())
    for relative in one_by_one:
        print(f"RUN {relative}", flush=True)
        relative, result, started, finished = run_suite(relative)
        account(relative, result, started, finished)
        check_writes(relative, started, finished)

    for line in format_timing_summary(durations):
        print(line)
    sys.stdout.flush()
    if failures or writers:
        print("REGRESSION VERDICT: FAIL", file=sys.stderr)
        # 🔴 THE SUMMARY LINE MUST CARRY THE ATTRIBUTION, OR IT MISLEADS THE READER WHO ONLY
        # READS IT. Until 2026-09-28 this said "WROTE N tracked file(s)" whatever the mtime
        # verdict two hundred lines above had concluded, so a run during a concurrent batch
        # reported `test_batch_queue.py: WROTE 1 tracked file(s)` about the BATCH's own report.
        # Three actors each spent a re-run on that — twice in two days — and a FAIL that teaches
        # people to re-run instead of to read is worse than the write it was guarding against.
        # The entry still FAILS (fail closed: the guard exists because 54 dossiers were once
        # overwritten and nobody could say by what), but it now says what the runner does and
        # does not know, and how to settle it.
        for relative, paths, verdicts in writers:
            unattributed = [path for path in paths
                            if verdicts.get(path, "").startswith("written INSIDE")]
            if len(unattributed) == len(paths):
                print(f"- {relative}: UNATTRIBUTED WRITE of {len(paths)} tracked file(s) under a "
                      "guarded tree. Every one was written INSIDE this suite's window, and the "
                      "runner attributes by TIMESTAMP: it cannot tell this suite's write from a "
                      "concurrent actor's. Settle it by re-running on a quiescent tree, or, when "
                      "a concurrent batch owns the path, by naming it with --expect-write. "
                      "Do NOT exempt the suite.", file=sys.stderr)
            else:
                print(f"- {relative}: WROTE {len(paths)} tracked file(s) under a guarded tree "
                      f"({len(paths) - len(unattributed)} outside any other suite's window, so "
                      "attributed to this one)", file=sys.stderr)
            for path in paths[:20]:
                print(f"    {path}: {verdicts.get(path, 'no mtime verdict')}", file=sys.stderr)
        for relative, returncode, status in failures:
            print(f"- {relative}: exit {returncode} ({status})", file=sys.stderr)
        # 🔴 SKIPS ARE PRINTED ON THIS PATH TOO. Until 2026-09-18 they were printed only when
        # the battery passed, so a run with one failure reported nothing about the suites that
        # skipped every case they own — and "skipped, never passed" is a promise that depends
        # entirely on being said out loud. The failure is the headline; the skips are the rest
        # of what did not get verified, and a reader of a FAIL needs both.
        if skips:
            print(f"NOT VERIFIED IN THIS RUN ({len(skips)} skipped):", file=sys.stderr)
            for line in format_success_verdict(len(selected), skips)[1:]:
                print(line, file=sys.stderr)
        sys.stderr.flush()
        for line in (format_failed_annotation([f[0] for f in failures] + [w[0] for w in writers], os.environ)
                     + format_failed_tests_annotation(failed_tests, os.environ)):
            print(line, flush=True)
        print_timing_annotation(durations)
        return 1
    for line in format_success_verdict(len(selected), skips):
        print(line)
    print_timing_annotation(durations)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
