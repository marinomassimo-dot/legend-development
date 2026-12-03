import math
c = math.ceil
Rc = 0.406
grid = [Rc - 0.10, Rc - 0.07, Rc, Rc + 0.07, Rc + 0.10]
print("A1")
for s, b, v, w in [(40, 0.870, 0.423, 1.355), (50, 0.907, 0.408, 1.223), (100, 0.994, 0.406, 1.293)]:
    print(s, "block/base=%.4f washout/base=%.4f" % (v / b, w / b))
print("A2 B=(1-r)/(1-Rc)")
for R in grid:
    for r in (0.3, 0.5, 0.7):
        B = (1 - r) / (1 - R)
        print("Rc=%.3f r=%.1f B=%.4f%s" % (R, r, B, " >1 NOT REACHABLE" if B > 1 else ""))
print("A3 r=1-B(1-Rc)")
for R in grid:
    for B in (0.25, 0.5, 0.75, 1.0):
        print("Rc=%.3f B=%.2f r=%.4f" % (R, B, 1 - B * (1 - R)))
f = 0.114 / 0.458
print("A4 f=%.4f" % f)
for r in (0.3, 0.5, 0.7, 0.406):
    print("r=%.3f r_fc=%.4f" % (r, (r - f) / (1 - f)))
y = 42 / 24
bf = 36 / 42
print("yield=%.4f burst=%.4f" % (y, bf))
def ks(n): return c(n / bf)
def an(k): return c(k / y)
print("B1")
for n in (11, 22, 4):
    k = ks(n); tot = k * 22; a = an(tot)
    print("n=%d KO/arm-level=%d total22=%d animals=%d | primary: one slice per arm-level per animal -> animals=%d, slices/animal=22, mult=%.2f | alt total/animals=%.2f mult=%.2f" % (n, k, tot, a, k, 22 / y, tot / a, tot / a / y))
print("B2")
for n in (11, 22, 4):
    row = []; t = 0
    for L in (5, 6, 4):
        k = ks(n) * L; row.append((k, an(k))); t += k
    print(n, row, "total slices", t, "sum of stage animals", sum(a for _, a in row), "animals(total slices)", an(t))
print("B3")
for n in (11, 22):
    k = ks(n) + 4 * ks(4); print(n, "KO slices", k, "animals", an(k))
print("B4", 5 * 22, "to", 5 * 61, "min")
print("B5")
own = 6 + 18 + 33; lg = 3 * 33
print("per compound own", own, "largest", lg)
for nm, s in (("own", own * 2), ("largest", lg * 2)):
    print(nm, "2 compounds slices", s, "animals", an(s))
for cells in (2, 3):
    e = 3 * 2 * cells; print("cells/type", cells, "slice-exposures/animal", e, "mult %.2f" % (e / y))
