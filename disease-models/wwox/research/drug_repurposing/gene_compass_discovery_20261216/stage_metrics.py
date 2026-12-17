"""Apply the frozen post-selection outcome, in parallel with the original screen."""

import marker_axes as ma

PANELS = {"late5": "KLK6 ERMN OPALIN MAL FA2H", "shared4": "ERMN OPALIN MAL FA2H"}
CORE = "MBP PLP1 MAG MYRF CNP"
LINEAGE = "SOX10 OLIG1 OLIG2"


def measure(idx, x, arms, paired):
    mode = "four" if len(arms) == 4 else "reference"
    take = sum(arms, [])
    assert len(set(take)) == len(take)
    columns = {str(j): i for i, j in enumerate(take)}
    rows = []
    for group, arm in enumerate(arms):
        for slot, j in enumerate(arm):
            unit = paired[group][slot] if isinstance(paired, list) else (slot if paired else j)
            rows.append((str(j), str(unit), ma.GROUPS[mode][group]))
    out = {"cohort_type": mode, "cohort_sizes": "/".join(str(len(v)) for v in arms)}
    for label, genes in PANELS.items():
        sets = ma.panels(CORE.split(), LINEAGE.split(), genes.split())
        data = {g: x[idx[g], take] for g in (genes + " " + LINEAGE).split() if g in idx}
        status = []
        for r in ma.coordinated(data, columns, rows, mode, sets):
            axis = "relative" if r["axis"] == "state_minus_lineage" else "raw"
            prefix = label + "_" + axis + "_"
            for k in (
                "status",
                "missing",
                "drug_shift",
                "drug_shift_lo",
                "drug_shift_hi",
                "baseline",
                "baseline_hi",
                "reference_shift",
                "interaction",
                "interaction_lo",
                "distance_gain",
                "distance_gain_lo",
            ):
                out[prefix + k] = r.get(k, "NA")
            if r["status"] != "observed":
                status.append(None)
            else:
                ok = r["drug_shift"] >= 0.25 and r["drug_shift_lo"] > 0
                if mode == "four":
                    ok = (
                        ok
                        and r["baseline"] <= -0.25
                        and r["baseline_hi"] < 0
                        and r["interaction_lo"] > 0
                        and r["distance_gain_lo"] > 0
                    )
                status.append(bool(ok))
        out[label + "_pattern"] = (
            "unavailable"
            if None in status
            else (
                "both"
                if all(status)
                else "raw_only"
                if status[0]
                else "relative_only"
                if status[1]
                else "neither"
            )
        )
    return out
