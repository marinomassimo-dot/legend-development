import csv,sys
rows=[r for r in csv.DictReader(open(sys.argv[1]),delimiter="\t") if r["model"]=="neuronal_hippocampus"]
def d(rs,direction):
    c=[r for r in rs if r["arm"]=="control"]; k=[r for r in rs if r["arm"]!="control"]
    def f(r,arm):
        i=float(r["insert_TPM"]);s=float(r["skip_TPM"]);o=float(r["other_TPM"])
        if direction=="against":
            if arm=="c": i+=o
            else: s+=o
        else:
            if arm=="c": s+=o
            else: i+=o
        return i/(i+s)
    return sum(f(r,"k") for r in k)/len(k)-sum(f(r,"c") for r in c)/len(c)
vals=[]
for k in range(len(rows)):
    sub=rows[:k]+rows[k+1:]
    for dr in ("against","for"): vals.append(d(sub,dr))
print("combined LOO x adversarial: %+.4f .. %+.4f"%(min(vals),max(vals)))
