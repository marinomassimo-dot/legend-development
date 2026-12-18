#!/usr/bin/env python3
"""Read a physiological-hypothesis package in place and hand a consumer the whole chain for one investigation.

A package folder (for example membrane_hypotheses_20261108/output/) already holds hypotheses.tsv,
alternatives.tsv, experiments.tsv and, for some packages, prediction_matrix.tsv. This reader joins them by the
identifiers they already carry and returns the rows verbatim, so no copy exists to fall out of step and no
interpretation is hidden in a parser. The one interpretive step — which need, investigation and card a hypothesis
would reach — is a committed, reviewable file in the package (consumer_links.tsv), checked here against the real
ids in needs.json and the investigations table.

What a record is: a physiological hypothesis about a preparation (kind physiological_hypothesis). It has no gene
pair, no HGNC id, no sign and no direction; none is made up, and `gene_arc` is always False. Bridges stay in
bridges.tsv.

Cross-references are literal identifier tokens found in the cells (an alternative id inside
competing_explanation, a hypothesis id inside an experiment's `hypothesis` cell, an arm id inside
comparison_arms). A token that matches no known id is listed in `unresolved_refs`, never guessed. The matrix
columns (H1..H7) are the producer's own labels and are not mapped to alternative ids.

A third role, `hypotheses_only`, is for a package whose hypotheses table has no alternatives, experiments or arms to join (it keeps
its own layout: the key column is hyp_id, hypothesis_id or id). Its rows are returned verbatim with their columns, the key as
`package::key` (local ids repeat across packages) and the investigation the manifest names; no field is mapped to another here:
which cell answers which question of a consumer is that consumer's reviewable choice. `check` states how many hypotheses sit in
folders the manifest does not name, because a hypothesis nobody can reach is capacity that is not used.

Which packages are consumed is explicit: `hypothesis_packages.tsv` lists each folder, its role and why. A folder
that is merely present is not read. Two roles are kept apart, because their rows mean different things:
`physiological_hypotheses` (hypotheses, alternatives, experiments, matrix; linked to investigations by the package's
consumer_links.tsv) and `pharmacological_comparison` (comparison.tsv rows with new_measurements.tsv and decisive.tsv;
linked by the manifest's inv_id). Every returned row carries `source_ref` (repo-relative file and line). An alternative's
`matrix_column`, when the package writes one, is read and validated against the matrix header; a blank stays unmapped.

In comparison packages with id_map.tsv, source_locator_depth supplies the producer IDs.
Ambiguous ranges and prose remain visible. comparison_supersessions.tsv beside the manifest
records package-scoped corrections. load_comparison reads the archive as delivered.
load_all applies reviewed wording in comparison_corrections.tsv beside the manifest.
A revision_sha256 in the manifest pins the complete set of edits for one package.
Each replacement must match the archived cell and a registered supersession. The original
text remains at its source locator and in the correction record.
Only decisive_cited is the list of active cited propositions.

Unresolved tokens are classified by simple rules, never by meaning: AGE (P13), CARD_ID (a card file with that prefix),
PROBE_NAME (named in the package's probes.tsv), BROKEN_REFERENCE (the id family exists but that number does not) and
UNCLASSIFIED. Only BROKEN_REFERENCE is a defect. Naming a term in a cell shows it is named; only the output of a path
that calls `record_for` / `comparison_for` shows it is consumed.

A decisive proposition answers several questions that must not be read from one another: the depth of the reading
(`depth`), what it measures (`class` and the readout in the conditions cell), how that measure relates to the mechanism the
comparison tests (`relation`: mechanism / other_route / context), the direction of the evidence (`direction`: supports / opposes /
null / mixed / not_applicable), the role of the reagent (derived by the comparison engine, never written here) and any support for a proposal
(the hypotheses layer). `relation` and `direction` are optional columns of decisive.tsv, written by the package's author; a blank or a
missing column reads as `unclassified`, a value outside the vocabulary as `unrecognised:<value>` and is a validation defect. No
facet is inferred from the statement text. Direction never changes a reading depth or a tier: a probe that gives a negative result is
still a probe, and the counter-evidence stays visible to whoever needs it (`prop_facets`).

A fourth role, `design_only`, is for a package whose knowledge is a design, not a set of hypotheses: steps with their controls and the decision each possible outcome
would trigger (`design.tsv`), outcome patterns (`grid.tsv`), experiment rows (`experiments.tsv`), or reconciled measurement rows (`measurements.tsv`, key `m_id`) with the conflicts between their specifications (`conflicts.tsv`, key `conflict_id`). Each such table present in the folder is returned verbatim, rows keyed by the key column the table
names (`step`, `pattern_id`, `exp_id`, `m_id`, `conflict_id`), with its own columns: the reader maps no cell to another and invents no field, so a possible outcome is never an observation, a control is never a hypothesis, and a
column the package does not have is simply not in the row. Which cell answers which question of a consumer (step, premise, control, possible outcome, conditioned decision) is that consumer's reviewable
choice (`DESIGN_MAP` in `conditional_proposals.py`), confirmed by the package's scientific owners, never inferred from the words of a cell.

A missing link is UNLINKED, and a missing experiment is NO_EXPERIMENT: both mean "not stated here", never
"tested and absent", and never evidence against a compound.

  python3 framework/scripts/hypothesis_package.py show --inv INV-05
  python3 framework/scripts/hypothesis_package.py check
"""
from __future__ import annotations

import argparse
import hashlib
import subprocess
import csv
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DR = REPO / "disease-models/wwox/research/drug_repurposing"
MANIFEST = DR / "hypothesis_packages.tsv"
ROLES = ("physiological_hypotheses", "pharmacological_comparison", "hypotheses_only", "design_only")
DESIGN_TABLES = {"design.tsv": "step", "grid.tsv": "pattern_id", "experiments.tsv": "exp_id", "measurements.tsv": "m_id", "conflicts.tsv": "conflict_id"}   # a design package's tables by file name, each with its key column
HYP_KEY_COLUMNS = ("hyp_id", "hypothesis_id", "id")   # the key column of a hypotheses table differs by producer; the first one present is the key
HYP_TABLES = {"hypotheses.tsv": HYP_KEY_COLUMNS, "levers.tsv": ("lever_id",)}   # a hypotheses package's table by file name (the first one present is read), each with its key column(s): SCI47's levers are hypotheses in their own layout
MANIFEST_FIELDS = ("package", "dir", "role", "inv_id", "why")
LINK_FIELDS = ("hyp_id", "kind", "need_id", "inv_id", "card_ids", "link_state", "carried_check", "source")
LINK_STATES = ("PROPOSED_NOT_APPLIED", "CARRIED_IN_TEXT")
PROP_RELATIONS = ("mechanism", "other_route", "context")   # relation of what a proposition measures to the mechanism the comparison tests
PROP_DIRECTIONS = ("supports", "opposes", "null", "mixed", "not_applicable")  # direction of the measured result for the proposal the row serves; null is a measured null result, not_applicable says the question does not arise
HYP_SIGNS = ("match", "neutral", "aggravation", "unknown")   # optional `sign` cell of a hypothesis row (HE65 H3): an aggravation hypothesis is a sign of its own, counted apart from a match and never netted against it
UNCLASSIFIED = "unclassified"
INV_TABLES = ("investigations_it20.tsv", "investigations.tsv")
INV_DIR = DR / "ranking_it8_p9_20261029"
REF_CLASSES = ("AGE", "CARD_ID", "PROBE_NAME", "BROKEN_REFERENCE", "UNCLASSIFIED")


class PackageError(ValueError):
    pass


def _rel(path: Path) -> str:
    try:
        return str(Path(path).resolve().relative_to(REPO))
    except ValueError:
        return str(path)


def _inactive(row: dict) -> bool:
    flag = str(row.get("withdrawn") or "").strip().lower()
    return flag not in ("", "false", "0", "no") or bool(row.get("superseded_by"))


def _tsv_lined(path: Path) -> list[tuple[dict, str]]:
    """Rows verbatim, each with its repo-relative file:line (the line where the row starts)."""
    out = []
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.DictReader(f, delimiter="\t")
        rd.fieldnames  # reads the header, so the next row starts on the line after it
        last = rd.line_num
        for r in rd:
            if _inactive(r):
                raise PackageError(f"{_rel(path)}:{last + 1}: supply current rows only")
            out.append((r, f"{_rel(path)}:{last + 1}"))
            last = rd.line_num
    return out


def _tsv(path: Path) -> list[dict]:
    return [r for r, _ in _tsv_lined(path)]


def _blocked_keys(cell: str, all_keys) -> list[str]:
    """Comparison keys a measurement blocks: tokens before ' (' separated by ';', or every key for the literal words 'all rows'."""
    toks = [t.split(" (")[0].strip() for t in (cell or "").split(";") if t.strip()]
    return list(all_keys) if any(t.lower() == "all rows" for t in toks) else toks


def _tokens(text: str, known) -> tuple[list[str], list[str]]:
    """Known ids found as whole tokens in text, in order, and id-shaped tokens that match none."""
    hit, miss = [], []
    for t in re.findall(r"\b[A-Z]{1,3}\d{1,3}\b", text or ""):
        (hit if t in known else miss).append(t)
    return list(dict.fromkeys(hit)), list(dict.fromkeys(miss))


def classify_ref(token: str, known, probe_text: str = "", cards: Path | None = None) -> str:
    """Simple, checkable rules; never a reading of meaning. BROKEN_REFERENCE is the only defect class."""
    cards = (DR / "cards") if cards is None else cards
    if cards.is_dir() and any(cards.glob(f"{token}_*.card.json")):
        return "CARD_ID"
    if re.fullmatch(r"P\d{1,3}", token):
        return "AGE"
    if token.lower() in probe_text:
        return "PROBE_NAME"
    m = re.fullmatch(r"([A-Z]{1,3})(\d{1,3})", token)
    if m and any(re.fullmatch(rf"{m.group(1)}\d{{{len(m.group(2))}}}", k) for k in known):
        return "BROKEN_REFERENCE"
    return "UNCLASSIFIED"


def load_package(pkg: Path) -> dict:
    pkg = Path(pkg)
    out = pkg / "output" if (pkg / "output").is_dir() else pkg
    refs = {}

    def keyed(name, key, tag):
        d = {}
        for r, ref in _tsv_lined(out / name):
            identity = r.get(key)
            if not identity or not identity.strip() or identity != identity.strip():
                raise PackageError(f"{ref}: invalid {key}")
            slot = f"{tag}:{identity}"
            if identity in d:
                raise PackageError(f"{ref}: duplicate {key} {identity} (first at {refs[slot]})")
            d[identity] = r
            refs[slot] = ref
        return d

    hyps = keyed("hypotheses.tsv", "hyp_id", "hyp")
    alts = keyed("alternatives.tsv", "alt_id", "alt")
    exps = keyed("experiments.tsv", "exp_id", "exp")
    mp = out / "prediction_matrix.tsv"
    arms = keyed("prediction_matrix.tsv", "arm_id", "arm") if mp.exists() else {}
    op = out / "observations.tsv"
    obs = {r[next(iter(r))] for r in _tsv(op)} if op.exists() else set()
    pp = out / "probes.tsv"
    probe_text = pp.read_text(encoding="utf-8").lower() if pp.exists() else ""
    lp = out / "consumer_links.tsv"
    links = _tsv(lp) if lp.exists() else []
    return {"role": "physiological_hypotheses", "dir": out, "hyps": hyps, "alts": alts, "exps": exps, "arms": arms, "obs": obs,
            "links": links, "refs": refs, "probe_text": probe_text}


def _file_state(path: Path) -> tuple[str, int]:
    """MISSING / EMPTY (no data row) / OK, with the number of data rows."""
    if not path.is_file():
        return "MISSING", 0
    with open(path, newline="", encoding="utf-8") as f:
        n = sum(1 for _ in csv.DictReader(f, delimiter="\t"))
    return ("OK" if n else "EMPTY"), n


def comparison_source(pkg: Path) -> dict:
    """Which folder holds the comparison rows of a package, declared and never guessed.

    Candidates, in this order: `output/` (the historical layout), `engine/`, the package folder itself. A folder is a candidate when it holds a comparison.tsv.
    One candidate: it is the source. Several byte-identical: the first, with the copies named. Several that differ: AMBIGUOUS_SOURCE, nothing is read from any of
    them (a silent pick would change the data); the manifest can end the ambiguity by naming the exact folder as the package `dir`. None: COMPARISON_FILE_MISSING.
    A source with no data row is EMPTY_COMPARISON, and a missing new_measurements.tsv is MEASUREMENTS_FILE_MISSING: both are states of the read, never 'no comparisons'."""
    pkg = Path(pkg)
    found = [c for c in (pkg / "output", pkg / "engine", pkg) if (c / "comparison.tsv").is_file()]
    legacy = pkg / "output" if (pkg / "output").is_dir() else pkg
    info = {"candidates": [c.name if c != pkg else "." for c in found], "dir": legacy, "state": "OK", "diagnosis": ""}
    if not found:
        info.update(state="COMPARISON_FILE_MISSING", diagnosis=f"no comparison.tsv in {', '.join(str(c.relative_to(pkg)) or '.' for c in (pkg / 'output', pkg / 'engine', pkg))}")
        return info
    if len(found) > 1:
        blobs = {c: (c / "comparison.tsv").read_bytes() for c in found}
        if len(set(blobs.values())) > 1:
            rows = {c.name: _file_state(c / "comparison.tsv")[1] for c in found}
            info.update(state="AMBIGUOUS_SOURCE", diagnosis=f"comparison.tsv differs between {', '.join(rows)} (data rows {rows}); name the folder in the manifest")
            return info
        info["diagnosis"] = f"identical copies in {', '.join(c.name for c in found[1:])}; {found[0].name} read"
    info["dir"] = found[0]
    st, n = _file_state(found[0] / "comparison.tsv")
    if st == "EMPTY":
        info.update(state="EMPTY_COMPARISON", diagnosis=f"{found[0].name}/comparison.tsv has no data row: a read state, not evidence that no comparison exists")
    elif not (found[0] / "new_measurements.tsv").is_file():
        info.update(state="MEASUREMENTS_FILE_MISSING", diagnosis=f"{found[0].name}/new_measurements.tsv is missing")
    return info


def load_comparison(pkg: Path) -> dict:
    """A pharmacological comparison: comparison.tsv rows (keyed by the first column, the text before ' ('), new_measurements.tsv, decisive.tsv.
    The folder read, the candidates seen and a state with its diagnosis travel with the rows (`source`, `candidates`, `state`, `diagnosis`)."""
    info = comparison_source(Path(pkg))
    out = info["dir"]
    refs, rows, meas, dec = {}, {}, {}, {}
    mappings = {}
    if info["state"] != "AMBIGUOUS_SOURCE":
        for table, field, tag, dest in (("comparison", None, "cmp", rows),
                                        ("new_measurements", "meas_id", "meas", meas),
                                        ("decisive", "prop_id", "dec", dec)):
            path = out / (table + ".tsv")
            if not path.is_file():
                continue
            for row, ref in _tsv_lined(path):
                key = row[field] if field else row[next(iter(row))].split(" (")[0].strip()
                if not key or key.strip() != key or key in dest:
                    raise PackageError(f"{ref}: empty or duplicate {tag} key or padded identifier {key!r}")
                dest[key] = row
                refs[f"{tag}:{key}"] = ref
        if (out / "id_map.tsv").is_file():
            for row, ref in _tsv_lined(out / "id_map.tsv"):
                key, source = row["engine_prop_id"], row["source_prop_id"]
                if key not in dec or key in mappings or not source or not row["source_table"]:
                    raise PackageError(f"{ref}: invalid or duplicate mapping for {key}")
                mappings[key] = {**row, "ref": ref}
    return {"role": "pharmacological_comparison", "dir": out, "id_map": mappings, "cmp": rows, "meas": meas, "dec": dec, "refs": refs,
            "source": out.name, "candidates": info["candidates"], "state": info["state"], "diagnosis": info["diagnosis"]}


def load_hypotheses_only(pkg: Path) -> dict:
    """hypotheses.tsv (or levers.tsv, key lever_id) of a package kept in its own layout: rows verbatim, the key column named, duplicates and an empty table stated."""
    pkg = Path(pkg)
    out = pkg / "output" if (pkg / "output").is_dir() else pkg
    name = next((n for n in HYP_TABLES if (out / n).is_file()), "hypotheses.tsv")
    path = out / name
    state, rows, refs, dup, key = "MISSING", {}, {}, [], ""
    if path.is_file():
        with open(path, newline="", encoding="utf-8") as f:
            header = next(csv.reader(f, delimiter="\t"), [])
        keys = [c for c in HYP_TABLES[name] if c in header]
        key = keys[0] if len(keys) == 1 else ""
        state = "NO_KEY_COLUMN" if not keys else f"AMBIGUOUS_KEY ({' and '.join(keys)}: name the key in the table)" if len(keys) > 1 else "OK"   # a silent pick between two id-like columns would change which rows exist
        for r, ref in (_tsv_lined(path) if key else []):
            k = (r[key] or "").strip()
            if k in rows:
                dup.append(k)
            rows[k] = r
            refs[k] = ref
        if state == "OK" and not rows:
            state = "EMPTY"
    return {"role": "hypotheses_only", "dir": out, "hyps": rows, "key_column": key, "refs": refs, "duplicates": dup, "state": state,
            "columns": list(next(iter(rows.values()))) if rows else []}


def load_design_only(pkg: Path) -> dict:
    """The design tables of a package kept as a design: each present table verbatim (key cell, file:line, columns), duplicates and an empty or keyless table stated.
    Nothing is mapped, joined or completed: a column the table lacks is not in its rows."""
    pkg = Path(pkg)
    out = pkg / "output" if (pkg / "output").is_dir() else pkg
    tables = {}
    for name, key in DESIGN_TABLES.items():
        path = out / name
        if not path.is_file():
            continue
        with open(path, newline="", encoding="utf-8") as f:
            header = next(csv.reader(f, delimiter="\t"), [])
        rows, refs, dup = {}, {}, []
        state = "OK" if key in header else f"NO_KEY_COLUMN ({key})"
        for r, ref in (_tsv_lined(path) if state == "OK" else []):
            k = (r[key] or "").strip()
            if k in rows:
                dup.append(k)
            rows[k] = r
            refs[k] = ref
        if state == "OK" and not rows:
            state = "EMPTY"
        tables[name] = {"key_column": key, "rows": rows, "refs": refs, "duplicates": dup, "state": state, "columns": header}
    state = "MISSING" if not tables else "OK" if any(t["state"] == "OK" for t in tables.values()) else next(iter(tables.values()))["state"]
    return {"role": "design_only", "dir": out, "tables": tables, "state": state}


def _need_ids() -> set[str]:
    with open(DR / "needs/needs.json", encoding="utf-8") as f:
        return {n["id"] for n in json.load(f)["needs"]}


def _inv_rows(inv_dir: Path = INV_DIR) -> dict[str, dict]:
    for name in INV_TABLES:
        if (inv_dir / name).exists():
            return {r["inv_id"]: r for r in _tsv(inv_dir / name)}
    raise PackageError("no investigations table found")


def read_manifest(path: Path = MANIFEST) -> list[dict]:
    return _tsv(path) if Path(path).exists() else []


def revision_digest(package, tables):
    """Hash the package's complete edit set, independent of row order or physical line numbers."""
    edits = sorted(json.dumps([name, row], sort_keys=True, separators=(",", ":"))
                   for name, entries in tables.items() for row, _ in entries
                   if row.get("package") == package)
    return hashlib.sha256("\n".join(edits).encode()).hexdigest() if edits else ""


def read_revision_tables(manifest=MANIFEST):
    """Read both edit tables for review before checking the per-package digests."""
    tables = {}
    for filename in ("comparison_supersessions.tsv", "comparison_corrections.tsv"):
        path = Path(manifest).with_name(filename)
        tables[filename] = _tsv_lined(path) if path.is_file() else []
    return tables


def _revision_tables(manifest, entries):
    tables = read_revision_tables(manifest)
    for m in entries:
        if m.get("revision_sha256", "") != revision_digest(m["package"], tables):
            raise PackageError(f"{m['package']}: incomplete or changed comparison revision. "
                               "Use the manifest and both revision tables from the same edition.")
    return tables


def load_all(manifest: Path = MANIFEST) -> list[dict]:
    """Only the folders the manifest names, in its order. A folder that is merely present is not read."""
    out = []
    entries = read_manifest(manifest)
    revisions = _revision_tables(manifest, entries)
    for m in entries:
        d = DR / m["dir"]
        p = (load_package(d) if m["role"] == "physiological_hypotheses" else load_hypotheses_only(d) if m["role"] == "hypotheses_only" else load_design_only(d) if m["role"] == "design_only" else load_comparison(d))
        p.update({"name": m["package"], "inv_id": m.get("inv_id") or "", "why": m.get("why") or ""})
        out.append(p)
    if revisions["comparison_supersessions.tsv"]:
        _apply_supersessions(out, revisions["comparison_supersessions.tsv"])
    if revisions["comparison_corrections.tsv"]:
        _apply_corrections(out, revisions["comparison_corrections.tsv"])
    return out


def _apply_supersessions(packages, entries):
    """Retain the archived reference without returning it as current evidence."""
    index = {}
    for p in packages:
        if p["role"] == "pharmacological_comparison":
            if p["name"] in index:
                raise PackageError(f"duplicate comparison package {p['name']}")
            index[p["name"]] = p
    # The successor is a package, not an asserted one-to-one proposition match.
    # Require an acyclic chain so an archived package cannot revive its successor.
    successors = {}
    for change, ref in entries:
        old = index.get(change["package"])
        new = index.get(change["replacement_package"])
        prop = change["prop_id"]
        if (not old or not new or old is new or old["inv_id"] != new["inv_id"]
                or prop not in old["dec"] or prop in old.get("retired", {}) or not change["reason"]):
            raise PackageError(f"{ref}: invalid or ambiguous supersession")
        todo, seen = [new["name"]], set()
        while todo:
            name = todo.pop()
            if name == old["name"]:
                raise PackageError(f"{ref}: circular supersession")
            if name not in seen:
                seen.add(name)
                todo.extend(successors.get(name, ()))
        successors.setdefault(old["name"], set()).add(new["name"])
        old.setdefault("retired", {})[prop] = {
            **change, "ref": ref, "archived_ref": old["refs"]["dec:" + prop],
            "replacement_state": new["state"]}


def _apply_corrections(packages, entries):
    """Project reviewed text without changing identifiers, evidence or citation links."""
    editable = {"cmp": {"compound_or_probe", "documented_action_and_limits", "outcome_unresolved"},
                "meas": {"measurement", "why_no_literature_can_substitute"}}
    index = {p["name"]: p for p in packages if p["role"] == "pharmacological_comparison"}
    seen = set()
    for c, ref in entries:
        pkg = index.get(c["package"], {})
        target, field = c["target"], c["field"]
        tag, _, key = target.partition(":")
        row = pkg.get(tag, {}).get(key) if tag in editable else None
        change = pkg.get("retired", {}).get(c["prop_id"])
        cell = (c["package"], target, field)
        if (not change or change["replacement_state"] != "OK" or not row
                or field not in editable[tag] or row.get(field) != c["archived"]
                or not c["current"].strip() or c["archived"] == c["current"] or cell in seen):
            raise PackageError(f"{ref}: missing, ambiguous or stale comparison correction")
        seen.add(cell)
        row[field] = c["current"]
        pkg.setdefault("corrections", {}).setdefault(target, {})[field] = ref


def alt_columns(pkg: dict) -> dict[str, str]:
    """alt_id -> matrix column header, from the alternatives' own `matrix_column` cell; blank stays unmapped."""
    return {a: r["matrix_column"].strip() for a, r in pkg["alts"].items() if (r.get("matrix_column") or "").strip()}


def prop_facets(row: dict) -> dict:
    """The two optional facets of a decisive row, each its vocabulary value, `unclassified` (blank or no such column: the author said nothing)
    or `unrecognised:<value>` (never mapped to a near word). Read from the cells only; the statement text is not consulted."""
    out = {}
    for field, vocab in (("relation", PROP_RELATIONS), ("direction", PROP_DIRECTIONS)):
        raw = (row.get(field) or "").strip()
        out[field] = UNCLASSIFIED if not raw else raw if raw in vocab else f"unrecognised:{raw}"
    return out


def hyp_sign(row: dict) -> str:
    """The optional `sign` cell of a hypothesis row, as written: a vocabulary value, `unclassified` (blank or no such column: the author said nothing) or
    `unrecognised:<value>` (never mapped to a near word). Read from the cell only; the statement text is not consulted. `aggravation` is not `neutral` and not `unknown`."""
    raw = (row.get("sign") or "").strip()
    return UNCLASSIFIED if not raw else raw if raw in HYP_SIGNS else f"unrecognised:{raw}"


def _sign_errors(where: str, hyps: dict) -> list[str]:
    return [f"{where}: hypothesis {k} sign {v.split(':', 1)[1]!r} is not in the vocabulary {HYP_SIGNS}" for k, r in hyps.items() if (v := hyp_sign(r)).startswith("unrecognised:")]


def validate(pkg: dict, needs: set[str] | None = None, invs: dict | None = None, cards: Path | None = None) -> list[str]:
    needs = _need_ids() if needs is None else needs
    invs = _inv_rows() if invs is None else invs
    cards = (DR / "cards") if cards is None else cards
    errs = []
    if pkg.get("role") == "pharmacological_comparison":
        w = f"{pkg['dir'].parent.name} comparison"
        if pkg.get("state", "OK") != "OK":
            errs.append(f"{w}: {pkg['state']}: {pkg['diagnosis']}")
        if pkg.get("inv_id") not in invs:
            errs.append(f"{w}: manifest inv_id {pkg.get('inv_id')!r} not in the investigations table")
        for k, r in pkg["meas"].items():
            blocked = _blocked_keys(r["blocks_which_comparison_row"], pkg["cmp"])
            errs += [f"{w}: measurement {k} blocks {b!r}, not a comparison row key" for b in blocked if b not in pkg["cmp"]]
        for k, r in pkg["dec"].items():
            errs += [f"{w}: proposition {k} {f} {v.split(':', 1)[1]!r} is not in the vocabulary" for f, v in prop_facets(r).items() if v.startswith("unrecognised:")]
        return errs
    if pkg.get("role") == "design_only":
        w = f"{pkg['dir'].parent.name} design"
        if pkg["state"] != "OK":
            errs.append(f"{w}: {pkg['state']} (none of {', '.join(DESIGN_TABLES)} is a readable table in {pkg['dir'].name}/)")
        if pkg.get("inv_id") not in invs:
            errs.append(f"{w}: manifest inv_id {pkg.get('inv_id')!r} not in the investigations table")
        for name, t in pkg["tables"].items():
            if t["state"] != "OK":
                errs.append(f"{w}: {name} is {t['state']}")
            errs += [f"{w}: {name} key {k!r} appears more than once ({t['key_column']}); the later row would hide the earlier" for k in dict.fromkeys(t["duplicates"])]
        return errs
    if pkg.get("role") == "hypotheses_only":
        w = f"{pkg['dir'].parent.name} hypotheses"
        if pkg["state"] != "OK":
            errs.append(f"{w}: {pkg['state']} ({pkg['dir'].name}/hypotheses.tsv)")
        if pkg.get("inv_id") not in invs:
            errs.append(f"{w}: manifest inv_id {pkg.get('inv_id')!r} not in the investigations table")
        errs += [f"{w}: key {k!r} appears more than once ({pkg['key_column']}); the later row would hide the earlier" for k in dict.fromkeys(pkg["duplicates"])]
        errs += _sign_errors(w, pkg["hyps"])
        return errs
    errs += _sign_errors(f"{pkg['dir'].parent.name} hypotheses", pkg["hyps"])
    cols = set(_matrix_columns(pkg).values())
    for a, c in alt_columns(pkg).items():
        if c not in cols:
            errs.append(f"{pkg['dir'].parent.name} alternative {a}: matrix_column {c!r} is not a column of prediction_matrix.tsv")
    for i, l in enumerate(pkg["links"]):
        w = f"{pkg['dir'].parent.name} link {i} ({l.get('hyp_id')})"
        miss = [k for k in LINK_FIELDS if k not in l]
        if miss:
            errs.append(f"{w}: missing {miss}")
            continue
        if l["hyp_id"] not in pkg["hyps"]:
            errs.append(f"{w}: hypothesis id not in hypotheses.tsv")
        if l["kind"] != "physiological_hypothesis":
            errs.append(f"{w}: kind {l['kind']!r} (this reader carries physiological hypotheses only)")
        if l["need_id"] not in needs:
            errs.append(f"{w}: need {l['need_id']!r} not in needs.json")
        if l["inv_id"] not in invs:
            errs.append(f"{w}: investigation {l['inv_id']!r} not in the investigations table")
        if l["link_state"] not in LINK_STATES:
            errs.append(f"{w}: link_state {l['link_state']!r}")
        for c in filter(None, l["card_ids"].split(";")):
            if not (cards / f"{c}.card.json").exists():
                errs.append(f"{w}: card {c!r} not found")
        for chk in filter(None, l["carried_check"].split(";")):
            fld, _, sub = chk.partition(":")
            if l["link_state"] == "CARRIED_IN_TEXT" and sub not in (invs.get(l["inv_id"], {}).get(fld) or ""):
                errs.append(f"{w}: carried_check {chk!r} not found in {l['inv_id']}.{fld}")
        if l["link_state"] == "CARRIED_IN_TEXT" and not l["carried_check"]:
            errs.append(f"{w}: CARRIED_IN_TEXT without a carried_check")
    return errs


def validate_manifest(manifest: Path = MANIFEST) -> list[str]:
    errs = []
    for i, m in enumerate(read_manifest(manifest)):
        w = f"manifest row {i} ({m.get('package')})"
        if any(not (m.get(k) or "").strip() for k in ("package", "dir", "role", "why")):
            errs.append(f"{w}: package, dir, role and why are required")
        if m.get("role") not in ROLES:
            errs.append(f"{w}: role {m.get('role')!r}")
        if not (DR / (m.get("dir") or "x")).is_dir():
            errs.append(f"{w}: directory {m.get('dir')!r} not found")
        if m.get("role") in ("pharmacological_comparison", "hypotheses_only", "design_only") and not (m.get("inv_id") or "").strip():
            errs.append(f"{w}: this role names the investigation the package belongs to")
    return errs


def unlisted_packages(manifest: Path = MANIFEST) -> list[str]:
    """Package folders that look like inputs but are not in the manifest: information, never a reason to read them."""
    listed = {m["dir"] for m in read_manifest(manifest)}
    found = []
    for out in sorted(DR.glob("*/output")):
        if (out / "hypotheses.tsv").exists() or (out / "comparison.tsv").exists() or (out / "design.tsv").exists():
            d = out.parent.name
            if d not in listed:
                found.append(d)
    return found


HYP_CELLS = ("status", "chain", "competing_explanation", "counter_evidence", "weakening_result",
             "discriminating_experiment", "what_would_change_the_decision")


def _matrix_columns(pkg: dict) -> dict[str, str]:
    """Matrix columns named H<n>_<label>, keyed by their literal prefix H<n>."""
    if not pkg["arms"]:
        return {}
    first = next(iter(pkg["arms"].values()))
    return {k.split("_")[0]: k for k in first if re.match(r"H\d+_", k)}


def record_for(pkgs: list[dict], inv_id: str) -> dict:
    """The consumer record for one investigation: every linked physiological hypothesis with its alternatives, experiments and arms, verbatim."""
    hyps = []
    for pkg in (p for p in pkgs if p.get("role") == "physiological_hypotheses"):
        if _inactive(pkg):
            raise PackageError("Supply current packages only")
        alts, arms, cols = pkg["alts"], pkg["arms"], _matrix_columns(pkg)
        acol = alt_columns(pkg)
        known = set(alts) | set(pkg["hyps"]) | set(arms) | set(cols) | set(pkg["exps"]) | pkg["obs"]
        selected_links = [x for x in pkg["links"] if x["inv_id"] == inv_id]
        if len({tuple(sorted(x.items())) for x in selected_links}) != len(selected_links):
            raise PackageError(f"{inv_id}: duplicate consumer link in one package")
        for l in selected_links:
            h = pkg["hyps"][l["hyp_id"]]
            if any(_inactive(row) for row in (h, l)):
                raise PackageError("Supply current hypotheses and links only")
            cited = {c: _tokens(h.get(c, ""), known)[0] for c in HYP_CELLS}
            ids = list(dict.fromkeys(t for c in HYP_CELLS for t in cited[c]))
            unresolved = list(dict.fromkeys(t for c in HYP_CELLS for t in _tokens(h.get(c, ""), known)[1]))
            cited_cols = {x: cols[x] for x in ids if x in cols}
            direct = [x for x in ids if x in alts]
            # an alternative that writes the column of a matrix column the hypothesis cites is reached by that column
            via = [a for a, c in acol.items() if c in cited_cols.values() and a not in direct]
            want_cols = list(dict.fromkeys([acol[a] for a in direct if a in acol] + list(cited_cols.values())))
            exp_rows = []
            refs = {f"hyp:{l['hyp_id']}": pkg["refs"].get(f"hyp:{l['hyp_id']}")}
            for a in direct + via:
                refs[f"alt:{a}"] = pkg["refs"].get(f"alt:{a}")
            for e in pkg["exps"].values():
                if l["hyp_id"] in _tokens(e["hypothesis"], set(pkg["hyps"]))[0]:
                    e_ids, e_miss = _tokens(e["comparison_arms"], known)
                    e_arms = [arms[x] for x in e_ids if x in arms]
                    refs[f"exp:{e['exp_id']}"] = pkg["refs"].get(f"exp:{e['exp_id']}")
                    expected = []
                    for ar in e_arms:
                        refs[f"arm:{ar['arm_id']}"] = pkg["refs"].get(f"arm:{ar['arm_id']}")
                        for c in want_cols:
                            if c in ar:
                                expected.append({"arm_id": ar["arm_id"], "column": c, "predicted": ar[c], "prediction_label": ar.get("prediction_label", "")})
                    exp_rows.append({"row": e, "arms": e_arms, "alternatives": [x for x in e_ids if x in alts],
                                     "expected_results": expected, "unresolved_refs": e_miss})
            hyps.append({
                "hyp_id": l["hyp_id"], "package": pkg["dir"].parent.name, "kind": l["kind"], "gene_arc": False,
                "need_id": l["need_id"], "card_ids": [c for c in l["card_ids"].split(";") if c],
                "link_state": l["link_state"], "hypothesis": h, "sign": hyp_sign(h),
                "alternatives": [alts[x] for x in direct],
                "alternatives_via_matrix_column": [alts[x] for x in via],
                "other_hypotheses_cited": [x for x in ids if x in pkg["hyps"] and x != l["hyp_id"]],
                "matrix_columns_cited": cited_cols,
                "arms_cited": [x for x in ids if x in arms],
                "unresolved_refs": unresolved,
                "ref_classes": {t: classify_ref(t, known, pkg["probe_text"]) for t in unresolved},
                "experiments": exp_rows,
                "experiment_state": "STATED" if exp_rows else "NO_EXPERIMENT",
                "source_refs": refs,
            })
    return {"inv_id": inv_id, "state": "LINKED" if hyps else "UNLINKED", "hypotheses": hyps}


def _comparison_citations(pkg, row):
    """A producer ID is local to its source table. Never join bare IDs across namespaces."""
    mapping = pkg.get("id_map", {})
    known = set(pkg["dec"])
    locator = row.get("source_locator_depth", "")
    if not mapping:
        cited, missing = _tokens(" ".join(row.values()), known | set(pkg["meas"]))
        return [t for t in cited if t in known], [t for t in missing if re.fullmatch(r"D\d{2}", t)], []
    aliases = {}
    for key, entry in mapping.items():
        aliases.setdefault(entry["source_prop_id"], []).append(key)
    identity = all(k == v["source_prop_id"] for k, v in mapping.items())
    hits, unresolved = [], []
    for part in locator.split(";"):
        token = part.strip()
        # Expand only an explicitly scoped list within a single identity-mapped table.
        span = re.fullmatch(r"([A-Z])(\d{2})-\1(\d{2})", token)
        if span and identity and int(span[2]) <= int(span[3]):
            keys = [f"{span[1]}{i:02}" for i in range(int(span[2]), int(span[3]) + 1)]
            if (all(k in mapping for k in keys)
                    and len({mapping[k]["source_table"] for k in keys}) == 1):
                hits.extend(keys)
                continue
        if token in aliases and len(aliases[token]) == 1:
            hits.append(aliases[token][0])
        else:
            if token:
                unresolved.append(token)
    return list(dict.fromkeys(hits)), [], unresolved


def comparison_for(pkgs: list[dict], inv_id: str) -> dict:
    """The pharmacological comparison rows of the packages the manifest ties to this investigation: a different kind of record, not merged with hypotheses."""
    out, sources = [], []
    for pkg in (p for p in pkgs if p.get("role") == "pharmacological_comparison" and p.get("inv_id") == inv_id):
        sources.append({"package": pkg["dir"].parent.name, "source": pkg.get("source"),
                        "state": pkg.get("state", "OK"), "diagnosis": pkg.get("diagnosis", ""),
                        "why": pkg.get("why", ""), "supersessions": list(pkg.get("retired", {}).values())})
        for k, r in pkg["cmp"].items():
            meas = [m for m in pkg["meas"].values() if k in _blocked_keys(m["blocks_which_comparison_row"], pkg["cmp"])]
            cited, d_miss, unresolved = _comparison_citations(pkg, r)
            retired = pkg.get("retired", {})
            d_hit = [t for t in cited if t not in retired]
            out.append({"key": k, "package": pkg["dir"].parent.name, "kind": "pharmacological_comparison", "gene_arc": False,
                        "row": r, "new_measurements": meas, "decisive_cited": [pkg["dec"][t] for t in d_hit],
                        "broken_decisive_refs": d_miss, "unresolved_locator_parts": unresolved,
                        "correction_refs": {target: pkg["corrections"][target]
                                            for target in [f"cmp:{k}", *(f"meas:{m['meas_id']}" for m in meas)]
                                            if target in pkg.get("corrections", {})},
                        "supersessions": [retired[t] for t in cited if t in retired],
                        "source_mappings": [pkg["id_map"][t] for t in d_hit if t in pkg.get("id_map", {})],
                        "qualifier_cells": {c: r[c] for c in r if c.startswith("compound_or_probe") or c.endswith("_limits") or c.startswith("conditions") or c.startswith("outcome_")},
                        "source_refs": {f"cmp:{k}": pkg["refs"][f"cmp:{k}"], **{f"meas:{m['meas_id']}": pkg["refs"][f"meas:{m['meas_id']}"] for m in meas},
                                        **{f"dec:{t}": pkg["refs"][f"dec:{t}"] for t in d_hit}}})
    unread = [x for x in sources if x["state"] != "OK"]
    state = "COMPARISON_PRESENT" if out else "COMPARISON_NOT_READ" if unread else "NO_COMPARISON_LISTED"   # a package that could not be read is not a package with no comparison
    return {"inv_id": inv_id, "state": state, "rows": out, "sources": sources}


def unlisted_hypothesis_counts(manifest: Path = MANIFEST) -> dict[str, int]:
    """Hypotheses in the folders the manifest does not name: rows of hypotheses.tsv, whatever the key column is called."""
    out = {}
    for d in unlisted_packages(manifest):
        p = load_hypotheses_only(DR / d)
        if p["state"] in ("OK", "EMPTY"):
            out[d] = len(p["hyps"])
    return out


def unlisted_design_counts(manifest: Path = MANIFEST) -> dict[str, int]:
    """Rows of a `design.tsv` in the folders the manifest does not name: steps nobody can reach."""
    out = {}
    for d in unlisted_packages(manifest):
        p = load_design_only(DR / d)
        t = p["tables"].get("design.tsv")
        if t and t["state"] == "OK":
            out[d] = len(t["rows"])
    return out


def _rel_name(folder: Path) -> str:
    """A package's name: its folder relative to the drug_repurposing directory, so a package kept in a subfolder (`parent/child`) is not mistaken for another `child`."""
    try:
        return str(Path(folder).relative_to(DR))
    except ValueError:
        return Path(folder).name


def design_for(pkgs: list[dict], inv_id: str) -> dict:
    """Rows of the `design_only` packages the manifest ties to this investigation, verbatim, each as `package::table::key`, with the columns the table really has.
    A different kind of record from hypotheses and comparison rows: nothing is mapped, joined or completed, and a design row is not an observation, a hypothesis or a result."""
    out, sources = [], []
    for pkg in (p for p in pkgs if p.get("role") == "design_only" and p.get("inv_id") == inv_id):
        name = _rel_name(pkg["dir"].parent)
        for tname, t in pkg["tables"].items():
            sources.append({"package": name, "table": tname, "state": t["state"], "key_column": t["key_column"], "rows": len(t["rows"])})
            for k, r in t["rows"].items():
                out.append({"id": f"{name}::{tname}::{k}", "key": k, "table": tname, "package": name, "kind": "design_row_verbatim", "gene_arc": False, "inv_id": inv_id,
                            "row": r, "columns": t["columns"], "key_column": t["key_column"], "source_ref": t["refs"][k]})
        if not pkg["tables"]:
            sources.append({"package": name, "table": "", "state": pkg["state"], "key_column": "", "rows": 0})
    unread = [x for x in sources if x["state"] != "OK"]
    state = "DESIGN_PRESENT" if out else "DESIGN_NOT_READ" if unread else "NO_DESIGN_LISTED"   # a design that could not be read is not a package with no design
    return {"inv_id": inv_id, "state": state, "rows": out, "sources": sources}


def hypotheses_for(pkgs: list[dict], inv_id: str) -> dict:
    """Hypotheses of the `hypotheses_only` packages the manifest ties to this investigation, verbatim, each as `package::key`. A different kind of record from
    `record_for` (no alternatives, experiments or arms are joined, none is invented) and from the comparison rows."""
    out, sources = [], []
    for pkg in (p for p in pkgs if p.get("role") == "hypotheses_only" and p.get("inv_id") == inv_id):
        name = pkg["dir"].parent.name
        sources.append({"package": name, "state": pkg["state"], "key_column": pkg["key_column"], "rows": len(pkg["hyps"])})
        for k, r in pkg["hyps"].items():
            out.append({"id": f"{name}::{k}", "key": k, "package": name, "kind": "hypothesis_row_verbatim", "gene_arc": False, "inv_id": inv_id,
                        "row": r, "sign": hyp_sign(r), "columns": pkg["columns"], "key_column": pkg["key_column"], "source_ref": pkg["refs"][k]})
    unread = [x for x in sources if x["state"] != "OK"]
    state = "HYPOTHESES_PRESENT" if out else "HYPOTHESES_NOT_READ" if unread else "NO_HYPOTHESES_LISTED"
    return {"inv_id": inv_id, "state": state, "rows": out, "sources": sources}


def _brief_hyp(rec: dict) -> str:
    L = [f"{rec['inv_id']} hypotheses in their own layout: {rec['state']}"]
    for r in rec["rows"]:
        L.append(f"  {r['id']} columns={len(r['columns'])} key_column={r['key_column']} at {r['source_ref']}" + (f" sign={r['sign']}" if r["sign"] != UNCLASSIFIED else ""))
    return "\n".join(L)


def _brief_design(rec: dict) -> str:
    L = [f"{rec['inv_id']} design rows in their own layout: {rec['state']}"]
    for r in rec["rows"]:
        L.append(f"  {r['id'][:90]} columns={len(r['columns'])} key_column={r['key_column']} at {r['source_ref']}")
    return "\n".join(L)


def _brief(rec: dict) -> str:
    L = [f"{rec['inv_id']}: {rec['state']}"]
    if rec["state"] == "UNLINKED":
        L.append("  no package states a hypothesis for this investigation; that is not evidence against it or its compounds")
    for h in rec["hypotheses"]:
        L.append(f"  {h['hyp_id']} [{h['package']}] kind={h['kind']} gene_arc={h['gene_arc']} need={h['need_id']} state={h['link_state']} cards={','.join(h['card_ids']) or '-'}" + (f" sign={h['sign']}" if h["sign"] != UNCLASSIFIED else ""))
        L.append(f"    status: {h['hypothesis']['status'][:140]}")
        L.append(f"    rivals (alternatives): {', '.join(a['alt_id'] for a in h['alternatives']) or '-'}   via matrix column: {', '.join(a['alt_id'] for a in h['alternatives_via_matrix_column']) or '-'}   other hypotheses: {', '.join(h['other_hypotheses_cited']) or '-'}   matrix columns: {', '.join(h['matrix_columns_cited'].values()) or '-'}")
        by = {}
        for t, c in h["ref_classes"].items():
            by.setdefault(c, []).append(t)
        L.append("    unresolved refs by class: " + ("; ".join(f"{c}: {','.join(v)}" for c, v in sorted(by.items())) or "-"))
        for e in h["experiments"]:
            L.append(f"    {e['row']['exp_id']} arms={','.join(a['arm_id'] for a in e['arms']) or '-'} alts={','.join(e['alternatives']) or '-'} expected_results={len(e['expected_results'])}")
        if not h["experiments"]:
            L.append("    NO_EXPERIMENT (not stated here)")
    return "\n".join(L)


def _brief_cmp(rec: dict) -> str:
    L = [f"{rec['inv_id']} pharmacological comparison: {rec['state']}"]
    for r in rec["rows"]:
        L.append(f"  {r['key']} [{r['package']}] measurements={','.join(m['meas_id'] for m in r['new_measurements']) or '-'} decisive={','.join(d['prop_id'] + ''.join(f"[{v}]" for v in prop_facets(d).values() if v != UNCLASSIFIED) for d in r['decisive_cited']) or '-'} broken={','.join(r['broken_decisive_refs']) or '-'} ref={r['source_refs']['cmp:' + r['key']]}")
        for change in r["supersessions"]:
            L.append(f"    {change['prop_id']} superseded by {change['replacement_package']} ({change['replacement_state']}). {change['reason']}")
        for target, refs in r["correction_refs"].items():
            L.append(f"    Corrected {target} wording: " + ", ".join(refs.values()))
        if r["unresolved_locator_parts"]:
            L.append("    Without a unique proposition link: " + "; ".join(r["unresolved_locator_parts"]))
    return "\n".join(L)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("show", help="print the consumer records for one investigation (hypotheses and comparison, apart)")
    s.add_argument("--inv", required=True)
    s.add_argument("--json", action="store_true")
    sub.add_parser("check", help="validate the manifest and every package's links against the real ids")
    a = ap.parse_args(argv)
    errs = validate_manifest()
    pkgs = load_all() if not errs else []
    if a.cmd == "check":
        errs += [e for p in pkgs for e in validate(p)]
        broken = []
        for p in (p for p in pkgs if p["role"] == "physiological_hypotheses"):
            for inv in {l["inv_id"] for l in p["links"]}:
                for h in record_for([p], inv)["hypotheses"]:
                    broken += [f"{h['package']} {h['hyp_id']}: BROKEN_REFERENCE {t}" for t, c in h["ref_classes"].items() if c == "BROKEN_REFERENCE"]
        for inv in {p["inv_id"] for p in pkgs if p["role"] == "hypotheses_only"}:
            ids = [r["id"] for r in hypotheses_for(pkgs, inv)["rows"]]
            broken += [f"{i}: hypothesis id appears in more than one package for {inv}" for i in dict.fromkeys(ids) if ids.count(i) > 1]
        for inv in {p["inv_id"] for p in pkgs if p["role"] == "design_only"}:
            ids = [r["id"] for r in design_for(pkgs, inv)["rows"]]
            broken += [f"{i}: design row id appears in more than one package for {inv}" for i in dict.fromkeys(ids) if ids.count(i) > 1]
        for inv in {p["inv_id"] for p in pkgs if p["role"] == "pharmacological_comparison"}:
            for r in comparison_for(pkgs, inv)["rows"]:
                broken += [f"{r['package']} {r['key']}: BROKEN_REFERENCE {t}" for t in r["broken_decisive_refs"]]
        n = sum(len(p.get("links", [])) + len(p.get("cmp", {})) + len(p.get("hyps", {})) * (p["role"] == "hypotheses_only")
                + sum(len(t["rows"]) for t in p.get("tables", {}).values()) for p in pkgs)
        print("\n".join(errs + [f"WARN {b}" for b in broken]) if errs or broken else f"OK: {n} rows over {len(pkgs)} manifest packages")
        counts, dcounts = unlisted_hypothesis_counts(), unlisted_design_counts()
        for d in unlisted_packages():
            print(f"INFO not in manifest, not read: {d}" + (f" ({counts[d]} hypotheses unreachable)" if counts.get(d) else "") + (f" ({dcounts[d]} design steps unreachable)" if dcounts.get(d) else ""))
        if not errs:                          # 2026-11-16: the HB1 package passed this check and failed 14 consecutive CI runs in five downstream suites that read the same registry; name them, found by what they read
            readers = subprocess.run(["git", "grep", "-l", "-e", "conditional_proposals", "-e", "PKG_MAP", "--", "*test*.py"], cwd=REPO, capture_output=True, text=True).stdout.split()
            if readers:
                print("NEXT before the push: the registry has readers with their own suites that this check does not run: " + ", ".join(readers))
        return 1 if errs else 0
    rec, cmp_, own, des = record_for(pkgs, a.inv), comparison_for(pkgs, a.inv), hypotheses_for(pkgs, a.inv), design_for(pkgs, a.inv)
    print(json.dumps({"hypotheses": rec, "comparison": cmp_, "hypotheses_own_layout": own, "design_own_layout": des}, indent=1, ensure_ascii=False) if a.json
          else _brief(rec) + "\n" + _brief_hyp(own) + "\n" + _brief_cmp(cmp_) + "\n" + _brief_design(des))
    return 0


if __name__ == "__main__":
    sys.exit(main())
