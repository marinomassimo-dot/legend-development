"""Fetch selected UCSC Cell Browser features and metadata for a public mouse study."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
import urllib.request

URL = "https://cells.ucsc.edu/whole-brain-perturb/"
META = "source batch gene_target numRNAUMIs predicted_group neuron_type region_level2".split()
GENES = """Wwox Sarm1 Nmnat2 Slc25a51 Sirt3 Slc6a8 Ckb Ckmt1 Slc16a7 Mpc1 Mpc2
Nmrk1 Nampt Pnp Nadk2 Sdha Mdh2 Snap25 Syt1 Nadsyn1 Naprt""".split()


def get(directory, name, remote=None, pair=None):
    target = directory / name
    if not target.is_file():
        request = urllib.request.Request(remote if remote and remote.startswith("https:") else URL + (remote or name))
        if pair:
            start, size = pair
            request.add_header("Range", f"bytes={start}-{start+size-1}")
        with urllib.request.urlopen(request, timeout=100) as response:
            if pair and response.status != 206:
                raise ValueError("Server did not honor byte range")
            data = response.read()
        if pair and len(data) != size:
            raise ValueError("Incomplete feature")
        target.write_bytes(data)
    print(hashlib.sha256(target.read_bytes()).hexdigest(), name, flush=True)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    directory = parser.parse_args().directory
    directory.mkdir(parents=True, exist_ok=True)
    get(directory, "dataset.json")
    index = json.loads(get(directory, "index.json", "exprMatrix.json").read_text())
    get(directory, "media-3.xlsx", "https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx")
    get(directory, "sex.gz", "metaFields/sex.bin.gz")
    for name in META:
        get(directory, name + ".gz", "metaFields/" + name + ".bin.gz")
    for gene in GENES:
        if gene in index:
            get(directory, gene + ".bin", "exprMatrix.bin", index[gene])
        else:
            print("Feature not indexed", gene, file=sys.stderr)


if __name__ == "__main__":
    main()
