"""Verify public inputs, optionally obtain them, and replay the study in a fresh directory."""

import argparse
import gzip
import hashlib
import re
import shutil
import subprocess
import sys
import urllib.request

from pathlib import Path

HERE = Path(__file__).resolve().parent
GEO = "https://ftp.ncbi.nlm.nih.gov/geo/"
ENSEMBL = "https://ftp.ensembl.org/pub/"


def url(name):
    if name.endswith(".gene_info.gz"):
        return "https://ftp.ncbi.nlm.nih.gov/gene/DATA/GENE_INFO/Mammalia/" + name
    if name.endswith(".gtf.gz"):
        species, version = name.split(".")[0], name.split(".")[-3]
        return ENSEMBL + f"release-{version}/gtf/{species.lower()}/{name}"
    if name.endswith(".fa.gz"):
        return ENSEMBL + "release-92/fasta/mus_musculus/cdna/" + name
    acc = re.match(r"G(?:SE|SM|PL)\d+", name)[0]
    kind = {"GSE": "series", "GSM": "samples", "GPL": "platforms"}[acc[:3]]
    base = GEO + f"{kind}/{acc[:-3]}nnn/{acc}/"
    if kind == "platforms":
        return base + f"soft/{acc}_family.soft.gz"
    return base + ("matrix/" if name.endswith("series_matrix.txt.gz") else "suppl/") + name


def digest(path):
    check = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024**2), b""):
            check.update(chunk)
    return check.hexdigest()


def acquire(path, sha, fetch):
    if not path.exists() and fetch:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".part")
        uri = url(path.name)
        print("GET", uri, flush=True)
        with urllib.request.urlopen(uri, timeout=150) as resp, tmp.open("xb") as out:
            if path.name.startswith("GPL"):
                with gzip.GzipFile(fileobj=resp) as data:
                    for line in data:
                        if line.startswith(b"!platform_table_begin"):
                            break
                    for line in data:
                        if line.startswith(b"!platform_table_end"):
                            break
                        out.write(line)
                    else:
                        raise ValueError(f"{path.name} missing platform table")
            else:
                shutil.copyfileobj(resp, out)
        if digest(tmp) != sha:
            raise ValueError(f"Different content at {uri}, keep the new public file separate")
        tmp.rename(path)
    if not path.exists() or digest(path) != sha:
        raise ValueError(f"Missing or changed input {path} from {url(path.name)}")


def public(files, src):
    prev = HERE.parent / "pioglitazone_20261215" / "inputs.sha256"
    original = prev.read_text().splitlines()
    for line in original[1:5] + original[8:14]:
        sha, name = line.split()
        ref = (
            files / "reference_ensembl_r92"
            if name.endswith(".fa.gz")
            else files / "geo" / name.split("_")[0]
        )
        yield ref / name, sha
    for manifest in ("inputs", "secondary", "extension", "newchecks", "neural", "control"):
        for line in (HERE / f"{manifest}.sha256").read_text().splitlines():
            sha, name = line.split()
            yield src / name, sha


def replay(files, work):
    def run(name, *args):
        print(name, *args, flush=True)
        subprocess.run([sys.executable, "-B", HERE / (name + ".py"), *args], check=True)

    def go(name, folder, *args):
        run(name, files, work, work / folder, *args)

    go("project", "run1")
    run("nuclei", work, work / "pb")
    for mode in ("baselines", "tdi"):
        go("transfer", "run2", mode)
    go("held", "run2")
    go("challenge", "run2", work / "stress")
    go("extension", "run3")
    go("stages", "run4")
    go("bulk_lineage", "run4")
    go("alternatives", "run5")
    go("glia", "run6")
    go("lineage_drugs", "run6b")
    go("metabolism", "run7", work / "ido")
    for mode in ("prepare", "audit", "normalized", "CPM", "center"):
        go("plates", "run8", work / "ren", mode)
    for mode in ("real", "placebo"):
        go("technical", "calibration", mode)
    go("hdac", "run9")
    go("human", "run10")
    go("timing", "run11")
    go("butylphthalide", "run12")
    go("neural_drugs", "run13")
    go("fumarates", "run14")
    go("calibrate", "run15")
    go("coordinated", "run15")
    run("pool_check", files, work / "run15")
    run("rollup", work)
    run("publish_tables", work)
    run("state_report", work)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, help="Local LEGEND public baseline cache")
    parser.add_argument("src", type=Path, help="Additional public inputs")
    parser.add_argument(
        "--fetch", action="store_true", help="Fetch missing inputs into the two caches"
    )
    parser.add_argument(
        "--work", type=Path, help="New output directory. Omit for verification only."
    )
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O so assertions stay active")
    files, src = args.files.resolve(), args.src.resolve()
    data = list(public(files, src))
    for path, sha in data:
        acquire(path, sha, args.fetch)
    print("verified", len(data), "files", flush=True)
    if args.work:
        work = args.work.resolve()
        work.mkdir(parents=True)
        for path, sha in data:
            if path.parent == src:
                (work / path.name).symlink_to(path)
        replay(files, work)


if __name__ == "__main__":
    main()
