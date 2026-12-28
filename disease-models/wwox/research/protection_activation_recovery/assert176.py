"""Cross-check aggregate tables and the overlap with cycle 175. Run in this directory."""
from pathlib import Path
import csv
from math import isclose

HERE = Path(__file__).parent


def read(name):
    with (HERE/(name+".tsv")).open() as fh:
        return list(csv.DictReader(fh,delimiter="\t"))


def close(x,y):
    assert isclose(float(x),float(y),abs_tol=3e-6,rel_tol=3e-5), (x,y)


def run():
    route = read("route176")
    assert len(route)==114
    old = {(v["class"],v["bins"],v["gene"]):v for v in read("branch175")
           if v["mode"]=="state" and v["shared"] in ("PV_Glut","Fast_Pyr")}
    overlap = 0
    for v in route:
        key = (v["class"],v["bins"],v["gene"])
        if key in old:
            close(old[key]["fold"],v["aggregate_fold"])
            assert v["nT"] == old[key]["nT"]
            overlap+=1
        if v["positive_cpm_fold"]!="NA":
            close(float(v["detection_fold"])*float(v["positive_cpm_fold"]),v["aggregate_fold"])
    assert overlap>=60
    joint = read("joint176")
    for v in joint:
        assert sum(int(v[c]) for c in ["both_lower","Gclm_lower_only","partner_lower_only","both_higher","ties"])==int(v["mice"])
    centered = {(v["study"],v["scope"],v["marker"]):v["median_fold"] for v in read("center176")}
    tested = 0
    for v in read("tissue176"):
        a,b = [(v["study"],v["scope"],v[k]) for k in ["numerator","denominator"]]
        if a in centered and b in centered and "NA" not in (centered[a],centered[b]):
            close(float(centered[a])/float(centered[b]),v["ratio"])
            tested+=1
    assert tested>100
    raw = {(v["group"],v["gene"]):v for v in read("glia176") if v["bins"]=="1" and v["hits"]=="2"}
    for v in read("omit176"):
        if v["removed"]=="none":
            base = raw[v["group"],v["gene"]]
            close(v["mean_fold"],base["ratio"])
            for k in ["umiC","umiK","nC","nK"]:
                assert base[k]==v[k]
    print(f"PASS {overlap} cycle 175 comparisons, {len(joint)} joint profiles, {tested} scale checks and pooled support")


if __name__=="__main__":
    run()
