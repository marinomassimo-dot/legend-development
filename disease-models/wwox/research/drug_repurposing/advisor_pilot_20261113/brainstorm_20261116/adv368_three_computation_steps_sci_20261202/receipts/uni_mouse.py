import json, urllib.request
UA = {"User-Agent": "generic-research-client/1.0"}
def get(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read())
for acc in ("Q91WL8", "Q9WVK1"):
    try:
        u = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json")
    except Exception as e:
        print(acc, "ERR", repr(e)[:100]); continue
    print("==", acc, u.get("uniProtkbId"), u["organism"]["scientificName"], "entryVersion", u["entryAudit"]["entryVersion"])
    for c in u.get("comments", []):
        if c["commentType"] == "SUBCELLULAR LOCATION":
            for t in c.get("note", {}).get("texts", []):
                print(" note:", t["value"][:300], [ (e.get("source"), e.get("id"), e["evidenceCode"]) for e in t.get("evidences", [])])
            for sl in c.get("subcellularLocations", []):
                print(" loc:", sl["location"]["value"], [(e.get("id"), e["evidenceCode"]) for e in sl["location"].get("evidences", [])])
    for f in u.get("features", []):
        if f["type"] == "Region" and "mito" in f.get("description", "").lower():
            print(" feature:", f["location"], f["description"], [(e.get("source"), e.get("id"), e["evidenceCode"]) for e in f.get("evidences", [])])
