"""Legacy reference assay coverage only. Keep the 218 out of the discovery inventory."""

import sys
from pathlib import Path
import numpy as np
from project import write
from inverse import matrix
from stage_metrics import PANELS, LINEAGE


def run(folder, out):
    out.mkdir(exist_ok=True, parents=True)
    _, _, _, doses, veh, _, idx, cpm, _, _ = matrix(folder)
    assert len(doses) == 218 and len(veh) == 9
    selected = sorted(set((" ".join(PANELS.values()) + " " + LINEAGE).split()))
    expressed = set()
    stats = []
    for g in selected:
        observed = np.array([cpm[idx[g], j] for j in veh]) if g in idx else None
        valid = observed is not None and np.median(observed) >= 1
        if valid:
            expressed.add(g)
        stats.append(
            dict(
                gene=g,
                n=len(veh),
                measured=int(g in idx),
                eligible=int(valid),
                median=np.median(observed) if observed is not None else "NA",
                detected=int(sum(observed >= 1)) if observed is not None else "NA",
            )
        )
    write(out, "historical_detection", stats)
    for label, seq in PANELS.items():
        missing = set((seq + " " + LINEAGE).split()) - expressed
        if not missing:
            raise ValueError(f"{label} now meets coverage. Re-evaluate the archived inputs.")
        print(label, "unavailable", sorted(missing))


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
