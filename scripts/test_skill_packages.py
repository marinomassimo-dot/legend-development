#!/usr/bin/env python3
"""Fail closed when a public skill exists but cannot be loaded.

The public release must preserve executable capabilities, not merely retain
directories named like skills.  This dependency-free check validates the
frontmatter subset used by the repository and catches YAML's ``colon + space``
plain-scalar failure mode.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOTS = (ROOT / ".claude" / "skills", ROOT / ".agents" / "skills")
EXPECTED_COUNT = 27
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
EXPECTED_NON_CONTENT_ASSETS = {
    "galeno/agents/openai.yaml",
    "legend-batch-inferential-sweep/scripts/batch_inferential_sweep.py",
    "legend-batch-inferential-sweep/scripts/test_batch_inferential_sweep.py",
    "legend-dashboard/agents/openai.yaml",
    "legend-gene-compass/agents/openai.yaml",
    "legend-gene-compass/scripts/assay.py",
    "legend-gene-compass/scripts/benchmark_v2.py",
    "legend-gene-compass/scripts/compass_v2.py",
    "legend-gene-compass/scripts/concordance_v2.py",
    "legend-gene-compass/scripts/fda_index.py",
    "legend-gene-compass/scripts/identity_v21.py",
    "legend-gene-compass/scripts/pharmacology_v21.py",
    "legend-gene-compass/scripts/light_check.py",
    "legend-gene-compass/scripts/lincs_v2.py",
    "legend-gene-compass/scripts/masked_v2.py",
    "legend-gene-compass/scripts/perturb_gmt.py",
    "legend-gene-compass/scripts/reframe_v2.py",
    "legend-gene-compass/scripts/direction.py",
    "legend-gene-compass/scripts/gene_compass.py",
    "legend-gene-compass/scripts/isoforms.py",
    "legend-gene-compass/scripts/marker_axes.py",
    "legend-gene-compass/scripts/matched_controls.py",
    "legend-gene-compass/scripts/preflight.py",
    "legend-gene-compass/scripts/stability.py",
    "legend-gene-compass/scripts/test_gene_compass.py",
    "legend-gene-compass/scripts/test_isoforms.py",
    "legend-gene-compass/scripts/test_benchmark_v2.py",
    "legend-gene-compass/scripts/test_compass_v2.py",
    "legend-gene-compass/scripts/test_concordance_v2.py",
    "legend-gene-compass/scripts/test_fda_index.py",
    "legend-gene-compass/scripts/test_identity_v21.py",
    "legend-gene-compass/scripts/test_pharmacology_v21.py",
    "legend-gene-compass/scripts/test_light_check.py",
    "legend-gene-compass/scripts/test_lincs_v2.py",
    "legend-gene-compass/scripts/test_masked_v2.py",
    "legend-gene-compass/scripts/test_perturb_gmt.py",
    "legend-gene-compass/scripts/test_reframe_v2.py",
    "legend-hypothesis-forge/scripts/kg_thin_slice.py",
    "legend-hypothesis-forge/scripts/test_kg_thin_slice.py",
    "legend-lint-repair-plan/agents/openai.yaml",
    "legend-proband-priority-matrix/scripts/score_proband_priority.py",
    "legend-research-loop/agents/openai.yaml",
    "legend-study-intake-triage/scripts/retraction_check.py",
    "legend-study-intake-triage/scripts/study_dedup_triage.py",
    "legend-study-intake-triage/scripts/test_study_dedup_triage.py",
}


def frontmatter(skill_file: Path) -> tuple[dict[str, str], list[str]]:
    lines = skill_file.read_text(encoding="utf-8").splitlines()
    errors: list[str] = []
    if not lines or lines[0] != "---":
        return {}, ["missing opening frontmatter delimiter"]
    try:
        closing = lines.index("---", 1)
    except ValueError:
        return {}, ["missing closing frontmatter delimiter"]

    fields: dict[str, str] = {}
    for line_number, line in enumerate(lines[1:closing], 2):
        if not line.strip():
            continue
        if ":" not in line:
            errors.append(f"line {line_number}: malformed field")
            continue
        key, value = line.split(":", 1)
        key, value = key.strip(), value.strip()
        if key in fields:
            errors.append(f"line {line_number}: duplicate field {key}")
        fields[key] = value
        if (
            value
            and not value.startswith(("'", '"', "|", ">"))
            and ": " in value
        ):
            errors.append(
                f"line {line_number}: unquoted colon makes invalid YAML"
            )
    return fields, errors


def packages() -> list[Path]:
    return sorted(p for root in SKILL_ROOTS for p in root.glob("*") if p.is_dir())


def package_errors() -> list[str]:
    errors: list[str] = []
    skill_files = sorted(p for root in SKILL_ROOTS for p in root.glob("*/SKILL.md"))
    if len({p.parent.name for p in skill_files}) != len(skill_files):
        errors.append("duplicate skill across runtime directories")
    if len(skill_files) != EXPECTED_COUNT:
        errors.append(
            f"expected {EXPECTED_COUNT} skill packages, found {len(skill_files)}"
        )
    for skill_file in skill_files:
        relative = skill_file.relative_to(ROOT)
        fields, local_errors = frontmatter(skill_file)
        name = fields.get("name", "").strip("\"'")
        description = fields.get("description", "").strip()
        if not name:
            local_errors.append("missing name")
        elif not NAME.fullmatch(name):
            local_errors.append(f"invalid skill name: {name}")
        elif name != skill_file.parent.name:
            local_errors.append(
                f"name {name!r} does not match directory {skill_file.parent.name!r}"
            )
        if not description:
            local_errors.append("missing description")
        for error in local_errors:
            errors.append(f"{relative}: {error}")
    return errors


# Reader-facing documents that state how many skills ship. The count is a promise about
# the repository's contents, so it is derived from the filesystem and never trusted as prose.
COUNT_CLAIM_DOCUMENTS = (
    "README.md", "SKILLS.md", "CLAUDE.md", "AGENTS.md", "FAQ.md",
    "ARCHITECTURE.md", "CITATION.cff", "framework/ADOPTING.md",
)
# Matches "20 skills", "20 composable skills", "20 reusable workflows" and the subset form
# "17 of the 20 skills", where it is the second number that must equal the shipped count.
COUNT_CLAIM = re.compile(
    r"(\d+)\s+(?:of\s+the\s+(\d+)\s+)?"
    r"(?:composable\s+|operational\s+|reusable\s+)?(?:skills?|reusable\s+workflows)\b"
)


class SkillPackageTests(unittest.TestCase):
    def test_documented_skill_count_matches_what_ships(self) -> None:
        """Prose that counts the skills must agree with the directory that holds them.

        `EXPECTED_COUNT` was already 20 while every reader-facing document still said 19:
        the machine-readable count was updated when `legend-session-self-eval` was added and
        the prose was not, so the repository under-reported its own contents and no check
        objected. A count is a claim about what a clone contains — the same class of claim
        the maturity vocabulary exists to keep honest — so it is derived here, not asserted.
        """
        shipped = len(packages())
        self.assertEqual(EXPECTED_COUNT, shipped)
        stale = []
        for relative in COUNT_CLAIM_DOCUMENTS:
            text = " ".join((ROOT / relative).read_text(encoding="utf-8").split())
            for match in COUNT_CLAIM.finditer(text):
                claimed = int(match.group(2) or match.group(1))
                if claimed != shipped:
                    stale.append(f"{relative}: {match.group(0).strip()!r} (ships {shipped})")
        self.assertEqual(
            [],
            stale,
            "Documented skill counts disagree with the shipped skills:\n" + "\n".join(stale),
        )

    def test_every_shipped_skill_appears_in_the_catalogue(self) -> None:
        """SKILLS.md calls itself the catalogue; a skill missing from it is unfindable.

        `legend-session-self-eval` shipped, was referenced by the CLAUDE.md bootstrap table,
        and appeared in neither SKILLS.md nor ARCHITECTURE.md — present in the clone and
        invisible to the reader.
        """
        catalogue = (ROOT / "SKILLS.md").read_text(encoding="utf-8")
        architecture = (ROOT / "ARCHITECTURE.md").read_text(encoding="utf-8")
        missing = [
            f"{path.name}: absent from {'SKILLS.md' if path.name not in catalogue else 'ARCHITECTURE.md'}"
            for path in packages()
            if path.name not in catalogue or path.name not in architecture
        ]
        self.assertEqual([], missing, "Shipped skills missing from the catalogue:\n" + "\n".join(missing))

    def test_all_public_skills_are_loadable(self) -> None:
        errors = package_errors()
        self.assertEqual(
            [],
            errors,
            "Invalid public skill packages:\n" + "\n".join(errors),
        )

    def test_galeno_hybrid_reader_can_use_the_checkout_alone(self) -> None:
        entry = Path(".agents/skills/galeno/SKILL.md")
        package = ROOT / entry.parent
        loop = (ROOT / "LEGEND_LOOP_4.md").read_text(encoding="utf-8")
        hybrid = loop.split("## Hybrid collaboration", 1)[1].split("## Codex queue", 1)[0]
        self.assertIn(f"[`$galeno` v2.0]({entry.as_posix()})", hybrid)
        skill = (ROOT / entry).read_text(encoding="utf-8")
        self.assertIn("LEGEND v2.0", skill)
        refs = set(re.findall(r"\]\(([^)]+)\)", skill))
        required = {"references/mandato.md", "references/hybrid.md",
                    "references/project.md", "assets/assessment.md"}
        self.assertTrue(required <= refs)
        for ref in refs:
            path = (package / ref).resolve(strict=True)
            self.assertTrue(path.is_relative_to(package) and path.is_file(), ref)
        project = (package / "references/project.md").read_text(encoding="utf-8")
        paths = re.findall(r"`([\w./-]+\.(?:md|py|tsv))`", project)
        self.assertIn("framework/protocols/fulltext_read_receipt.md", paths)
        for ref in paths:
            self.assertTrue((ROOT / ref).is_file(), ref)
        brief = (package / "references/hybrid.md").read_text(encoding="utf-8")
        for field in ("$galeno v2.0", "absolute path", "verified Git revision",
                      "Question and decision", "Allowed inputs", "own attribution", "Read only"):
            self.assertIn(field, brief)
        form = (package / "assets/assessment.md").read_text(encoding="utf-8")
        mandate = (package / "references/mandato.md").read_text(encoding="utf-8")
        for code in (f"{g}{i}" for g in "SG" for i in range(1, 6)):
            self.assertIn(f"| {code} ", form)
            self.assertIn(f"**{code} ", mandate)

    def test_galeno_functional_review_reaches_both_orders_and_fresh_readers(self) -> None:
        package = ROOT / ".agents/skills/galeno"
        guide = "disease-models/wwox/research/resilience_combinations/functional_review.md"
        method = (ROOT / guide).read_text(encoding="utf-8")
        loop = (ROOT / "LEGEND_LOOP_4.md").read_text(encoding="utf-8")
        self.assertIn(guide, loop.split("## One complete cycle")[1].split("## Harness Feedback Loop")[0])
        self.assertIn(guide, (package / "references/project.md").read_text(encoding="utf-8"))
        mandate = (package / "references/mandato.md").read_text(encoding="utf-8").split("## 5. ")[1]
        form = (package / "assets/assessment.md").read_text(encoding="utf-8")
        for label, term in (("Protection", "Protezione"), ("Activation", "Attivazione"),
                            ("Endurance", "Tenuta"), ("Recovery", "Recupero"), ("Stability", "Stabilità")):
            self.assertIn(f"**{term}**", mandate)
            for document in (method, form):
                self.assertEqual(document.count(f"| {label} |"), 1)
        for ref in ("SKILL.md", "references/hybrid.md"):
            entry = (package / ref).read_text(encoding="utf-8")
            self.assertIn("five functional dimensions", entry)
            self.assertIn("timing precision", entry)
        for phrase in ("Timing precision", "best supported pair", "held entries", "both orders"):
            self.assertIn(phrase, method)

    def test_non_content_skill_assets_are_complete(self) -> None:
        observed = {
            path.relative_to(root).as_posix()
            for root in SKILL_ROOTS
            for path in root.rglob("*")
            if path.is_file()
            and path.suffix.lower() not in {".md", ".json", ".csv"}
            and "__pycache__" not in path.parts
        }
        self.assertEqual(EXPECTED_NON_CONTENT_ASSETS, observed)

    def test_skill_python_assets_compile_without_writing_bytecode(self) -> None:
        failures = []
        for relative in sorted(EXPECTED_NON_CONTENT_ASSETS):
            if not relative.endswith(".py"):
                continue
            path = next(root / relative for root in SKILL_ROOTS if (root / relative).is_file())
            try:
                compile(path.read_text(encoding="utf-8"), str(path), "exec")
            except SyntaxError as exc:
                failures.append(f"{relative}: {exc}")
        self.assertFalse(failures, "\n".join(failures))

    def test_agent_metadata_has_required_interface_fields(self) -> None:
        failures = []
        for relative in sorted(EXPECTED_NON_CONTENT_ASSETS):
            if not relative.endswith("/agents/openai.yaml"):
                continue
            path = next(root / relative for root in SKILL_ROOTS if (root / relative).is_file())
            text = path.read_text(encoding="utf-8")
            for field in ("interface:", "display_name:", "short_description:", "default_prompt:"):
                if field not in text:
                    failures.append(f"{relative}: missing {field}")
        self.assertFalse(failures, "\n".join(failures))


if __name__ == "__main__":
    unittest.main(verbosity=2)
