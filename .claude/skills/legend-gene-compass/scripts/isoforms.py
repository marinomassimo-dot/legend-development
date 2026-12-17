"""Audit transcript assignment and protein sequence compatibility from linear TPM."""
import argparse
import csv
import gzip
import itertools
import json
import math
import sys
from pathlib import Path
from statistics import mean

import matched_controls as mc
from assay import GROUPS, arms_for, compare, design

CODE = dict(zip(map("".join, itertools.product("TCAG", repeat=3)),
                "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"))
NA = "NA"
METRICS = ("baseline", "drug_shift", "distance_gain", "reference_shift", "interaction", "crosses")


def open_text(path):
    return (gzip.open if path.suffix == ".gz" else open)(path, "rt", encoding="utf-8-sig")


def fasta(path):
    with open_text(path) as src:
        head, seq = None, []
        for line in src:
            if line.startswith(">"):
                if head:
                    yield head, "".join(seq)
                head, seq = line[1:].strip(), []
            else:
                seq.append(line.strip().upper())
        if head:
            yield head, "".join(seq)


def required(obj, *fields):
    for field in fields:
        if not isinstance(obj.get(field), str) or not obj[field].strip():
            raise ValueError(f"Missing field {field}")


def profile(base, spec, species):
    required(spec, "gene_id", "protein", "accession", "rationale")
    (head, ref), = fasta(base / spec["protein"])
    taxon = {"mouse": "OX=10090", "human": "OX=9606"}.get(species)
    if taxon and " OX=" in head and taxon not in head.split():
        raise ValueError(f"Protein taxonomy disagrees with {species}")
    key = head.split()[0]
    if key.startswith(("sp|", "tr|")):
        key = key.split("|")[1]
    if key != spec["accession"] or not ref.startswith("M") or set(ref) - set("ACDEFGHIKLMNPQRSTVWY"):
        raise ValueError("Check protein accession and full reference sequence")
    parts, last = [], 0
    for start, end in spec.get("segments", []):
        if not (type(start) is type(end) is int and last < start <= end <= len(ref)):
            raise ValueError("Use ordered, disjoint, 1-based inclusive protein intervals")
        parts.append(ref[start-1:end])
        last = end
    return ref, parts


def contains_orfs(dna, ref, parts, start=None):
    """Check a specified CDS start or screen complete ORFs in spliced sense cDNA."""
    if not dna or set(dna) - set("ACGTN"):
        raise ValueError("Expected sense cDNA")
    if start is not None and (type(start) is not int or start < 1 or dna[start-1:start+2] != "ATG"):
        raise ValueError("Check 1-based CDS start")
    exact = broad = False
    for offset in ([start-1] if start else range(3)):
        aa = "".join(CODE.get(dna[i:i+3], "X") for i in range(offset, len(dna)-2, 3))
        candidates = aa.split("*")[:-1]
        for fragment in candidates[:1] if start else candidates:
            if "M" not in fragment:
                continue
            # A possible start must precede all required segments in the same frame.
            if (fragment == ref if start else fragment.endswith(ref)):
                exact = True
            fragment = fragment[fragment.index("M"):]
            if not parts or "X" in fragment:
                continue
            pos = 0
            for part in parts:
                i = fragment.find(part, pos)
                if i < 0:
                    break
                pos = i + len(part)
            else:
                broad = True
    return exact, exact or broad


def check_windows(rec, sequences, length):
    """Can any contiguous window separate this group from other isoforms of the gene?"""
    for label, classes in (("exact", {"exact"}), ("compatible", {"exact", "segments"})):
        field = label+"_distinct_windows"
        for tx in rec.values():
            tx[field] = NA
        if not length:
            continue
        def windows(t):
            seq = sequences[t]
            for i in range(len(seq)-length+1):
                window = seq[i:i+length]
                if "N" not in window:
                    yield window

        outside = {w for t, tx in rec.items() if tx["sequence_class"] not in classes for w in windows(t)}
        for t, tx in rec.items():
            if tx["sequence_class"] in classes:
                tx[field] = sum(w not in outside for w in windows(t))


def transcripts(base, config):
    specs = config["genes"]
    if not specs or any(g != g.strip().upper() or not g for g in specs):
        raise ValueError("Use distinct uppercase gene symbols")
    profiles = {g: profile(base, p, config["species"]) for g, p in specs.items()}
    ids = {p["gene_id"]: g for g, p in specs.items()}
    if len(ids) != len(specs):
        raise ValueError("Reused gene ID")
    records = {g: {} for g in specs}
    length = config.get("read_length")
    if length is not None and (type(length) is not int or length < 1):
        raise ValueError("Supply a positive integer read length")
    sequences = {}
    for head, seq in fasta(base / config["cdna"]):
        fields = head.split(" description:", 1)[0].split()
        meta = dict(item.split(":", 1) for item in fields[1:] if ":" in item)
        gene = ids.get(meta.get("gene"))
        if not gene:
            if meta.get("gene_symbol", "").upper() in specs:
                raise ValueError("Check ambiguous gene symbol or gene ID version in annotation")
            continue
        tx = fields[0]
        if tx in sequences or meta.get("gene_symbol", gene).upper() != gene:
            raise ValueError(f"Conflicting annotation for {tx}")
        sequences[tx] = seq
        spec = specs[gene]
        required(meta, "transcript_biotype")
        bio = meta["transcript_biotype"]
        start = spec.get("cds_starts", {}).get(tx)
        exact, compatible = contains_orfs(seq, *profiles[gene], start)
        state = ("exact" if exact else "segments" if compatible else "unresolved_coding")
        if bio != "protein_coding":
            state = "excluded_biotype"
        records[gene][tx] = dict(transcript=tx, biotype=bio, sequence_class=state,
                                 start=start or "predicted", nt=len(seq),
                                 resolved=int(tx in spec.get("resolved", [])))
    for gene, rec in records.items():
        spec = specs[gene]
        resolved = spec.get("resolved", [])
        if not isinstance(resolved, list) or len(resolved) != len(set(resolved)):
            raise ValueError("Expected distinct resolved transcript IDs")
        if not rec or (set(resolved) | set(spec.get("cds_starts", {}))) - rec.keys():
            raise ValueError(f"{gene} check exact gene and transcript IDs including versions")
        if resolved:
            required(spec, "assignment_source")
        if spec.get("cds_starts"):
            required(spec, "cds_source")
        check_windows(rec, sequences, length)
    return records


def quantify(path, rows, models):
    wanted = {t: r["nt"] for rec in models.values() for t, r in rec.items()}
    data = {}
    with open_text(path) as src:
        reader = csv.reader(src, delimiter="\t")
        header = next(reader, [])
        geo = header[:3] == ["Name", "Length", "EffectiveLength"]
        samples = header[3:] if geo else header[1:]
        if (not geo and header[:1] != ["transcript"] or len(samples) != len(rows)
                or len(header) != len(set(header))
                or set(samples) != {s for s, _, _ in rows}):
            raise ValueError("Expected linear TPM for exactly the samples in the design")
        indices = [header.index(s) for s, _, _ in rows]
        for row in reader:
            if not row or row[0] not in wanted:
                continue
            t = row[0]
            if t in data or len(row) != len(header) or (geo and int(row[1]) != wanted[t]):
                raise ValueError(f"Duplicate transcript, length mismatch or malformed row {t}")
            vals = [float(row[i]) for i in indices]
            if not all(math.isfinite(x) and x >= 0 for x in vals):
                raise ValueError(f"Invalid linear TPM for {t}")
            data[t] = vals
    missing = wanted.keys() - data.keys()
    if missing:
        raise ValueError(f"Missing {len(missing)} transcript(s), including {min(missing)}. Never fill with zero.")
    return data


def metrics(values, mode, groups, *, linear=False):
    levels = [mean(values[i] if linear else math.log2(1 + values[i]) for i in arm) for arm in groups]
    if mode == "four":
        return compare(0, *levels)
    key = "baseline" if mode == "baseline" else "drug_shift"
    return {key: levels[1] - levels[0]}


def sign(x):
    return 0 if abs(x) < 1e-10 else 1 if x > 0 else -1


def summarize(config, gene, rec, data, rows):
    mode = config["mode"]
    arms = GROUPS[mode]
    columns = {s: i for i, (s, _, _) in enumerate(rows)}
    all_arms = arms_for(rows, columns, arms)
    omissions = [arms_for(rows, columns, arms, u) for u in sorted({u for _, u, _ in rows})]
    spec = config["genes"][gene]
    summary = dict(isoform_source=config["source"], isoform_release=config["release"],
                   isoform_species=config["species"], isoform_context=config["context"],
                   isoform_model=config["model"], isoform_mode=mode, isoform_reference=spec["accession"],
                   isoform_gene_id=spec["gene_id"], isoform_floor=config["floor_tpm"],
                   isoform_read_length=config.get("read_length", NA))
    flags = []
    subsets = {"total": list(rec),
               "exact": [t for t, r in rec.items() if r["sequence_class"] == "exact"],
               "compatible": [t for t, r in rec.items() if r["sequence_class"] in ("exact", "segments")]}
    if any(not r["resolved"] and any(data[t]) for t, r in rec.items()):
        flags.append("assignment_unverified")
    if any(rec[t]["start"] == "predicted" for t in subsets["compatible"]):
        flags.append("predicted_start")
    if any(r["sequence_class"] == "unresolved_coding" and any(data[t]) for t, r in rec.items()):
        flags.append("other_coding_unresolved")
    if not subsets["exact"]:
        flags.append("no_exact_model")
    if not subsets["compatible"]:
        flags.append("no_compatible_model")
    if not all(map(all, omissions)):
        flags.append("incomplete_omissions")
    values, results = {}, {}
    for key, ids in subsets.items():
        vals = [math.fsum(data[t][i] for t in ids) for i in range(len(rows))]
        values[key] = vals
        if key != "total" and any(rec[t][key+"_distinct_windows"] == 0 and any(data[t]) for t in ids):
            flags.append(key+"_no_distinct_window")
        summary[key+"_models"] = len(ids)
        for arm, idx in zip(arms, all_arms):
            summary[f"{key}_{arm}_tpm"] = mean(vals[i] for i in idx) if ids else NA
            n = sum(vals[i] >= config["floor_tpm"] for i in idx)
            summary[f"{key}_{arm}_detected"] = f"{n}/{len(idx)}" if ids else NA
            if ids and 2*n <= len(idx):
                flags.append(f"{key}_sparse_{arm}")
        obs = metrics(vals, mode, all_arms) if ids and any(vals) else {}
        results[key] = obs
        raw = metrics(vals, mode, all_arms, linear=True)
        for k in ("baseline", "drug_shift", "distance_gain", "interaction"):
            if k in obs and sign(raw[k]) != sign(obs[k]):
                flags.append(f"{key}_{k}_scale_sensitive")
        if obs and mode == "four" and obs["crosses"]:
            flags.append(key+"_crosses")
        if obs and mode == "four" and obs["reference_shift"] and abs(obs["reference_shift"]) >= abs(obs["drug_shift"]):
            flags.append(key+"_reference_sensitive")
        if ids and not obs:
            flags.append(key+"_undetected")
        drops = [metrics(vals, mode, a) for a in omissions if all(a) and obs]
        for k in METRICS:
            summary[key+"_"+k] = obs.get(k, NA)
            if k in obs and k != "crosses" and any(sign(m[k]) != sign(obs[k]) for m in drops):
                flags.append(f"{key}_{k}_unstable")
    for a, b in (("total", "compatible"), ("total", "exact"), ("exact", "compatible")):
        for k in ("baseline", "drug_shift", "distance_gain", "interaction", "crosses"):
            if k in results[a] and k in results[b] and sign(results[a][k]) != sign(results[b][k]):
                flags.append(f"{a}_vs_{b}_{k}")
    individual = [metrics(data[t], mode, all_arms) for t in subsets["compatible"]]
    for k in ("baseline", "drug_shift"):
        signs = {sign(m[k]) for m in individual if k in m}
        if {-1, 1} <= signs:
            flags.append("opposing_compatible_"+k)
    if not results["compatible"]:
        state = "unresolved"
    elif any("_vs_" in f for f in flags):
        state = "discordant"
    else:
        state = "limited" if flags else "sequence_concordant"
    summary.update(isoform_status=state, isoform_flags="|".join(flags) or "-")
    return summary, values


def unique_keys(items):
    obj = {}
    for k, v in items:
        if k in obj:
            raise ValueError(f"Duplicate manifest key {k}")
        obj[k] = v
    return obj


def audit(path, *, mode=None, context=None, model=None):
    path = Path(path)
    config = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    required(config, "source", "species", "release", "mode", "model", "context", "design", "cdna", "tpm")
    if (config["mode"] not in GROUPS or (mode and mode != config["mode"])
            or (context and context != config["context"]) or (model and model != config["model"])):
        raise ValueError("Isoform assay mode, context or model mismatch")
    allowed = ("reference",) if config["mode"] == "reference" else ("wwox", "transfer")
    if config["model"] not in allowed:
        raise ValueError("Invalid isoform model for this contrast")
    if config["model"] == "wwox" and config["context"] in ("org", "hip", "ctx", "null", "nestin"):
        expected = "human" if config["context"] == "org" else "mouse"
        if config["species"] != expected:
            raise ValueError(f"Expected {expected} for this WWOX context")
    floor = config.get("floor_tpm")
    if type(floor) not in (int, float) or not 0 < floor < math.inf or not isinstance(config.get("genes"), dict):
        raise ValueError("Supply genes and a finite positive detection floor in TPM")
    base = path.parent
    rows = design(base / config["design"], GROUPS[config["mode"]])
    models = transcripts(base, config)
    data = quantify(base / config["tpm"], rows, models)
    for gene, rec in models.items():
        summary, values = summarize(config, gene, rec, data, rows)
        yield gene, summary, values, rows, rec, data


def add_options(cli):
    cli.add_argument("--isoforms", type=Path, help="Matched transcript assay manifest (see references/isoforms.md)")


def attach(rows, path, mode, *, context=None, model=None, levels=None, units=None):
    """Keep the original assessment intact. Restrict joins to the same assay."""
    blank = dict(isoform_status="unassessed", isoform_flags="gene_level_only",
                 isoform_source=NA, isoform_release=NA, isoform_reference=NA, isoform_gene_id=NA,
                 isoform_floor=NA, isoform_read_length=NA,
                 isoform_model=NA, isoform_mode=NA, isoform_context=NA, isoform_species=NA)
    for subset in ("total", "exact", "compatible"):
        for metric in METRICS:
            blank[subset+"_"+metric] = NA
    for row in rows:
        row.update(blank)
        if row.get("direction") == NA and row.get("drug_shift") == NA:
            row["isoform_flags"] = "no_gene_measurement"
    if not path:
        return
    selected = {row["gene"] for row in rows}
    found = False
    for gene, summary, vals, design_rows, _, _ in audit(path, mode=mode, context=context, model=model):
        if gene not in selected:
            continue
        found = True
        total = [math.log2(1 + x) for x in vals["total"]]
        if levels is not None:
            expected = levels.get(gene)
            if expected is None:
                raise ValueError(f"No matching gene assay for {gene}")
            arm_means = [mean(x for x, (_, _, a) in zip(total, design_rows) if a == arm)
                         for arm in GROUPS[mode]]
            actual = [arm_means[1]-arm_means[0]] if mode == "reference" else arm_means
            if len(expected) != len(actual) or any(abs(x-y) > 1e-5 for x, y in zip(expected, actual)):
                raise ValueError(f"{gene} gene levels disagree with transcript assay")
        if units is not None:
            design0, columns, data = units
            if (set(design_rows) != set(design0) or gene not in data or
                    any(abs(x-data[gene][columns[s]]) > 1e-5 for x, (s, _, _) in zip(total, design_rows))):
                raise ValueError(f"{gene} unit data disagree with transcript assay")
        for row in rows:
            if row["gene"] == gene:
                row.update({k: summary[k] for k in blank})
                direction = row.get("direction")
                baseline = summary["total_baseline"]
                if direction in (-1, 1) and baseline != NA and direction != sign(baseline):
                    row["isoform_flags"] = (row["isoform_flags"].strip("-")+"|anchor_mismatch").lstrip("|")
                    if row["isoform_status"] != "unresolved":
                        row["isoform_status"] = "discordant"
    if not found:
        raise ValueError("No isoform profile matches the reported genes")


def main(args=None, stream=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("manifest", type=Path)
    cli.add_argument("--view", choices=("summary", "transcripts", "units"), default="summary")
    opt = cli.parse_args(args)
    out = []
    for gene, summary, vals, rows, rec, data in audit(opt.manifest):
        common = dict(gene=gene, isoform_reference=summary["isoform_reference"],
                      isoform_source=summary["isoform_source"])
        if opt.view == "summary":
            out.append(dict(gene=gene, **summary))
        elif opt.view == "units":
            for i, (s, u, a) in enumerate(rows):
                out.append(dict(common, sample=s, unit=u, arm=a, **{
                    k+"_tpm": x[i] if summary[k+"_models"] else NA for k, x in vals.items()}))
        else:
            for t, tx in rec.items():
                out.append(common | tx | {"tpm_"+s: x for (s, _, _), x in zip(rows, data[t])})
    mc.write_rows(out, stream or sys.stdout)


if __name__ == "__main__":
    main()
