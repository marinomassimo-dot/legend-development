"""One row per drug for inspection. No endpoint scores or clinical ranking."""
from pathlib import Path
import argparse
from inverse import read, ROUTES


def run(folder):
    rows = read(folder/"screen.tsv")
    by_key={(r["compound"], r["route"]):r for r in rows}
    exposure={r["compound"]:r for r in read(folder/"effects.tsv")}
    if len(exposure)!=218 or len(by_key)!=654:
        raise ValueError("incomplete export")
    lines=[
        "# Screen of 218 exposures · Gene Compass",
        "",
        "[Analysis](README.md) · [Thresholds](plan.md) · [All shifts](effects.tsv) · [All gates](screen.tsv)",
        "",
        "Mouse cortical reference cultures, DIV21, 8 h, one library per exposure. Each number is a drug shift relative to the median log expression in nine vehicles, in log2 units. These columns are not comparable scores. The comma-separated alerts indicate a decline below −0.15 in a possible compensation. GPNMB is below the detection rule for this entire comparison.",
        "",
        "The three columns show the median of KCNC1, GAD1 and SLC32A1, the median of five myelin markers and the smaller of ARC and EGR1. A star marks a primary core that passes the global checks. A double star also requires the separate supporting marker test. No result survives the robustness checks. Other flags refer to synaptic or metabolic RNA, early activity genes and stress. A dash means no flag was triggered.",
        "",
        "| Compound and source | Nominal µM | Inhibition | Myelin | Plasticity | Compensation alerts | Other flags |",
        "|---|---:|---:|---:|---:|---|---|",
    ]
    for name in sorted(exposure,key=str.casefold):
        x=exposure[name]
        link="["+name.replace("|","&#124;")+"](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc="+x["gsm"]+")"
        values=[]
        for route in ROUTES:
            r=by_key[name,route]
            marks="★★" if int(r["passes"]) else "★" if int(r["core_guarded"]) else ""
            values.append(format(float(r["core_value"]),"+.2f")+marks)
        flags=[f for f in r["fail"].split(",") if f in ("physiology","activity","stress")]
        lines.append("| "+" | ".join([link,x["nominal_uM"],*values,r["below"],", ".join(flags) or "-"])+" |")
    (folder/"all_218.md").write_text("\n".join(lines)+"\n",encoding="utf-8")


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("folder",type=Path)
    run(cli.parse_args().folder)
