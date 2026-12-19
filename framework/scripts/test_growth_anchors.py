#!/usr/bin/env python3
"""Regression suite for the self-anchoring growth constraints.

The property under test is not "the tool runs". It is the one the growth principle demands:
**updating a constraint must cost at least as much as complying with it.** Every test below
tries to move an anchor *without* having done the corresponding work, and asserts that the
attempt is refused. A suite that only checked the happy path would pass against a recorder
that anchors anything it is told.
"""
from __future__ import annotations

import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
import growth_anchors as ga  # noqa: E402


MANIFEST = """# state

## 6.2 GROWTH ANCHORS

```yaml
growth_anchor_events: 0
growth_anchor_head: null
```

```yaml
registry_only_fulltext_declarations_baseline: 2
registry_only_fulltext_declaration_ids: ["PAPER 001", "PAPER 002"]
unread_premise_baseline: 2
unread_premise_measured_on: 2026-01-01
```
"""


class Harness:
    """A temp workspace whose measurement is injected, so tests are about policy not parsing."""

    def __init__(self, stack: TemporaryDirectory):
        self.root = Path(stack.name)
        (self.root / "framework/state").mkdir(parents=True)
        (self.root / ga.MANIFEST_REL).write_text(MANIFEST, encoding="utf-8")
        self.live = {
            "structural": {"claims": 10, "papers": 20, "corpus": 30, "literature": 40},
            "registry_only_fulltext": ["PAPER 001", "PAPER 002"],
            "unread_premises": ["111", "222"],
            # Well under the trigger, so the existing policy tests stay about the policy
            # they were written for. The scale tests raise these deliberately.
            "registry_bytes": {"claims": 1_000, "literature": 2_000, "papers": 3_000},
            # Well under every budget, so the existing policy tests stay about the policy
            # they were written for. The scale tests raise one axis deliberately.
            "surface_cost": {
                name: {"bytes": 1_000.0, "records": 10.0,
                       "record_access_seconds": 0.001, "record_rewrite_seconds": 0.001}
                for name in ("claims", "literature", "papers", "discovery")},
        }
        # Every ratchet the module declares must be present in an injected measurement, or
        # `evaluate` raises instead of judging. Derived from `RATCHET_KEYS` rather than listed,
        # so the next ratchet added does not break ten unrelated policy tests and tempt whoever
        # adds it to make `evaluate` tolerant of a missing key — which would turn a broken
        # measurement into a clean bill of health, the one reading this module must never give.
        for key, _label in ga.RATCHET_KEYS:
            self.live.setdefault(key, [])
        self._original = ga.measure_all
        ga.measure_all = lambda root, disease: json.loads(json.dumps(self.live))

    def restore(self):
        ga.measure_all = self._original

    def run(self, *argv) -> int:
        return ga.main(["--root", str(self.root), *argv])

    def manifest(self) -> str:
        return (self.root / ga.MANIFEST_REL).read_text(encoding="utf-8")

    def events(self) -> list[dict]:
        return ga.load_ledger(self.root / ga.LEDGER_REL)


class GrowthAnchorTests(unittest.TestCase):
    def setUp(self) -> None:
        self._stack = TemporaryDirectory()
        self.h = Harness(self._stack)
        self.assertEqual(0, self.h.run("record", "--bootstrap", "--batch", "B0"))

    def tearDown(self) -> None:
        self.h.restore()
        self._stack.cleanup()

    # ---------------------------------------------------------------- the central property

    def test_declared_delta_that_does_not_match_the_registries_is_refused(self) -> None:
        """The whole design in one test: you cannot anchor a number you did not earn."""
        self.h.live["structural"]["claims"] = 14          # four claims really were added
        self.assertEqual(1, self.h.run("record", "--batch", "B1", "--claims", "+3"))
        self.assertEqual(1, len(self.h.events()), "a refused record must not append")

    def test_declared_delta_that_matches_is_recorded_and_reanchored(self) -> None:
        self.h.live["structural"]["claims"] = 14
        self.assertEqual(0, self.h.run("record", "--batch", "B1", "--claims", "+4"))
        self.assertEqual(2, len(self.h.events()))
        self.assertEqual(0, self.h.run("check"))

    def test_record_without_any_declaration_is_refused(self) -> None:
        """Silence must not anchor. A recorder that accepts nothing anchors anything."""
        self.h.live["structural"]["claims"] = 14
        self.assertEqual(2, self.h.run("record", "--batch", "B1"))
        self.assertEqual(1, len(self.h.events()))

    def test_record_without_batch_is_refused(self) -> None:
        self.h.live["structural"]["claims"] = 14
        self.assertEqual(2, self.h.run("record", "--claims", "+4"))
        self.assertEqual(1, len(self.h.events()))

    def test_undeclared_growth_blocks_check(self) -> None:
        self.h.live["structural"]["papers"] = 21
        self.assertEqual(1, self.h.run("check"))

    def test_undeclared_shrinkage_also_blocks(self) -> None:
        """Records disappearing is at least as alarming as records appearing."""
        self.h.live["structural"]["papers"] = 19
        self.assertEqual(1, self.h.run("check"))

    # ---------------------------------------------------------------- ratchets

    def test_new_unread_premise_is_a_violation(self) -> None:
        self.h.live["unread_premises"] = ["111", "222", "333"]
        self.assertEqual(1, self.h.run("check"))

    def test_the_violation_names_the_citing_file_and_keeps_its_token(self) -> None:
        """The ratchet stores identifiers only; the message must still say where each is cited."""
        meta = self.h.root / "disease-models/wwox/meta"
        meta.mkdir(parents=True)
        (meta / "meta_x_current.md").write_text("The axis holds (PMID 30290271).\n", encoding="utf-8")
        self.h.live["unread_premises"] = ["111", "222", "30290271"]
        violations, _improvements, _live = ga.evaluate(self.h.root, "wwox")
        line = [v for v in violations if v.startswith("RATCHET_VIOLATION: 1 new unread premises")]
        self.assertEqual(1, len(line), violations)
        self.assertIn("30290271 (cited in meta_x_current.md)", line[0])
        self.assertIn("a partial_fulltext_read or abstract_only receipt does not", line[0])
        self.assertTrue(line[0].endswith("does not."), line[0])

    def test_an_identifier_with_no_file_is_still_named_and_other_ratchets_are_unchanged(self) -> None:
        self.h.live["unread_premises"] = ["111", "222", "999"]
        self.h.live["registry_only_fulltext"] = ["PAPER 001", "PAPER 002", "PAPER 003"]
        violations, _i, _l = ga.evaluate(self.h.root, "wwox")
        mine = [v for v in violations if "unread premises" in v][0]
        self.assertTrue(mine.startswith("RATCHET_VIOLATION: 1 new unread premises (999). This ratchet may only fall."), mine)
        other = [v for v in violations if "registry" in v.lower() and "RATCHET_VIOLATION" in v][0]
        self.assertTrue(other.endswith("This ratchet may only fall."), other)

    def test_new_registry_only_declaration_is_a_violation(self) -> None:
        self.h.live["registry_only_fulltext"] = ["PAPER 001", "PAPER 002", "PAPER 003"]
        self.assertEqual(1, self.h.run("check"))

    def test_ratchet_swap_at_equal_count_is_still_a_violation(self) -> None:
        """Identity, not cardinality: trading one grandfathered ID for a new one is not free."""
        self.h.live["registry_only_fulltext"] = ["PAPER 001", "PAPER 099"]
        self.assertEqual(1, self.h.run("check"))

    def test_fallen_ratchet_is_reported_then_tightened_without_a_typed_number(self) -> None:
        self.h.live["unread_premises"] = ["111"]
        self.assertEqual(0, self.h.run("check"), "an improvement is not a failure")
        self.assertEqual(0, self.h.run("tighten", "--batch", "B1"))
        self.assertIn("unread_premise_baseline: 1", self.h.manifest())
        self.h.live["unread_premises"] = ["111", "222"]
        self.assertEqual(1, self.h.run("check"), "the ratchet must not be re-loosenable")

    def test_tighten_refuses_to_paper_over_a_violation(self) -> None:
        self.h.live["unread_premises"] = ["111", "999"]
        self.assertEqual(1, self.h.run("tighten", "--batch", "B1"))
        self.assertEqual(1, len(self.h.events()))

    def test_structural_record_cannot_launder_a_worsening_ratchet(self) -> None:
        """A batch must not smuggle a ratchet regression through an honest counts record."""
        self.h.live["structural"]["claims"] = 11
        self.h.live["unread_premises"] = ["111", "222", "333"]
        self.assertEqual(1, self.h.run("record", "--batch", "B1", "--claims", "+1"))
        self.assertEqual(1, len(self.h.events()))

    def test_there_is_no_command_that_loosens_a_ratchet(self) -> None:
        self.assertNotIn("loosen", ga.COMMANDS)
        self.assertNotIn("reset", ga.COMMANDS)

    # ---------------------------------------------------------------- ledger integrity

    def test_tampered_event_breaks_the_chain(self) -> None:
        path = self.h.root / ga.LEDGER_REL
        events = self.h.events()
        events[0]["anchors"]["structural"]["claims"] = 999
        path.write_text("\n".join(ga.canonical_line(e) for e in events) + "\n",
                        encoding="utf-8")
        self.h.live["structural"]["claims"] = 999
        self.assertEqual(1, self.h.run("check"),
                         "editing history to match a lie must not produce a pass")

    def test_truncated_tail_is_caught_by_the_manifest_anchor(self) -> None:
        self.h.live["structural"]["claims"] = 11
        self.assertEqual(0, self.h.run("record", "--batch", "B1", "--claims", "+1"))
        path = self.h.root / ga.LEDGER_REL
        lines = path.read_text(encoding="utf-8").splitlines()
        path.write_text("\n".join(lines[:-1]) + "\n", encoding="utf-8")
        self.assertEqual(1, self.h.run("verify"))

    def test_verify_passes_on_an_intact_ledger(self) -> None:
        self.assertEqual(0, self.h.run("verify"))

    def test_append_refuses_on_a_broken_chain(self) -> None:
        path = self.h.root / ga.LEDGER_REL
        events = self.h.events()
        events[0][ga.CHAIN_FIELD] = "deadbeef"
        path.write_text(ga.canonical_line(events[0]) + "\n", encoding="utf-8")
        self.h.live["structural"]["claims"] = 11
        # The property is "refused and nothing appended", not a particular exit code:
        # asserting the number would make the test brittle about something it does not govern.
        self.assertNotEqual(0, self.h.run("record", "--batch", "B1", "--claims", "+1"))
        self.assertEqual(1, len(self.h.events()))

    def test_double_bootstrap_is_refused(self) -> None:
        self.assertEqual(2, self.h.run("record", "--bootstrap", "--batch", "B1"))


class ScaleTriggerTests(unittest.TestCase):
    """The third policy: nothing is wrong, something is due.

    A registry can be perfectly anchored and still have outgrown the shape it is. These
    tests are about the one property that makes such a signal survive: it must not be
    silenceable more cheaply than it is satisfiable.

    Since the Orchestrator's decision of 2026-10-20 the trigger is founded on MEASURED COST,
    not on bytes: a file may be arbitrarily large and say nothing, and a surface that has
    become slow to read or rewrite says something whatever its size.
    """

    def setUp(self) -> None:
        self._stack = TemporaryDirectory()
        self.h = Harness(self._stack)
        self.assertEqual(0, self.h.run("record", "--bootstrap", "--batch", "B0"))

    def tearDown(self) -> None:
        self.h.restore()
        self._stack.cleanup()

    AXIS = "record_access_seconds"

    def over(self, seconds: float | None = None, surface: str = "literature") -> None:
        budget = ga.SCALE_COST_BUDGETS[self.AXIS][0]
        self.h.live["surface_cost"][surface][self.AXIS] = seconds or (budget * 2)

    def grow(self, claims: int = 2) -> int:
        self.h.live["structural"]["claims"] += claims
        return self.h.run("record", "--batch", "B1", "--claims", f"+{claims}")

    def test_a_surface_under_every_budget_says_nothing(self) -> None:
        self.assertEqual([], ga.scale_triggers(self.h.live, {}))

    def test_size_alone_never_fires_the_trigger(self) -> None:
        """The whole point of the 2026-10-20 decision: bytes are not a harm.

        A registry a hundred times today's largest, read and rewritten as fast as ever, is
        not a scale question — and the byte trigger it replaced would have fired on it twice.
        """
        for surface in self.h.live["surface_cost"].values():
            surface["bytes"] = 150_000_000.0
            surface["records"] = 200_000.0
        self.assertEqual([], ga.scale_triggers(self.h.live, {}))
        self.assertEqual(0, self.h.run("check"))
        self.assertEqual(0, self.grow(), "a batch is not blocked by size")

    def test_a_cost_breach_fires_and_names_the_measured_value_and_its_budget(self) -> None:
        self.over(seconds=0.9)
        triggers = ga.scale_triggers(self.h.live, {})
        self.assertEqual(1, len(triggers))
        self.assertIn("literature", triggers[0])
        self.assertIn("0.900 s", triggers[0])
        budget = ga.SCALE_COST_BUDGETS[self.AXIS][0]
        self.assertIn(f"{budget:.3f} s budget", triggers[0])

    def test_the_discovery_ledger_is_watched_and_can_fire_on_its_own(self) -> None:
        """It had no scale anchor at all until 2026-10-20, at 798 KB and growing every wave."""
        self.assertIn("discovery", ga.SCALE_SURFACES)
        self.over(surface="discovery")
        triggers = ga.scale_triggers(self.h.live, {})
        self.assertEqual(1, len(triggers))
        self.assertIn("discovery", triggers[0])

    def test_the_real_discovery_ledger_is_measured_in_this_checkout(self) -> None:
        """A watched surface the measurement cannot see would be watched in name only."""
        root = Path(__file__).resolve().parents[2]
        if not (root / ga.SCALE_SURFACES["discovery"].format(disease="wwox")).is_file():
            self.skipTest("discovery ledger absent from this checkout")
        costs = ga.measure_surface_cost(root, "wwox")
        self.assertFalse(costs["discovery"].get("absent"))
        self.assertGreater(costs["discovery"]["records"], 0)
        self.assertIn("discovery", ga.render_surface_cost(costs))

    def test_an_absent_surface_is_reported_absent_and_never_counted_clean(self) -> None:
        with TemporaryDirectory() as empty:
            costs = ga.measure_surface_cost(Path(empty), "wwox")
        self.assertTrue(all(row.get("absent") for row in costs.values()))
        self.assertIn("ABSENT", ga.render_surface_cost(costs))
        self.assertEqual([], ga.scale_triggers({"surface_cost": costs}, {}))

    def test_the_measured_value_is_printed_even_when_nothing_fires(self) -> None:
        """A threshold whose measurement is invisible is a number nobody can judge."""
        import contextlib
        import io
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            self.h.run("check")
        printed = buffer.getvalue()
        self.assertIn("scale: papers", printed)
        self.assertIn("/0.25s", printed)

    def test_crossing_the_trigger_is_reported_but_does_not_fail_check(self) -> None:
        """It must not block a suite: an architectural question is not a broken anchor."""
        self.over()
        self.assertEqual(0, self.h.run("check"))
        self.assertTrue(ga.scale_triggers(self.h.live, {}))

    def test_a_batch_may_not_anchor_further_growth_while_the_decision_is_outstanding(self):
        """Where it bites, and the reason it is not merely advisory."""
        self.over()
        self.assertEqual(1, self.grow())

    def test_acknowledging_without_reasoning_is_refused(self) -> None:
        self.over()
        self.assertEqual(2, self.h.run("acknowledge-scale", "--batch", "B1"))

    def test_acknowledging_unblocks_the_batch_and_quiets_the_report(self) -> None:
        self.over()
        self.assertEqual(0, self.h.run("acknowledge-scale", "--batch", "B1", "--note",
                                       "deferred: sharding blocked on the wikilink resolver"))
        self.assertEqual([], ga.scale_triggers(self.h.live, ga.tail_state(self.h.events())))
        self.assertEqual(0, self.grow())

    def test_an_acknowledgement_expires_once_the_cost_grows_past_the_margin(self) -> None:
        """Without this, `deferred` becomes permanent and the trigger is decoration."""
        self.over()
        self.h.run("acknowledge-scale", "--batch", "B1", "--note", "deferred once")
        state = ga.tail_state(self.h.events())
        acknowledged = self.h.live["surface_cost"]["literature"][self.AXIS]
        self.h.live["surface_cost"]["literature"][self.AXIS] = (
            acknowledged * (1 + ga.SCALE_ACK_MARGIN) * 1.01)
        triggers = ga.scale_triggers(self.h.live, state)
        self.assertTrue(triggers)
        self.assertIn("expired", triggers[0])
        self.assertEqual(1, self.grow(), "an expired deferral must block again")

    def test_a_third_deferral_by_an_agent_is_refused_and_blocks_nothing_else(self) -> None:
        """Never auto-renewed (Mirror A7, 2026-10-20): the report stays, the silence does not."""
        for round_number in range(ga.SCALE_ACK_AGENT_RENEWALS):
            self.over(seconds=0.3 * (round_number + 1))
            self.assertEqual(0, self.h.run("acknowledge-scale", "--batch", "B1", "--note",
                                           f"deferral {round_number + 1}"))
        self.over(seconds=5.0)
        self.assertEqual(2, self.h.run("acknowledge-scale", "--batch", "B1", "--note", "again"))
        self.assertTrue(ga.scale_triggers(self.h.live, ga.tail_state(self.h.events())),
                        "the refusal must leave the report standing")
        self.assertEqual(0, self.h.run("acknowledge-scale", "--batch", "B1", "--note", "again",
                                       "--operator-decision", "operator said defer, 2026-10-20"))
        self.assertEqual([], ga.scale_triggers(self.h.live, ga.tail_state(self.h.events())))

    def test_a_surface_cannot_be_acknowledged_before_it_crosses_a_budget(self) -> None:
        """A pre-emptive acknowledgement would be silence bought before the question."""
        self.assertEqual(0, self.h.run("acknowledge-scale", "--batch", "B1", "--note", "early"))
        self.assertEqual({}, (ga.tail_state(self.h.events()) or {}).get("scale_cost_ack", {}))

    def test_acknowledgement_survives_a_later_ordinary_batch(self) -> None:
        """A `record` event must not drop the acknowledgement it did not touch."""
        self.over()
        self.h.run("acknowledge-scale", "--batch", "B1", "--note", "deferred")
        self.assertEqual(0, self.grow())
        state = ga.tail_state(self.h.events())
        self.assertIn("literature", state.get("scale_cost_ack", {}))


class MeasurementIsSingleSourced(unittest.TestCase):
    """The counting patterns must stay one definition, because two definitions drift."""

    def test_literature_pattern_matches_non_numeric_identifiers(self) -> None:
        found = ga.HEADINGS["literature"].findall("## LIT-0001\n## LIT-EX-002\n")
        self.assertEqual(["LIT-0001", "LIT-EX-002"], found,
                         "a first draft missed the LIT-EX records and would have "
                         "re-anchored the count six lower than the check it replaced")

    def test_corpus_pattern_matches_both_placeholder_spellings(self) -> None:
        found = ga.HEADINGS["corpus"].findall("## CORPUS P295\n## CORPUS-STUB-119\n")
        self.assertEqual(["CORPUS P295", "CORPUS-STUB-119"], found)

    def test_headings_do_not_match_prose_mentioning_a_record(self) -> None:
        for pattern in ga.HEADINGS.values():
            self.assertEqual([], pattern.findall("see ## CLAIM 005 in passing\n"))


class PanelRelationRatchetBites(unittest.TestCase):
    """The coverage half of `panel_text_relation`, and the property that makes it a ratchet."""

    def setUp(self) -> None:
        self.stack = TemporaryDirectory()
        self.harness = Harness(self.stack)
        self.addCleanup(self.stack.cleanup)
        self.addCleanup(self.harness.restore)

    def test_it_is_declared_as_a_ratchet_and_not_reimplemented(self) -> None:
        """PATTERN_ALREADY_SOLVED_GATE: one definition, used by every site that ratchets."""
        self.assertIn("panel_relation_legacy", dict(ga.RATCHET_KEYS))

    def test_a_first_measurement_is_an_introduction_not_a_violation(self) -> None:
        """A ratchet that cannot be introduced is a ratchet nobody adds.

        `tighten` refuses on a violation, `record` refuses when a ratchet grew, `--bootstrap`
        refuses once any anchor exists — so before this distinction existed there was no path
        from "new measurement" to "anchored baseline" at all.
        """
        # Anchor a ledger that predates the ratchet — the key is absent from the measurement,
        # so `record --bootstrap` cannot write it into history. That is the real situation:
        # ten events already on the chain, none of which knows this key exists.
        del self.harness.live["panel_relation_legacy"]
        self.assertEqual(0, self.harness.run("record", "--bootstrap", "--batch", "B0"))
        self.assertNotIn("panel_relation_legacy", self.harness.events()[-1]["anchors"],
                         "fixture is not reproducing a pre-ratchet ledger")

        self.harness.live["panel_relation_legacy"] = ["PMID1", "PMID2"]
        violations, improvements, _ = ga.evaluate(self.harness.root, "wwox")
        self.assertEqual([], [item for item in violations if "panel_relation" in item])
        self.assertTrue(any("RATCHET_INTRODUCED" in item for item in improvements))
        # And the way out is the ordinary one, with no command that can also lower a baseline.
        self.assertEqual(0, self.harness.run("tighten", "--batch", "B1"))
        self.assertEqual(["PMID1", "PMID2"],
                         self.harness.events()[-1]["anchors"]["panel_relation_legacy"])

    def test_a_manifest_that_omits_the_field_after_the_baseline_is_a_violation(self) -> None:
        """This is 'the validator refuses new work without it', expressed as coverage."""
        self.harness.live["panel_relation_legacy"] = ["PMID1"]
        self.assertEqual(0, self.harness.run("record", "--bootstrap", "--batch", "B0"))
        self.harness.live["panel_relation_legacy"] = ["PMID1", "PMID_NEW"]
        violations, _, _ = ga.evaluate(self.harness.root, "wwox")
        self.assertTrue(any("RATCHET_VIOLATION" in item and "PMID_NEW" in item
                            for item in violations))

    def test_a_swap_at_equal_count_is_still_a_violation(self) -> None:
        """The count is not the constraint. A number would have said 'unchanged'."""
        self.harness.live["panel_relation_legacy"] = ["PMID1"]
        self.assertEqual(0, self.harness.run("record", "--bootstrap", "--batch", "B0"))
        self.harness.live["panel_relation_legacy"] = ["PMID_OTHER"]
        violations, _, _ = ga.evaluate(self.harness.root, "wwox")
        self.assertTrue(any("RATCHET_VIOLATION" in item for item in violations))

    def test_lowering_the_baseline_by_hand_does_not_lower_the_ratchet(self) -> None:
        """🔴 The constraint that holds the whole thing up.

        Updating a baseline must cost at least as much as complying with it. Editing the
        manifest — the gesture that has already happened here once, diligent comment and all —
        must not move the constraint, because the constraint lives in the hash-chained ledger
        and the manifest is only its readout. If this test ever passes trivially, the ratchet
        has become a number again.
        """
        self.harness.live["panel_relation_legacy"] = ["PMID1", "PMID2"]
        self.assertEqual(0, self.harness.run("record", "--bootstrap", "--batch", "B0"))
        manifest_path = self.harness.root / ga.MANIFEST_REL
        manifest_path.write_text(
            manifest_path.read_text(encoding="utf-8")
            .replace("panel_relation_legacy_baseline: 2", "panel_relation_legacy_baseline: 99")
            .replace('panel_relation_legacy_ids: ["PMID1", "PMID2"]',
                     'panel_relation_legacy_ids: []'),
            encoding="utf-8")
        self.harness.live["panel_relation_legacy"] = ["PMID1", "PMID2", "PMID3"]
        violations, _, _ = ga.evaluate(self.harness.root, "wwox")
        self.assertTrue(any("RATCHET_VIOLATION" in item and "PMID3" in item
                            for item in violations),
                        "a hand-edited manifest moved the constraint; the ledger is the anchor")

    def test_the_measurement_reads_manifests_and_one_bare_locator_is_enough(self) -> None:
        """Membership is per manifest: nineteen classified and one bare is one bare."""
        root = self.harness.root
        directory = root / "disease-models/wwox/research/deepdive_manifests"
        directory.mkdir(parents=True)
        def write(name, relations):
            (directory / name).write_text(json.dumps({
                "verbatim_locators": {"entries": [
                    {"panel_text_relation": rel} if rel else {} for rel in relations]}}),
                encoding="utf-8")
        write("PMID111.json", ["text_only", "panel_only"])
        write("PMID222.json", ["text_only", None])
        write("PMID333.json", [])
        self.assertEqual(["PMID222"], ga.measure_panel_relation_legacy(root, "wwox"))

    def test_an_unreadable_manifest_counts_as_unknown_not_as_clean(self) -> None:
        root = self.harness.root
        directory = root / "disease-models/wwox/research/deepdive_manifests"
        directory.mkdir(parents=True)
        (directory / "PMID444.json").write_text("{ truncated", encoding="utf-8")
        self.assertEqual(["PMID444"], ga.measure_panel_relation_legacy(root, "wwox"))


class CandidateBacklogIsDerivedNotDeclared(unittest.TestCase):
    """Read-and-not-promoted, measured the only way it can be measured without a new field."""

    def setUp(self) -> None:
        self.stack = TemporaryDirectory()
        self.root = Path(self.stack.name)
        self.addCleanup(self.stack.cleanup)
        (self.root / "framework/state").mkdir(parents=True)
        (self.root / "staging").mkdir()

    def _manifest(self, scope: str) -> None:
        (self.root / ga.MANIFEST_REL).write_text(
            f'batch_20260810_001_scope: "{scope}"\n', encoding="utf-8")

    def _candidate(self, name: str, body: str = "") -> None:
        (self.root / "staging" / name).write_text(body or "# candidate\n", encoding="utf-8")

    def test_a_candidate_named_in_a_scope_is_consumed(self) -> None:
        self._manifest("PROPAGATED 1: CC-20260806-19936220 landed.")
        self._candidate("commit_candidate_20260806_19936220.md")
        self.assertEqual([], ga.measure_candidate_backlog(self.root, "wwox"))

    def test_a_candidate_named_only_in_the_state_history_is_consumed(self) -> None:
        """Earlier batch scopes live in the manifest's cold half; the backlog must read it."""
        self._manifest("PROPAGATED 0.")
        (self.root / ga.HISTORY_REL).write_text(
            'batch_20260806_001_scope: "PROPAGATED 1: CC-20260806-19936220 landed."\n',
            encoding="utf-8")
        self._candidate("commit_candidate_20260806_19936220.md")
        self.assertEqual([], ga.measure_candidate_backlog(self.root, "wwox"))

    def test_a_candidate_named_nowhere_is_pending(self) -> None:
        self._manifest("PROPAGATED 0.")
        self._candidate("commit_candidate_20260806_19936220.md")
        self.assertEqual(["CC-20260806-19936220"],
                         ga.measure_candidate_backlog(self.root, "wwox"))

    def test_two_punctuations_of_one_identifier_meet(self) -> None:
        """`CC-2026-07-05-001` and `CC-20260705-001` are the same candidate.

        Comparing raw strings would report every candidate as pending — a number always wrong
        in the alarming direction, which trains people to ignore it.
        """
        self._manifest("PROPAGATED 1: CC-2026-07-05-001 landed.")
        self._candidate("commit_candidate_20260705_001.md")
        self.assertEqual([], ga.measure_candidate_backlog(self.root, "wwox"))

    def test_a_compressed_range_names_exactly_one_candidate(self) -> None:
        """🔴 The live corpus produced this on the counter's first run.

        `CC-20260726-001/002/003` reads fine to a person and names one candidate to a machine,
        so 002 and 003 read as pending forever. The counter is right and the record was
        unreadable; the manifest note has been expanded rather than the matcher loosened,
        because a matcher that guessed at ranges would eventually guess wrong in the quiet
        direction — reporting work as done that nobody did.
        """
        self._manifest("PROPAGATED 3: CC-20260726-001/002/003 landed.")
        for suffix in ("001", "002", "003"):
            self._candidate(f"commit_candidate_20260726_{suffix}.md")
        self.assertEqual(["CC-20260726-002", "CC-20260726-003"],
                         ga.measure_candidate_backlog(self.root, "wwox"))

    def test_the_declared_identifier_wins_over_the_file_name(self) -> None:
        """The file name is a convention; the ID is what a batch scope will name."""
        self._manifest("PROPAGATED 1: CC-20260810-CLAIM004-REVIEW landed.")
        self._candidate("commit_candidate_something_else.md",
                        "**Candidate ID:** CC-20260810-CLAIM004-REVIEW\n")
        self.assertEqual([], ga.measure_candidate_backlog(self.root, "wwox"))

    def test_a_non_candidate_markdown_file_is_not_counted(self) -> None:
        self._manifest("PROPAGATED 0.")
        self._candidate("batch_inferential_sweep_20260726.md")
        self.assertEqual([], ga.measure_candidate_backlog(self.root, "wwox"))

    def test_an_absent_staging_directory_is_not_a_backlog_of_zero_by_accident(self) -> None:
        """`staging/` is gitignored, so worktrees do not have it — the surface-census case.

        The honest reading of an absent directory is 'not visible from here', and the honest
        behaviour is to contribute nothing without failing. What this test pins is that the
        absence is not an exception: a check that raised here would be red in every worktree.
        """
        self._manifest("PROPAGATED 0.")
        (self.root / "staging").rmdir()
        self.assertEqual([], ga.measure_candidate_backlog(self.root, "wwox"))

    def test_the_trigger_fires_at_five_and_not_at_four(self) -> None:
        four = {"candidate_backlog": [f"CC-{n}" for n in range(4)]}
        five = {"candidate_backlog": [f"CC-{n}" for n in range(5)]}
        self.assertEqual([], ga.candidate_backlog_trigger(four))
        self.assertTrue(ga.candidate_backlog_trigger(five)[0].startswith("CANDIDATE_BACKLOG"))

    def test_the_trigger_names_the_candidates_not_only_the_count(self) -> None:
        """A number says something is due; the names say what. The next batch needs both."""
        live = {"candidate_backlog": [f"CC-2026081{n}-001" for n in range(5)]}
        line = ga.candidate_backlog_trigger(live)[0]
        for identifier in live["candidate_backlog"]:
            self.assertIn(identifier, line)

    def test_it_is_a_trigger_and_not_a_ratchet(self) -> None:
        """A ratchet would make accumulating candidates an offence, and it is not one.

        Between batches the backlog is supposed to grow: the system reads faster than it
        propagates. What must not happen is that it grows silently.
        """
        self.assertNotIn("candidate_backlog", dict(ga.RATCHET_KEYS))


class CandidateQueueDiscoveryAndDisposition(unittest.TestCase):
    """The queue directory the backlog names, with the names and records it actually holds.

    Added 2026-09-13 (`ORCH-GROWTH-ANCHORS-CC-DISCOVERY-20260913`). `candidate_directories`
    has always listed `research/commit_candidates/`, but the discovery filter accepted only
    the historical `commit_candidate_*` stem, and every file in that directory is `CC-*`: the
    live queue of 27 pending candidates measured as an empty backlog. And once `CC-*` files
    are seen, "named in a batch scope" is not the same as "consumed": since BATCH_20260909_001
    the integrator names DEFERRED candidates in the scope and appends a `## BATCH DISPOSITION`
    block to the candidate itself, and the protocol keeps a deferred candidate in the queue.

    Every expectation here is a literal written from the protocol, not computed by the parser.
    Discovery, classification and disposition are asserted separately.
    """

    def setUp(self) -> None:
        self.stack = TemporaryDirectory()
        self.root = Path(self.stack.name)
        self.addCleanup(self.stack.cleanup)
        (self.root / "framework/state").mkdir(parents=True)
        (self.root / "staging").mkdir()
        self.queue = self.root / "disease-models/wwox/research/commit_candidates"
        self.queue.mkdir(parents=True)
        self.scope("PROPAGATED 0.")

    def scope(self, text: str) -> None:
        (self.root / ga.MANIFEST_REL).write_text(
            f'batch_20260913_001_scope: "{text}"\n', encoding="utf-8")

    def put(self, directory: Path, name: str, body: str = "# candidate\n") -> None:
        (directory / name).write_text(body, encoding="utf-8")

    def backlog(self) -> list[str]:
        return ga.measure_candidate_backlog(self.root, "wwox")

    # -- discovery ---------------------------------------------------------------------
    def test_a_cc_named_candidate_in_the_queue_directory_is_discovered(self) -> None:
        """The defect: on the pre-repair code this returns an empty list."""
        self.put(self.queue, "CC-20260826-CLAIM002-01.md")
        self.assertEqual(["CC-20260826-CLAIM002-01"], self.backlog())

    def test_the_historical_name_is_still_discovered_in_both_directories(self) -> None:
        self.put(self.root / "staging", "commit_candidate_20260806_19936220.md")
        self.put(self.queue, "commit_candidate_20260810_42422765_S8.md")
        self.assertEqual(["CC-20260806-19936220", "CC-20260810-42422765-S8"], self.backlog())

    def test_a_foreign_file_in_the_queue_directory_is_not_a_candidate(self) -> None:
        self.put(self.queue, "PROPOSAL-20260826-LOCATOR-TO-CLAIM-PROPAGATION.md")
        self.put(self.queue, "README.md")
        self.assertEqual([], self.backlog())

    def test_one_candidate_recognised_by_both_rules_is_listed_once(self) -> None:
        """Two spellings of one identifier, one per directory and one per naming rule."""
        self.put(self.root / "staging", "commit_candidate_20260705_001.md")
        self.put(self.queue, "CC-2026-07-05-001.md")
        self.assertEqual(1, len(self.backlog()))

    # -- disposition -------------------------------------------------------------------
    def test_a_real_disposition_heading_that_closes_consumes_the_candidate(self) -> None:
        self.put(self.queue, "CC-20260825-GRAPH-MATERIALIZATION-01.md",
                 "# c\n\n## BATCH DISPOSITION — appended by the integrator, append-only\n\n"
                 "**Status:** **PROPAGATED** — `BATCH_20260913_001`.\n")
        self.assertEqual([], self.backlog())

    def test_the_same_words_quoted_in_prose_are_not_a_disposition(self) -> None:
        self.put(self.queue, "CC-20260913-29724996-03.md",
                 "# c\n\n2. This file — `## BATCH DISPOSITION` appended by the integrator.\n")
        self.assertEqual(["CC-20260913-29724996-03"], self.backlog())

    def test_a_header_status_naming_a_batch_as_committed_consumes_the_candidate(self) -> None:
        self.put(self.queue, "CC-20260810-21318118-01.md",
                 "# c\n**Status:** committed — `BATCH_20260815_001`\n")
        self.assertEqual([], self.backlog())

    def test_a_deferred_candidate_named_in_a_scope_stays_pending(self) -> None:
        """Named in a scope is not consumed: the protocol keeps a deferred candidate queued."""
        self.scope("DEFERRED 1: CC-20260909-25331887-01 stays in the queue.")
        self.put(self.queue, "CC-20260909-25331887-01.md",
                 "# c\n\n## BATCH DISPOSITION — appended by the integrator, append-only\n\n"
                 "**Status:** 🔴 **DEFERRED** — not integrated by `BATCH_20260909_001`.\n")
        self.assertEqual(["CC-20260909-25331887-01"], self.backlog())

    def test_a_candidate_applied_only_in_part_stays_pending(self) -> None:
        self.put(self.queue, "CC-20260826-PROVENANCE-01.md",
                 "# c\n\n## BATCH DISPOSITION — appended by the integrator, append-only\n\n"
                 "**Status:** **PROPAGATED IN PART** — `BATCH_20260913_001`.\n")
        self.assertEqual(["CC-20260826-PROVENANCE-01"], self.backlog())

    def test_the_last_disposition_heading_is_the_one_that_counts(self) -> None:
        self.put(self.queue, "CC-20260825-CLAIM016-DRIFT-01.md",
                 "# c\n\n## BATCH DISPOSITION — appended by the integrator, append-only\n\n"
                 "**Status:** **DEFERRED** — `BATCH_20260913_001`.\n\n"
                 "## BATCH DISPOSITION — `BATCH_20260913_002`, append-only\n\n"
                 "**Status:** **PROPAGATED** under operator decision D8.\n")
        self.assertEqual([], self.backlog())

    def test_a_candidate_with_no_record_and_no_scope_mention_is_pending(self) -> None:
        self.put(self.queue, "CC-20260826-MTOR-DIRECTION-01.md",
                 "# c\n**Status:** proposed — not integrated, not committed\n")
        self.assertEqual(["CC-20260826-MTOR-DIRECTION-01"], self.backlog())

    # -- the spelling of the status, which is what actually closes a candidate ----------
    def test_the_colon_and_the_value_may_sit_inside_one_bold_span(self) -> None:
        """🔴 The exact line both BATCH_20260928_001 candidates wrote. The pattern required
        `**Status:**` with the value OUTSIDE the bold, so no closing status was found and two
        PROPAGATED candidates stayed in the backlog — 30 against a real 28 — and the batch that
        wrote them never learned its close had not counted."""
        self.put(self.queue, "CC-20260928-MIRROR003-REPAIRS-01.md",
                 "# c\n\n## BATCH DISPOSITION — `BATCH_20260928_001`, append-only\n\n"
                 "**Nothing above this line was rewritten.** **Status: `PROPAGATED`** — all 19 "
                 "operations applied.\n")
        self.assertEqual([], self.backlog())
        self.assertEqual([], ga.measure_unreadable_dispositions(self.root, "wwox"))

    def test_the_field_is_read_under_both_of_its_names(self) -> None:
        """🔴 The larger half of the same defect: 26 of the 30 candidates the counter listed
        write `Verdict`, not `Status`, and only `Status` was read — so 16 candidates declaring a
        plain closing verdict were counted as open."""
        self.put(self.queue, "CC-20260826-CLAIM002-01.md",
                 "# c\n\n## BATCH DISPOSITION — `BATCH_20260927_004`, append-only\n\n"
                 "**Verdict: `PROPAGATED`.** Both operations applied on `CLAIM 002`.\n")
        self.put(self.queue, "CC-20260826-AAV9-ENDPOINT-SPLIT-01.md",
                 "# c\n\n## BATCH DISPOSITION — `BATCH_20260927_004`, append-only\n\n"
                 "**Verdict: `PROPAGATED IN PART`.** Part 2 propagated.\n")
        self.put(self.queue, "CC-20260826-CLAIM003-01.md",
                 "# c\n\n## BATCH DISPOSITION — `BATCH_20260927_004`, append-only\n\n"
                 "**Verdict: `DEFERRED`.** Confirmed deferred.\n")
        self.assertEqual(["CC-20260826-AAV9-ENDPOINT-SPLIT-01", "CC-20260826-CLAIM003-01"],
                         self.backlog(), "IN PART and DEFERRED still owe work; a plain "
                                         "PROPAGATED verdict closes")

    def test_a_disposition_whose_status_cannot_be_read_is_reported_and_fails_closed(self) -> None:
        """🔴 The half that matters more than the regex. Widening a pattern fixes today's files;
        what closes the loop is that an author whose close did not count is TOLD. The candidate
        stays pending (fail closed) and its name is reported."""
        self.put(self.queue, "CC-20260922-CLAIM025-SIGN-INVARIANCE-01.md",
                 "# c\n\n## BATCH DISPOSITION — `BATCH_20260928_001`, append-only\n\n"
                 "**Status confirmed: `PROPAGATED IN PART`**, and the residue is closed.\n")
        self.assertEqual(["CC-20260922-CLAIM025-SIGN-INVARIANCE-01"], self.backlog(),
                         "an unreadable status must not silently close a candidate")
        self.assertEqual(["CC-20260922-CLAIM025-SIGN-INVARIANCE-01"],
                         ga.measure_unreadable_dispositions(self.root, "wwox"))

    def test_only_an_undeclared_unreadable_disposition_fails_the_check(self) -> None:
        """The declared list is the pre-existing debt, not a way to pass: a block nobody named
        fails, and the known one is printed either way."""
        self.put(self.queue, "CC-20260922-CLAIM025-SIGN-INVARIANCE-01.md",
                 "# c\n\n## BATCH DISPOSITION — x, append-only\n\n"
                 "**Status confirmed: `PROPAGATED IN PART`**\n")
        self.assertIn("CC-20260922-CLAIM025-SIGN-INVARIANCE-01",
                      ga.KNOWN_UNREADABLE_DISPOSITIONS)
        self.put(self.queue, "CC-20260929-BRAND-NEW-01.md",
                 "# c\n\n## BATCH DISPOSITION — y, append-only\n\n"
                 "**Outcome achieved: `PROPAGATED`**\n")
        unreadable = ga.measure_unreadable_dispositions(self.root, "wwox")
        self.assertEqual(["CC-20260922-CLAIM025-SIGN-INVARIANCE-01", "CC-20260929-BRAND-NEW-01"],
                         unreadable)
        self.assertEqual(["CC-20260929-BRAND-NEW-01"],
                         [item for item in unreadable
                          if item not in ga.KNOWN_UNREADABLE_DISPOSITIONS],
                         "a new unreadable disposition must not be absorbed by the declared list")

    def test_a_status_line_with_no_uppercase_value_does_not_close_by_accident(self) -> None:
        """Anti-vacuity on the widened pattern: `[^A-Za-z]*` skips punctuation, never words."""
        self.put(self.queue, "CC-20260929-PROSE-01.md",
                 "# c\n\n## BATCH DISPOSITION — z, append-only\n\n"
                 "**Status** is unchanged and nothing was applied.\n")
        self.assertEqual(["CC-20260929-PROSE-01"], self.backlog())
        self.assertEqual(["CC-20260929-PROSE-01"],
                         ga.measure_unreadable_dispositions(self.root, "wwox"))


class TheRealCheckoutIsMeasured(unittest.TestCase):
    """The two read-only commands over this checkout's registries and growth ledger.

    Every policy case above injects its measurement; until 2026-09-11 nothing here let the
    tool measure the real registries or read the real ledger under framework/state. `measure`
    and `verify` are the commands the parser documents as writing nothing, and the case
    asserts the ledger and the manifest are byte-identical afterwards. `check` is deliberately
    not used: a live-state BLOCK is a finding for the release gate, not a red in this suite.
    """

    ROOT = Path(__file__).resolve().parents[2]

    def run_main(self, *argv: str) -> tuple[int, str]:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = ga.main(["--root", str(self.ROOT), *argv])
        return code, buffer.getvalue()

    def test_measure_and_verify_read_the_real_state_and_write_nothing(self) -> None:
        ledger = self.ROOT / ga.LEDGER_REL
        manifest = self.ROOT / ga.MANIFEST_REL
        if not ledger.is_file() or not manifest.is_file():
            self.skipTest(f"skipped: {ga.LEDGER_REL} or {ga.MANIFEST_REL} absent on this host")
        before = (ledger.read_bytes(), manifest.read_bytes())

        code, out = self.run_main("measure")
        self.assertEqual(code, 0, out)
        live = json.loads(out)
        for key in ga.STRUCTURAL_KEYS:
            self.assertGreater(live["structural"][key], 0, key)
        for key, _label in ga.RATCHET_KEYS:
            self.assertIn(key, live)

        code, out = self.run_main("verify")
        self.assertIn(code, (0, 1), out)
        self.assertTrue(out.startswith("OK: ") or "[BLOCK]" in out,
                        f"verify reached no verdict:\n{out}")
        if code == 0:
            self.assertRegex(out, r"^OK: \d+ chained growth-anchor event\(s\), tail anchored in ")
        self.assertEqual((ledger.read_bytes(), manifest.read_bytes()), before,
                         "measure or verify wrote the ledger or the manifest")


class ScopeMentionClosesACandidate(unittest.TestCase):
    """🔴 Naming a candidate in a batch scope closes it, whatever the sentence says.

    `batch_20260928_005_scope` closed `CC-20260928-GRAPH-HYGIENE-01` from inside the words "NOT IN
    SCOPE and still queued", and `BATCH_20260928_006`'s draft scope closed a PEER's candidate from
    inside "ROUTED ELSEWHERE, NOT TOUCHED". The backlog is the trigger that fires the next
    BATCH_COMMIT, so the wrong number is silent and lands on the candidate's author. Each fixture
    is built so the defect can occur: the id really is in the scope, and the sentence really does
    deny the propagation.
    """

    DENIAL = ('MINOR. Propagated CC-20260928-REAL-01. QUEUED AND DELIBERATELY NOT PROPAGATED '
              'HERE: CC-20260928-QUEUED-01. ROUTED ELSEWHERE, NOT TOUCHED: CC-20260928-PEER-01.')

    def setUp(self) -> None:
        self.stack = TemporaryDirectory()
        self.root = Path(self.stack.name)
        self.addCleanup(self.stack.cleanup)
        (self.root / "framework/state").mkdir(parents=True)
        self.queue = self.root / "disease-models/wwox/research/commit_candidates"
        self.queue.mkdir(parents=True)

    def scope(self, text: str) -> None:
        (self.root / ga.HISTORY_REL).write_text(f'batch_20260928_005_scope: "{text}"\n',
                                                encoding="utf-8")

    def put(self, name: str, body: str = "# candidate\n") -> None:
        (self.queue / f"{name}.md").write_text(body, encoding="utf-8")

    def survey(self) -> tuple[list[str], list[str], list[str]]:
        return ga.survey_candidates(self.root, "wwox")

    def test_the_defect_is_reproduced_the_mention_closes_all_three(self) -> None:
        """The behaviour itself: the scope's prose is not read, so all three are closed."""
        self.scope(self.DENIAL)
        for name in ("CC-20260928-REAL-01", "CC-20260928-QUEUED-01", "CC-20260928-PEER-01"):
            self.put(name)
        pending, _unreadable, mention_only = self.survey()
        self.assertEqual([], pending, "the mention closed every named candidate")
        self.assertEqual(["CC-20260928-PEER-01", "CC-20260928-QUEUED-01", "CC-20260928-REAL-01"],
                         mention_only)

    def test_the_asymmetry_is_what_is_detectable_and_it_is_detected(self) -> None:
        """A candidate closed by a mention alone is reported; one closed by its own block is not."""
        self.scope(self.DENIAL)
        self.put("CC-20260928-REAL-01",
                 "# candidate\n\n## BATCH DISPOSITION\n**Verdict:** PROPAGATED\n")
        self.put("CC-20260928-QUEUED-01")
        pending, _unreadable, mention_only = self.survey()
        self.assertEqual([], pending)
        self.assertEqual(["CC-20260928-QUEUED-01"], mention_only,
                         "a candidate that attested its own close is not an asymmetry")

    def test_a_pending_disposition_block_beats_a_mention(self) -> None:
        """The candidate's own record decides where it has one; a mention never overrides it."""
        self.scope(self.DENIAL)
        self.put("CC-20260928-QUEUED-01",
                 "# candidate\n\n## BATCH DISPOSITION\n**Verdict:** DEFERRED\n")
        pending, _unreadable, mention_only = self.survey()
        self.assertEqual(["CC-20260928-QUEUED-01"], pending)
        self.assertEqual([], mention_only)

    def test_an_undeclared_mention_only_closure_fails_check(self) -> None:
        """Loud at the author's next run, not discovered from a wrong headline days later."""
        live = {"structural": {key: 1 for key in ga.STRUCTURAL_KEYS},
                "registry_only_fulltext": [], "unread_premises": [], "registry_bytes": {},
                "candidate_backlog": [], "unreadable_dispositions": [],
                "mention_only_closures": ["CC-20260928-QUEUED-01"]}
        undeclared = [item for item in live["mention_only_closures"]
                      if item not in ga.DECLARED_MENTION_CLOSURES]
        self.assertEqual(["CC-20260928-QUEUED-01"], undeclared)

    def declare(self, identity: str, verdict: str) -> None:
        """Install one declaration for the duration of a test.

        The live list is EMPTY since 2026-10-03 — `BATCH_20261003_001` wrote the four remaining
        candidates' own disposition blocks and retired their entries. These two tests used to
        assert the live entries, so they measured the corpus rather than the mechanism and would
        have gone red on exactly the repair they should have welcomed. They now patch a synthetic
        id, so the two verdicts stay tested whether or not anything is declared.
        """
        patched = dict(ga.DECLARED_MENTION_CLOSURES)
        patched[identity] = (verdict, "synthetic declaration, for this test only")
        original = ga.DECLARED_MENTION_CLOSURES
        ga.DECLARED_MENTION_CLOSURES = patched
        self.addCleanup(setattr, ga, "DECLARED_MENTION_CLOSURES", original)

    def test_a_queued_declaration_puts_the_candidate_back_in_the_backlog(self) -> None:
        """The shape of the live defect `CC-20260928-GRAPH-HYGIENE-01` had, declared `queued`."""
        declared = "CC-20260928-QUEUED-01"
        self.declare(declared, "queued")
        self.scope(f"NOT IN SCOPE and still queued: {declared}, a stub with no ops.")
        self.put(declared)
        pending, _unreadable, mention_only = self.survey()
        self.assertEqual([declared], pending, "a declared `queued` mention does not close")
        self.assertEqual([declared], mention_only, "and it is still reported by name")

    def test_a_closed_declaration_keeps_the_candidate_closed(self) -> None:
        declared = "CC-20260928-REAL-01"
        self.declare(declared, "closed")
        self.scope(f"PROPAGATED {declared} whole.")
        self.put(declared)
        pending, _unreadable, mention_only = self.survey()
        self.assertEqual([], pending)
        self.assertEqual([declared], mention_only)

    def test_only_the_manifest_and_its_history_close_a_candidate(self) -> None:
        """Verified, because the batch's finding rests on it: an id elsewhere closes nothing.

        `capability_scout_log.md`, a batch report, `analysis/`, `governance/` and the candidate's
        own text are all safe places to name an id — this module folds two files and no others.
        """
        self.put("CC-20260928-QUEUED-01")
        for rel in ("disease-models/wwox/research/capability_scout_log.md",
                    "analysis/batch_report_20260928.md",
                    "governance/candidates/HARNESS-SCOUT-2026-W39.md"):
            path = self.root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("PROPAGATED CC-20260928-QUEUED-01, closed.\n", encoding="utf-8")
        pending, _unreadable, mention_only = self.survey()
        self.assertEqual(["CC-20260928-QUEUED-01"], pending)
        self.assertEqual([], mention_only)
        # And the converse, so the test is about the two files and not about the absence of any:
        self.scope("PROPAGATED CC-20260928-QUEUED-01, closed.")
        self.assertEqual([], self.survey()[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
