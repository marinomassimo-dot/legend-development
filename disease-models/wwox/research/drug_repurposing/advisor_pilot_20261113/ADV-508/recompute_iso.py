import csv, itertools, sys
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
by = {}
for r in rows:
    by.setdefault(r["model"], []).append(r)
out = {}
for m, rs in by.items():
    ctrl = [r for r in rs if r["arm"] == "control"]
    ko = [r for r in rs if r["arm"] != "control"]
    def frac(r, ins=None, skip=None):
        i = float(r["insert_TPM"]) if ins is None else ins
        s = float(r["skip_TPM"]) if skip is None else skip
        return i / (i + s)
    mc = sum(frac(r) for r in ctrl) / len(ctrl)
    mk = sum(frac(r) for r in ko) / len(ko)
    # leave-one-out
    loo = []
    for k in range(len(rs)):
        sub = rs[:k] + rs[k + 1:]
        c = [r for r in sub if r["arm"] == "control"]; kk = [r for r in sub if r["arm"] != "control"]
        if not c or not kk: continue
        loo.append(sum(frac(r) for r in kk) / len(kk) - sum(frac(r) for r in c) / len(c))
    # adversarial unclassified: add all other_TPM to skip in KO / insert in control (against) or reverse (for)
    def adv(direction):
        def f(r, arm):
            i = float(r["insert_TPM"]); s = float(r["skip_TPM"]); o = float(r["other_TPM"])
            # against contrast: control gets other to insert, KO gets other to skip; for: reverse
            if direction == "against":
                if arm == "control": i += o
                else: s += o
            else:
                if arm == "control": s += o
                else: i += o
            return i / (i + s)
        return sum(f(r, "ko") for r in ko) / len(ko) - sum(f(r, "control") for r in ctrl) / len(ctrl)
    a, b = adv("against"), adv("for")
    # permutation relabel
    n = len(rs); nc = len(ctrl)
    vals = [frac(r) for r in rs]
    obs = mk - mc
    cnt_pos = cnt_abs = tot = 0
    for combo in itertools.combinations(range(n), nc):
        cset = set(combo)
        c = [vals[i] for i in cset]; k = [vals[i] for i in range(n) if i not in cset]
        d = sum(k) / len(k) - sum(c) / len(c)
        tot += 1
        if d >= obs - 1e-12: cnt_pos += 1
        if abs(d) >= abs(obs) - 1e-12: cnt_abs += 1
    print(m, "nctrl", len(ctrl), "nko", len(ko), "ctrl %.4f ko %.4f delta %+.4f" % (mc, mk, obs),
          "LOO %+.4f..%+.4f" % (min(loo), max(loo)), "adv %+.4f..%+.4f" % (a, b),
          "perm splits", tot, "pos>=", cnt_pos, "abs>=", cnt_abs)
