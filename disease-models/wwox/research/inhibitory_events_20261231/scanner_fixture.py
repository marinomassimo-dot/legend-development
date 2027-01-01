"""Offline smoke input for the two scanner checks. No study data or network."""
import argparse
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

# Fixed arbitrary strings. Both independent prefixes lead to the same final word.
TAIL = "AGTCTATCGAGGTACTCCTGTAGCATGACACTAGCCGAATC"
PREFIX = {"A": "CTAGTGTACGACCTGTACAG", "C": "GGACTTCATACGTAGCGCTT"}


def run_check(source, check):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path, nargs="?",
                        help="Replay a prepared scan and accepted.tsv. Omit for a synthetic offline check.")
    args = parser.parse_args()
    if args.cache is not None:
        check(args.cache)
        print("PASS original cache replay")
        return

    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        binary = folder / "scan"
        subprocess.run(["g++", "-std=c++17", Path(__file__).with_name(source),
                        "-lz", "-o", binary], check=True)
        words = {"AC": TAIL}
        for arm, prefix in PREFIX.items():
            words[arm + "out"] = prefix + TAIL[:21]
            words[arm] = prefix[-10:] + TAIL[:31]
        panel = folder / "accepted.tsv"
        panel.write_text("".join(f"GABBR1:splice{k}\t{word}\n" for k, word in words.items()))
        check(folder)
        print("PASS synthetic offline")
