"""Replay untreated WWOX targets with the established bulk RNA workflow."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "thiamine"))
from screen import run


if __name__ == "__main__":
    files, output = map(Path, sys.argv[1:])
    targets = (
        "Slc9a5 Slc9a1 Slc4a8 Prkaa1 Prkaa2 Acaca Acacb Adk "
        "Slc29a1 Slc29a2 Adora1 Atic"
    ).split()
    run(files, target_genes=targets, output=output, missing_value="NA")
