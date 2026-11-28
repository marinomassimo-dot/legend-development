"""Replay FFAR, monocarboxylate transport and propionate-disposal RNA contrasts."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "thiamine"))
from screen import run


if __name__ == "__main__":
    held_files, output = map(Path, sys.argv[1:])
    targets = (
        "Ffar2 Ffar3 Slc16a1 Slc16a3 Slc16a7 Pcca Pccb Mcee Mmut "
        "Acss3 Abat Aldh5a1"
    ).split()
    run(held_files, target_genes=targets, output=output, missing_value="NA")
