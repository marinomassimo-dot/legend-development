"""Reproduce the roflumilast cAMP signaling RNA comparisons."""

import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sodium_benzoate"))
from coagonist_screen import bulk_panel, nuclei_panel, tsv

GENES = (
    "Pde4a", "Pde4b", "Pde4c", "Pde4d", "Pde7a", "Pde7b", "Pde10a",
    "Adcy1", "Adcy3", "Adcy5", "Adcy8", "Prkaca", "Creb1", "Hcn1",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    tsv(
        args.output / "bulk.tsv",
        "model accession gene ctrl_n ko_n ctrl_positive ko_positive ctrl_mean ko_mean log2_delta omit_min omit_max mapping".split(),
        bulk_panel(args.files, GENES),
    )
    tsv(
        args.output / "nuclei.tsv",
        "pool cell_class gene nuclei all_UMI gene_UMI CPM".split(),
        nuclei_panel(args.files, GENES),
    )


if __name__ == "__main__":
    main()
