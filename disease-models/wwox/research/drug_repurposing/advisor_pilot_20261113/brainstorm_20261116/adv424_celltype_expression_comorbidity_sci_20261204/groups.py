import json, re, sys
d = json.load(open(sys.argv[1]))
out = sys.argv[2]
G = {}
def add(g, dsid): G.setdefault(g, []).append(dsid)
brainstem = re.compile(r"pons|pontine|medulla oblong|nucleus of medulla|raphe|locus|reticular|inferior olivary|vestibular|tegment|periaqueductal|brain stem|brainstem", re.I)
hb_rows = []
for c in d:
    n = c["name"]
    for ds in c["datasets"]:
        org = ds["organism"][0]["label"] if ds["organism"] else ""
        ts = [t["label"] for t in ds["tissue"]]
        i = ds["dataset_id"]
        if n.startswith("Unified comprehensive single-cell atlas of the mouse retina"): add("mouse_retina_unified", i)
        if n.startswith("Single cell atlas of the human optic nerve"): add("human_optic_nerve", i)
        if n.startswith("HypoMap"): add("mouse_hypomap", i)
        if n.startswith("HYPOMAP"): add("human_hypomap", i)
        if n.startswith("Single cell atlas of the human retina"): add("human_retina_atlas", i)
        if n.startswith("A detailed census of cell types in the mouse nervous system"): add("mouse_zeisel_census", i)
        if n.startswith("Human Brain Cell Atlas"):
            if ts == ["hypothalamus"]: add("human_hbca_hypothalamus_only", i)
            hb_rows.append((i, ts))
            if any(brainstem.search(t) for t in ts) and not any(re.search(r"hypothal|Brodmann|cortex|hippo|amygd|thalam|striat|cerebell", t, re.I) for t in ts):
                add("human_hbca_brainstem_only", i)
        if n.startswith("Comprehensive cell atlas of the first-trimester") and ts == ["hypothalamus"]: add("fetal_hypothalamus_only", i)
        if n.startswith("Comprehensive cell atlas of the first-trimester") and ts == ["medulla oblongata"]: add("fetal_medulla_only", i)
        if n.startswith("Comprehensive cell atlas of the first-trimester") and ts == ["pons"]: add("fetal_pons_only", i)
for g, v in G.items():
    open(f"{out}/ids_{g}.txt", "w").write(",".join(v))
    print(g, len(v))
print("HBCA datasets", len(hb_rows))
for i, ts in hb_rows:
    if any(brainstem.search(t) for t in ts):
        print(i[:8], ";".join(ts)[:140])
