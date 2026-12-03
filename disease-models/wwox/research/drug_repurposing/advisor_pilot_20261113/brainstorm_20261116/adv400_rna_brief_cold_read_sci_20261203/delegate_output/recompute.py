from decimal import Decimal as D
c = lambda a, b: b - a + 1
print("M2", 179+150+250+107+250+150+89, "M1", 250+107+250, "M2'", 250+(179+150+250+107+250+150+89)+150, "ex8", 250+265+250)
print("coords", c(78114976,78115154), c(78115155,78115304), c(78163933,78164182), c(78164183,78164289), c(78164290,78164539), c(78386710,78386859), c(78386860,78386948), c(78114726,78114975), c(78386949,78387098), c(78432238,78432487), c(78432488,78432752), c(78432753,78433002))
print("introns", 78164182-78115155+1, 78386859-78164290+1)
print("c.953", 78432488+953-792)
print("exon lens", c(173,230), c(231,409), c(410,516), c(517,605), c(606,791), c(792,1056), c(78109778,78109835), c(78424870,78425055))
lost = {'normal':0,'5':107,'4':179,'6':89,'45':286,'56':196,'456':375,'c412':2,'c427':17,'c468':58}
for nm, (a, b) in {'A':(330,557),'B':(175,641),'L':(38,1172)}.items():
    base = c(a, b); print(nm, base, {k: base-v for k, v in lost.items()})
ins = (66,82,100,145,185,188,195,227)
print("intron4 A", [228+x for x in ins], "B", [467+x for x in ins], "mod3", [x % 3 for x in ins])
print("V1", 360-139+1, "V2", 300-192+1, "joint F1", 158+86, "joint F2", 215+29, "R1gap", 342-245, "R2gap", 279-245)
cr = {'c412':2,'c427':17,'c468':58,'c480':70,'c486':76,'c491':81,'c494':84,'c509':99,'c512':102}
for V in (222, 109):
    m1 = V+107
    t = {'norm':m1,'skip':V}
    t.update({k: m1-v for k, v in cr.items()}); t.update({'i%d' % i: m1+i for i in ins})
    print("M1", V, t, "dups", len(t)-len(set(t.values())))
    m2 = V+375
    t = {'norm':m2,'5':m2-107,'4':m2-179,'6':m2-89,'45':m2-286,'56':m2-196,'46':m2-268,'456':V}
    t.update({k: m2-v for k, v in cr.items()}); t.update({'i%d' % i: m2+i for i in ins})
    print("M2'", V, t, "dups", len(t)-len(set(t.values())))
    print("ex8", V+265)
s = "CATTGACTTTCCTTTAAACCATAG"; b = s[:-2][-20:]
print(len(s), b, sum(ch in 'CT' for ch in b))
print("NMD", (1056-107)-414)

def rnd(x): return x.quantize(D('0.01'))
def apply(wt, var, series, label):
    wt = [D(x) for x in wt]; var = [D(x) for x in var]
    rng = max(wt)-min(wt)
    L = max(D('0.05'), D(series), 2*rng)
    mean = sum(wt)/len(wt)
    print(label, "L", L, "range", rng, "mean wt", mean, "rounded", rnd(mean))
    for name, mw in (("unrounded mean", mean), ("rounded mean", rnd(mean))):
        d = [v-mw for v in var]
        for tag, dd in (("delta as is", d), ("delta rounded", [rnd(x) for x in d])):
            print("  ", name, tag, [str(rnd(x)) if tag.endswith("rounded") else str(x) for x in dd], "positives", sum(x >= L for x in dd))
apply(['0.02','0.04','0.04'], ['0.08','0.08','0.06'], '0.05', "SET1")
apply(['0.07','0.07','0.07'], ['0.20','0.17','0.12'], '0.10', "SET2")
apply(['0.00','0.02','0.01'], ['0.90','0.90','0.90'], '0.10', "SET3")
print("float", 0.08-0.03, 0.08-0.03 >= 0.05, 1-0.10)
# SET3 f under two readings of denominator
for s_raw, s_corr, cc, n in ((D('0.50'), D('0.60'), D('0.30'), D('0.20')),):
    print("set3 prep raw: f_raw", (s_raw+cc)/(s_raw+cc+n), "f_corr denominators", (s_corr+cc)/(s_corr+cc+n), "mixed", (s_corr+cc)/(s_raw+cc+n))
cons = 2+2+3+2+4
print("constructs min", cons, "with series both", cons+6, "with sibling", cons+8)
print("clones", cons*2, "preps/host", cons*3, "both", cons*3*2, "extra wt masses", 2*2*3*2)
print("series injections", 4*3*3, "correction injections", 5*3, "samples+noRT+mock", cons*3*2*3)
