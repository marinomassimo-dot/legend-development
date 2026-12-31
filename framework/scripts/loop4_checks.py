"""Small opt-in checks for Loop 4. See framework/protocols/loop4_feedback.md."""
import argparse
from collections import Counter
import csv
import hashlib
from io import TextIOWrapper
from itertools import islice
import json
import math
from pathlib import Path
import re
import subprocess


def baseline(endpoint, observed, expected, *, axes, reference_axes, settings,
             reference_settings, atol, rtol=0):
    """Call per endpoint with ordered (axis name, size) pairs and an independent target."""
    if not endpoint or not all(math.isfinite(x) for x in (observed, expected, atol, rtol)):
        raise ValueError(f"{endpoint}: invalid calibration")
    if tuple(axes) != tuple(reference_axes):
        raise ValueError(f"{endpoint}: axis order or shape changed")
    if settings != reference_settings:
        raise ValueError(f"{endpoint}: settings changed")
    if not math.isclose(observed, expected, abs_tol=atol, rel_tol=rtol):
        raise ValueError(f"{endpoint}: {observed} outside calibration against {expected}")


def feature_scale(raw, observed, *, transform, atol, rtol=0):
    """Check the intended transform once per stable key against independent raw values."""
    if not all(math.isfinite(x) and x >= 0 for x in (atol, rtol)):
        raise ValueError("invalid feature tolerance")
    if not raw or raw.keys() != observed.keys():
        raise ValueError("missing or changed feature keys")
    for key, value in raw.items():
        if not math.isfinite(value):
            raise ValueError(f"{key}: nonfinite raw value")
        expected = transform(value)
        if (not math.isfinite(expected) or not math.isfinite(observed[key])
                or not math.isclose(observed[key], expected, abs_tol=atol, rel_tol=rtol)):
            raise ValueError(f"{key}: feature scale mismatch")
    return len(raw)


def unique(keys):
    items = list(keys)
    if len(set(items)) != len(items):
        raise ValueError("duplicate key, check reuse and the unit of analysis")
    return set(items)


def endpoint_audit(times, trajectories, endpoint, *, label):
    """Compare exact multisets per time. Each row is one unit's entire ordered trajectory."""
    times, target = tuple(times), tuple(endpoint)
    if not times or len(set(times)) != len(times) or not target:
        raise ValueError("expected unique times and an endpoint sample")
    rows = [tuple(row) for row in trajectories]
    groups = {}
    for index, vector in enumerate(rows):
        if len(vector) != len(times) or not all(map(math.isfinite, vector)):
            raise ValueError("incomplete trajectory")
        groups.setdefault(vector, []).append(index)
    if not groups or not all(map(math.isfinite, target)):
        raise ValueError("missing trajectory or endpoint value")
    expected = Counter(target)
    matches = [time for time, column in zip(times, zip(*rows)) if Counter(column) == expected]
    return dict(matches=matches, unique_label_match=matches == [label],
                repeated_rows=[indices for indices in groups.values() if len(indices) > 1])


def paired_support(rows, *, arms):
    """Count observations per (key, arm) before matching. Mixed keys only permit pairing."""
    left, right = arms
    if left == right or None in (left, right):
        raise ValueError("expected two distinct arms")
    counts = {}
    for key, arm in rows:
        if key is None or arm not in (left, right):
            raise ValueError("missing key or unexpected arm")
        counts.setdefault(key, Counter())[arm] += 1
    if not counts:
        raise ValueError("empty inventory")
    by_key = {key: (n[left], n[right]) for key, n in counts.items()}
    mixed = [key for key, (a, b) in by_key.items() if a and b]
    return dict(by_key=by_key, mixed=mixed)


def selection(original, kept, adjusted, *, before, restricted, after, neutral=None,
              group_only=None):
    """Optional group_only is the contrast on all profiles of the retained groups."""
    pool, common = unique(original), unique(kept)
    if not common or not common <= pool or unique(adjusted) != common:
        raise ValueError("adjustment requires the same retained units")
    if not all(math.isfinite(x) for x in (before, restricted, after)):
        raise ValueError("missing estimate")
    result = dict(total=len(pool), retained=len(common), attrition=restricted - before,
                  adjustment=after - restricted)
    stages = [("selection", before, restricted)]
    if group_only is not None:
        if not math.isfinite(group_only) or any(
                not isinstance(key, tuple) or len(key) != 2 for key in pool):
            raise ValueError("group_only requires a finite contrast and (group, profile) IDs")
        groups = {g for g, _ in common}
        result.update(groups=len({g for g, _ in pool}), retained_groups=len(groups),
                      profiles_in_retained_groups=sum(g in groups for g, _ in pool),
                      group_only=group_only, group_shift=group_only - before,
                      profile_shift=restricted - group_only)
        stages = [("groups", before, group_only), ("profiles", group_only, restricted)]
    if neutral is not None:
        if not math.isfinite(neutral):
            raise ValueError("invalid neutral contrast")
        stages.append(("adjustment", restricted, after))
        result.update(before=before, restricted=restricted, after=after, neutral=neutral,
                      reversals=[name for name, x, y in stages if min(x, y) < neutral < max(x, y)])
    return result


def coverage(table, expected, replayed, *, required, available):
    """Use keys of rows actually compared. Report missing inputs even if counts match."""
    full, checked = unique(expected), unique(replayed)
    missing = sorted(set(required) - set(available))
    if not full or not checked <= full:
        raise ValueError(f"{table}: empty baseline or unexpected keys")
    return dict(table=table, checked=len(checked), total=len(full), missing=missing,
                status="complete" if checked == full and not missing else "partial")


def replay_blocks(expected, regenerated):
    """Compare setting ID → SHA-256 maps. Include only newly generated blocks in the second."""
    if not expected or not regenerated.keys() <= expected.keys():
        raise ValueError("empty baseline or unexpected block")
    for blocks in (expected, regenerated):
        if any(not isinstance(h, str) or not re.fullmatch("[0-9a-f]{64}", h)
               for h in blocks.values()):
            raise ValueError("expected lowercase SHA-256 hex digests")
    missing = [key for key in expected if key not in regenerated]
    changed = [key for key in regenerated if regenerated[key] != expected[key]]
    status = "mismatch" if changed else "partial" if missing else "complete"
    return dict(status=status, missing=missing, changed=changed)


def replay_tables(expected, regenerated, *, delimiter="\t"):
    """Audit raw bytes for every fresh table. Classify only byte matches by content."""
    if not regenerated.keys() <= expected.keys():
        raise ValueError("unexpected table")
    digests = {}
    kinds = ("empty", "header_only", "populated")
    groups = {name: [] for name in kinds}
    for key, path in regenerated.items():
        try:
            stream = Path(path).open("rb")
        except FileNotFoundError:
            continue  # replay_blocks reports the missing ID
        with stream:
            digest = hashlib.sha256()
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
            digests[key] = digest.hexdigest()
            if digests[key] != expected[key]:
                continue
            stream.seek(0)
            with TextIOWrapper(stream, encoding="utf-8-sig", newline="") as text:
                rows = (row for row in csv.reader(text, delimiter=delimiter, strict=True)
                        if any(cell.strip() for cell in row))
                count = len(list(islice(rows, 2)))
                groups[kinds[count]].append(key)
    return dict(byte_check=replay_blocks(expected, digests), **groups)


def _add_finding_id(ids, path, ident):
    if not isinstance(ident, str) or not ident.strip():
        raise ValueError(f"{path}: missing finding ID")
    ident = ident.strip()
    if ident in ids:
        raise ValueError(f"{path}: duplicate finding ID {ident} in {ids[ident]}")
    ids[ident] = path


def check_new_findings(planned, existing):
    """Check (path, ID) pairs against existing card paths before creating any files."""
    ids, targets = {}, set()
    for path in existing:
        _add_finding_id(ids, path, json.loads(path.read_text(encoding="utf-8"))["id"])
    for path, ident in planned:
        target = path.resolve()
        if path.is_symlink() or target.exists() or target in targets:
            raise ValueError(f"{path}: finding path already used")
        targets.add(target)
        _add_finding_id(ids, path, ident)
    return len(targets)


def check_findings(paths):
    """Check all batch IDs and active evidence before staging. The graph owns edges."""
    from scientific_graph_sources import PMID, evidence_sets
    ids, active = {}, 0
    for path in paths:
        row = json.loads(path.read_text(encoding="utf-8"))
        _add_finding_id(ids, path, row["id"])
        if row.get("withdrawn") or row.get("superseded_by"):
            continue
        active += 1
        evidence_sets(row, path)
        src = path.with_name(row["source"])
        if src.is_symlink() or src.suffix != ".md":
            raise ValueError(f"{path}: expected sibling Markdown source")
        blob = subprocess.check_output(["git", "hash-object", "--", src.name],
                                       cwd=src.parent, text=True).strip()
        line = row["line"]
        body = src.read_text(encoding="utf-8")
        lines = body.splitlines()
        if (row["source_blob"] != blob or type(line) is not int
                or not 1 <= line <= len(lines) or not lines[line - 1].strip()):
            raise ValueError(f"{path}: stale source or locator")
        if "pmid" in row:
            pmid = row["pmid"]
            if not isinstance(pmid, str) or len(pmid) > 600 or not pmid.strip().isascii():
                raise ValueError(f"{path}: invalid PMID")
            if pmid.strip() not in PMID.findall(body):
                raise ValueError(f"{path}: declared PMID missing in {src.name}")
    return active


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=check_findings.__doc__)
    parser.add_argument("records", type=Path, nargs="+")
    try:
        print(f"{check_findings(parser.parse_args().records)} active findings checked locally")
    except (OSError, KeyError, TypeError, ValueError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))
