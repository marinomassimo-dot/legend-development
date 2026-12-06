"""ADV-564: does 'no interneuron AP-number difference' in Breton 2021 S4 b1/b2 depend on what the bars are?
Input: values read from S4 (image4.tiff) b1 and b2 by the ADV-291 blind reader (table as delivered,
VERIFIER_REPORT_AS_DELIVERED_ADV291.txt); this window's by-eye spot reads agree within about 2 Hz.
Cells: S-CTL (S-WT + S-HT) n = 5 cells / 4 animals; S-KO n = 6 / 5 (Table 1). Unit of the test: cell (animals not separable).
Reading A: bars = SEM.  Reading B: bars = SD.  Welch t, two-sided p from the t distribution (scipy-free: numeric integration)."""
import math
def t_sf(t, df, n=20000):
    # two-sided p via numeric integral of Student t density
    c = math.gamma((df+1)/2)/(math.sqrt(df*math.pi)*math.gamma(df/2))
    a = abs(t); hi = a + 60.0; h = (hi-a)/n; s = 0.0
    f = lambda x: c*(1+x*x/df)**(-(df+1)/2)
    s = f(a)+f(hi)
    for i in range(1, n): s += (4 if i % 2 else 2)*f(a+i*h)
    return 2*s*h/3
b1 = {40:(10,10,0,0),60:(21,18,8.5,8),80:(32,24,11,9.5),100:(41,29,19,10),120:(51,36,33,13),140:(59,41,43,16),160:(70,46,57,19),
      180:(79,52,69,22),200:(87,55,83,23),220:(95,58,98,24),240:(98,58,114,26),260:(109,67,127,29),280:(118,70,140,31)}
b2 = {20:(14,9.5,18,6.5),40:(29,16,36,7),60:(41,22,52,9),80:(52,26,64,11),100:(64,32,76,13),120:(74,37,93,17),140:(82,42,106,19)}
nC, nK = 5, 6
def welch(mc, bc, mk, bk, reading):
    if reading == 'SEM': sc, sk = bc, bk
    else: sc, sk = bc/math.sqrt(nC), bk/math.sqrt(nK)
    se2 = sc*sc+sk*sk
    if se2 == 0: return None
    t = (mk-mc)/math.sqrt(se2)
    df = se2**2/((sc**4)/(nC-1)+(sk**4)/(nK-1))
    return t, df, t_sf(t, df)
for name, d in (('b1 raw current', b1), ('b2 from rheobase', b2)):
    print('##', name, ' columns: pA | CTL mean | KO mean | KO-CTL | Welch t, df, p if bars=SEM | same if bars=SD')
    for x, (mc, bc, mk, bk) in d.items():
        a = welch(mc, bc, mk, bk, 'SEM'); b = welch(mc, bc, mk, bk, 'SD')
        f = lambda r: 'n/a' if r is None else 't=%.2f df=%.1f p=%.2f' % r
        print(x, mc, mk, round(mk-mc, 1), '|', f(a), '|', f(b))
# detectable difference at 80 percent power, alpha 0.05, two-sided, for b2 140 pA under each reading
for reading in ('SEM', 'SD'):
    mc, bc, mk, bk = b2[140]
    sdc, sdk = (bc*math.sqrt(nC), bk*math.sqrt(nK)) if reading == 'SEM' else (bc, bk)
    sp = math.sqrt(((nC-1)*sdc**2+(nK-1)*sdk**2)/(nC+nK-2))
    mde = (2.262+0.883)*sp*math.sqrt(1/nC+1/nK)   # t(0.975, df 9) + t(0.80, df 9)
    print('b2 140 pA, bars read as', reading, ': pooled SD %.0f Hz; minimum detectable difference about %.0f Hz (control mean %d Hz)' % (sp, mde, mc))
