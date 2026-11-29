"""Recompute WWOX RNA panel for carbonic anhydrase and bicarbonate handling."""

import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sodium_benzoate"))
from coagonist_screen import bulk_panel, nuclei_panel, tsv


GENES = (
    "Car2", "Car4", "Car7", "Car12", "Car14", "Slc4a3", "Slc4a4", "Slc4a7",
    "Atp2b1", "Atp2b2", "Slc12a5", "Slc12a2", "Grin1", "Grin2a", "Grin2b",
)

HUMAN_GENES = ("CA2", "CA4", "CA7", "CA12", "CA14", *(gene.upper() for gene in GENES[5:]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    tsv(args.output / "bulk.tsv", "model accession gene ctrl_n ko_n ctrl_positive ko_positive ctrl_mean ko_mean log2_delta omit_min omit_max mapping".split(), bulk_panel(args.files, GENES, human_panel=HUMAN_GENES))
    tsv(args.output / "nuclei.tsv", "pool cell_class gene nuclei all_UMI gene_UMI CPM".split(), nuclei_panel(args.files, GENES))


if __name__ == "__main__":
    main()
