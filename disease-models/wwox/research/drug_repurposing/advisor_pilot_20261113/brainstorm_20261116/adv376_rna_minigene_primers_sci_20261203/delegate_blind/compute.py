import itertools, re
D = '/home/desktop/.claude/jobs/f1092a3b/tmp/delegate_in/'


def r(n):
    return open(D + n + '.txt').read().strip().upper()


S = {n: r(n) for n in ['in3_3p250', 'ex4', 'in4_5p150', 'in4_3p250', 'ex5', 'in5_5p250', 'in5_3p150', 'ex6',
                       'in6_5p150', 'in7_3p250', 'ex8', 'in8_5p250', 'cds', 'rat_ins2_cdna']}
cds = S['cds']
rat = S['rat_ins2_cdna']
print('len cds', len(cds), 'len rat', len(rat))
for e, (a, b) in {'ex4': (231, 409), 'ex5': (410, 516), 'ex6': (517, 605), 'ex8': (792, 1056)}.items():
    print('CHECK', e, S[e] == cds[a - 1:b], len(S[e]))


def rc(s):
    return s[::-1].translate(str.maketrans('ACGT', 'TGCA'))


P = {'V1': ('CAGCACCTTTGTGGTTCTCA', 'AGAGCAGATGCTGGTGCAG'),
     'V2': ('GCGTGGATTCTTCTACACACCCAT', 'TGCCAAGGTCTGAAGGTCACCT')}


def occ(s, p):
    return [m.start() + 1 for m in re.finditer('(?=' + p + ')', s)]


def exof(p):
    return 'cDNA-exon1' if p <= 43 else 'VEC2' if p <= 244 else 'VEC3'


V = {}
for k, (f, rv) in P.items():
    fo = occ(rat, f)
    ro = occ(rat, rc(rv))
    s = fo[0]
    e = ro[0] + len(rv) - 1
    print(k, 'fwd occ', fo, 'span', s, fo[0] + len(f) - 1, exof(s), '| rev rc', rc(rv), 'occ', ro,
          'span', ro[0], e, exof(ro[0]), exof(e))
    V[k] = e - s + 1
    print('  V =', e, '-', s, '+ 1 =', V[k])
L = {k: len(S[k]) for k in ['ex4', 'ex5', 'ex6', 'ex8']}
print(L)
CONS = {'M1': ['ex5'], 'M2P': ['ex4', 'ex5', 'ex6'], 'E8': ['ex8']}
ALL = {}
for name, ex in CONS.items():
    for k in V:
        res = {}
        for n in range(len(ex) + 1):
            for sub in itertools.combinations(ex, n):
                res['incl ' + '+'.join(sub or ('none',))] = V[k] + sum(L[x] for x in sub)
        print(name, k, 'V', V[k])
        for a, v in res.items():
            print('   ', a, v)
        ALL[(name, k)] = dict(res)
# (c)
e5 = S['ex5']
print('ex5[0]', e5[0])
m = 'A' + e5[1:]
mAG = [i for i in range(len(m) - 1) if m[i:i + 2] == 'AG']
print('mutant ex5', m, len(m), 'AG offsets', mAG)
for i in mAG:
    lost = i + 2
    rem = len(m) - lost
    for k in V:
        m1 = V[k] + rem
        m2 = V[k] + L['ex4'] + rem + L['ex6']
        print('c', k, 'AG@', i, 'lost', lost, 'remaining', rem, 'M1', m1, 'M2P', m2)
        ALL[('M1', k)]['c AG@%d' % i] = m1
        ALL[('M2P', k)]['c AG@%d' % i] = m2
# (d)
i4 = S['in4_3p250']
dAG = [j for j in range(len(i4) - 1) if i4[j:j + 2] == 'AG']
print('in4 AG offsets', dAG)
for j in dAG:
    if j == len(i4) - 2:
        print('d skipped terminal AG at', j)
        continue
    add = len(i4) - (j + 2)
    for k in V:
        m1 = V[k] + L['ex5'] + add
        m2 = V[k] + L['ex4'] + L['ex5'] + add + L['ex6']
        print('d', k, 'AG@', j, 'added', add, 'M1', m1, 'M2P', m2)
        ALL[('M1', k)]['d AG@%d' % j] = m1
        ALL[('M2P', k)]['d AG@%d' % j] = m2
# 3: min difference; whole list and separately for (a)+(b)
for (name, k), res in ALL.items():
    def stats(items):
        vals = sorted(v for _, v in items)
        d = [(b - a, a, b) for a, b in zip(vals, vals[1:])]
        dup = {}
        for lab, v in items:
            dup.setdefault(v, []).append(lab)
        dups = {v: l for v, l in dup.items() if len(l) > 1}
        return (min(d) if d else None), dups
    ab = [(a, v) for a, v in res.items() if not a.startswith(('c ', 'd '))]
    print('MIN', name, k, 'a+b only', stats(ab)[0], 'dups', stats(ab)[1])
    print('MIN', name, k, 'all', stats(list(res.items()))[0], 'dups', stats(list(res.items()))[1])
