import sys, itertools, statistics
sys.path.insert(0, "/home/desktop/.claude/jobs/9fc6c190/tmp")
import xlsx_min
sh = xlsx_min.load("/home/desktop/.claude/jobs/9fc6c190/tmp/fig/wb.xlsx")
rows = [c for rn, c in sh["Seizure_parameter"] if rn >= 5 and c.get("A")]
def animal_means(group, coding):
    d = {}
    for c in rows:
        if c["B"] == group and int(c["D"]) == coding:
            try: d.setdefault(c["A"], []).append(float(c["E"]))
            except ValueError: pass
    return {a: sum(v)/len(v) for a, v in d.items() if v}
for coding, name in ((1, "HPD freq"), (2, "HVSW freq")):
    F = animal_means("Fenfluramine", coding); V = animal_means("Vehicle fenfluramine", coding)
    print(name, "n fen", len(F), "n veh", len(V), "animals with >0: fen", sum(1 for x in F.values() if x>0), "veh", sum(1 for x in V.values() if x>0))
    fv, vv = list(F.values()), list(V.values())
    diff = statistics.mean(vv) - statistics.mean(fv)
    print("  mean veh", round(statistics.mean(vv),3), "mean fen", round(statistics.mean(fv),3), "diff(veh-fen)", round(diff,3))
    allv = fv + vv; n = len(fv); obs = abs(diff); cnt = tot = 0
    for idx in itertools.combinations(range(len(allv)), n):
        s = set(idx); a = [allv[i] for i in s]; b = [allv[i] for i in range(len(allv)) if i not in s]
        tot += 1
        if abs(statistics.mean(b) - statistics.mean(a)) >= obs - 1e-12: cnt += 1
    print("  exact permutation two-sided p", cnt, "/", tot, "=", round(cnt/tot,4))
    # leave one out
    res = []
    for k, x in V.items():
        rest = [y for kk, y in V.items() if kk != k]
        res.append((k, round(statistics.mean(rest) - statistics.mean(fv), 3), round((statistics.mean(rest)-statistics.mean(fv))/diff, 3)))
    print("  omit one vehicle animal: (id, diff, ratio to full)", res)
    res = []
    for k, x in F.items():
        rest = [y for kk, y in F.items() if kk != k]
        res.append((k, round(statistics.mean(vv) - statistics.mean(rest), 3), round((statistics.mean(vv)-statistics.mean(rest))/diff, 3)))
    print("  omit one fen animal:", res)
