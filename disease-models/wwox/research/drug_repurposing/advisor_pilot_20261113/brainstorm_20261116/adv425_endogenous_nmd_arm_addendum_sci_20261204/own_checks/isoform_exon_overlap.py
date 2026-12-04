#!/usr/bin/env python3
"""ADV-425 own check: which Ensembl protein-coding WWOX transcripts contain the
genomic sites of the RNA brief's endogenous primer pair A (exon 4 forward,
exon 6 reverse), and the exon 5 / exon 4-6 junction layout.

Usage: python3 -I isoform_exon_overlap.py <ensembl_lookup_json>
Input: output of Ensembl REST /lookup/symbol/homo_sapiens/WWOX?expand=1 (GRCh38).
Coordinates of the long transcript exons come from the brief, section 1 and 7
(plus strand, GRCh38 chr16). c. numbering: exon 4 = c.231-409 at 78,114,976-78,115,154;
exon 6 = c.517-605 at 78,386,860-78,386,948.
Pair A: forward c.330-353 (exon 4), reverse c.536-557 (exon 6).
"""
import json
import sys

LONG = {  # exon: (start, end) GRCh38 plus strand, from the brief
    3: (78109778, 78109835),
    4: (78114976, 78115154),
    5: (78164183, 78164289),
    6: (78386860, 78386948),
    7: (78424870, 78425055),
    8: (78432488, 78432752),
}
A_F = (78114976 + (330 - 231), 78114976 + (353 - 231))   # c.330-353
A_R = (78386860 + (536 - 517), 78386860 + (557 - 517))   # c.536-557


def contains(exons, site):
    return any(s <= site[0] and site[1] <= e for s, e in exons)


def main(path):
    data = json.load(open(path))
    print("pair A forward site", A_F, "reverse site", A_R)
    rows = []
    for t in data["Transcript"]:
        if t.get("biotype") != "protein_coding":
            continue
        ex = sorted((x["start"], x["end"]) for x in t["Exon"])
        has = {k: any(s == v[0] and e == v[1] for s, e in ex) for k, v in LONG.items()}
        # junction 4->6 requires exon 4 end then exon 6 start consecutive
        consecutive = {}
        for i in range(len(ex) - 1):
            consecutive[(ex[i], ex[i + 1])] = True
        j45 = ((LONG[4][0], LONG[4][1]), (LONG[5][0], LONG[5][1])) in consecutive
        j56 = ((LONG[5][0], LONG[5][1]), (LONG[6][0], LONG[6][1])) in consecutive
        j46 = ((LONG[4][0], LONG[4][1]), (LONG[6][0], LONG[6][1])) in consecutive
        rows.append((t["id"], t.get("display_name"), t.get("is_canonical"), len(ex),
                     contains(ex, A_F), contains(ex, A_R), has[4], has[5], has[6], has[7], has[8], j45, j56, j46,
                     t.get("Translation", {}).get("length")))
    print("id\tname\tcanonical\tn_exons\tA_F_site\tA_R_site\texon4\texon5\texon6\texon7\texon8\tj4-5\tj5-6\tj4-6(skip)\tprotein_len")
    for r in rows:
        print("\t".join(str(x) for x in r))


if __name__ == "__main__":
    main(sys.argv[1])
