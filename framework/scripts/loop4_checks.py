"""Small opt-in checks for Loop 4. See framework/protocols/loop4_feedback.md."""
import argparse
import json
import math
from pathlib import Path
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


def unique(keys):
    items = list(keys)
    if len(set(items)) != len(items):
        raise ValueError("duplicate key, check reuse and the unit of analysis")
    return set(items)


def selection(original, kept, adjusted, *, before, restricted, after):
    """Estimate differences on the supplied scale. Keep unit IDs explicit."""
    pool, common = unique(original), unique(kept)
    if not common or not common <= pool or unique(adjusted) != common:
        raise ValueError("adjustment requires the same retained units")
    if not all(math.isfinite(x) for x in (before, restricted, after)):
        raise ValueError("missing estimate")
    return dict(total=len(pool), retained=len(common), attrition=restricted - before,
                adjustment=after - restricted)


def coverage(table, expected, replayed, *, required, available):
    """Use keys of rows actually compared. Report missing inputs even if counts match."""
    full, checked = unique(expected), unique(replayed)
    missing = sorted(set(required) - set(available))
    if not full or not checked <= full:
        raise ValueError(f"{table}: empty baseline or unexpected keys")
    return dict(table=table, checked=len(checked), total=len(full), missing=missing,
                status="complete" if checked == full and not missing else "partial")


def check_findings(paths):
    """Check local active records before staging. Full graph validation still owns edges."""
    from scientific_graph_sources import evidence_sets
    ids = set()
    for path in paths:
        row = json.loads(path.read_text(encoding="utf-8"))
        if row.get("withdrawn") or row.get("superseded_by"):
            continue
        evidence_sets(row, path)
        if row["id"] in ids:
            raise ValueError(f"{path}: duplicate finding ID")
        ids.add(row["id"])
        src = path.with_name(row["source"])
        if src.is_symlink() or src.suffix != ".md":
            raise ValueError(f"{path}: expected sibling Markdown source")
        blob = subprocess.check_output(["git", "hash-object", "--", src.name],
                                       cwd=src.parent, text=True).strip()
        line = row["line"]
        body = src.read_text(encoding="utf-8").splitlines()
        if (row["source_blob"] != blob or type(line) is not int
                or not 1 <= line <= len(body) or not body[line - 1].strip()):
            raise ValueError(f"{path}: stale source or locator")
    return len(ids)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=check_findings.__doc__)
    parser.add_argument("records", type=Path, nargs="+")
    try:
        print(f"{check_findings(parser.parse_args().records)} active findings checked locally")
    except (OSError, KeyError, TypeError, ValueError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))
