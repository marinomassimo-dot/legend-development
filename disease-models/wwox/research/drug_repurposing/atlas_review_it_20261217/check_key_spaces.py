"""Read-only check of three key spaces in the PDH/PDK SCI44 package and of the SCI46/SCI48 D20, N01/N02 chain.
Run from the repository root: python3 -I <this file>. Prints findings; changes nothing."""
import csv, re
R = "disease-models/wwox/research/drug_repurposing/"
def tsv(p): return list(csv.DictReader(open(R + p, encoding="utf-8"), delimiter="\t"))
idm = {r["engine_prop_id"]: r["source_prop_id"] for r in tsv("pdh_pdk_sci44_20261110/engine/id_map.tsv")}
inv = {v: k for k, v in idm.items()}
eng = {r["prop_id"]: r["statement"] for r in tsv("pdh_pdk_sci44_20261110/engine/decisive.tsv")}
out = {r["prop_id"]: r["statement"] for r in tsv("pdh_pdk_sci44_20261110/output/decisive.tsv")}
print("1. Key spaces: engine ids", len(eng), "| output ids", len(out), "| same key with the same text:", sum(1 for k in eng if out.get(k) == eng[k]))
for r in tsv("pdh_pdk_sci44_20261110/engine/comparison.tsv"):
    for col, v in r.items():
        for m in re.finditer(r"see ([A-Z0-9, ]+?)\s*\(([D0-9\-, ]+) here\)", v or ""):
            srcs = re.findall(r"A\dD\d+", m.group(1))
            print("2.", r["row_id"], col, "| source keys", srcs, "| cell says", m.group(2), "| id_map says", [inv.get(s) for s in srcs])
print("3. engine D07 / D08 start:", eng["D07"][:60], "/", eng["D08"][:60])
print("   engine D09 / D10 start:", eng["D09"][:60], "/", eng["D10"][:60])
n01 = [r for r in tsv("nrf2_comparator_sci48_20261112/engine/decisive.tsv") if r["prop_id"] == "N01"][0]["statement"]
print("4. N01 says the two genes were not regulated in wild type:", "not regulated in wild type" in n01)
v19 = [r for r in tsv("generation_it41_20261109/compound_view.tsv") if r["item_id"] == "V19"][0]["counter"]
print("5. V19 counter says '2 of 105 probe sets persisted':", "2 of 105 probe sets persisted" in v19)
d20 = [r for r in tsv("keap1_nrf2_sci46_20261111/engine/decisive.tsv") if r["prop_id"] == "D20"][0]["statement"]
print("6. SCI46 D20 still states abstract depth and unknown knock-out check:", "abstract depth only" in d20, "| supersession marker inside it:", "SCI48" in d20 or "superseded" in d20.lower())
dec = [r for r in open(R + "generation_it43_20261110/compound_decisions_inv08_it44.tsv", encoding="utf-8")][0:10]
print("7. RA839 tier_props in the derived decisions:", [l.split("\t")[3] for l in dec if l.startswith("V19\tRA839")])
