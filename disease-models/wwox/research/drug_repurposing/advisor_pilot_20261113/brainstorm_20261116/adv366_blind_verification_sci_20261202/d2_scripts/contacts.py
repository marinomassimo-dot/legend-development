import sys,numpy as np
atoms=[]
for l in open(sys.argv[1]):
    if l.startswith('ATOM'):
        if l[76:78].strip()=='H': continue
        atoms.append((l[17:20],int(l[22:26]),l[12:16].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])]),float(l[60:66])))
BB={'N','CA','C','O','OXT'}
res={}
for a in atoms: res.setdefault(a[1],[]).append(a)
name={r:v[0][0] for r,v in res.items()}
def pl(lo,hi):
    x=[res[r][0][4] for r in range(lo,hi+1)];return np.mean(x),min(x)
for lo,hi in((388,407),(225,240),(130,140),(1,414)): print('pLDDT',lo,hi,'mean %.2f min %.2f'%pl(lo,hi))
seg=list(range(388,408))
def sel(r,sc): return [a for a in res[r] if (not sc or a[2] not in BB)]
def mind(r,sc):
    A=sel(r,sc); best=(None,None)
    for s in seg:
        for x in A:
            for y in sel(s,sc):
                d=float(np.linalg.norm(x[3]-y[3]))
                if best[0] is None or d<best[0]: best=(d,s)
    return best
def f(d,s): return 'NA (no side chain)' if d is None else '%.2f (to %s%d)'%(d,name[s],s)
def table(rs,label):
    print('##',label)
    for r in rs:
        da,sa=mind(r,False); ds,ss=mind(r,True)
        print(f"{name[r]}{r}\tall-atom {f(da,sa)}\tsidechain {f(ds,ss)}\tpLDDT {res[r][0][4]:.1f}")
table(range(225,241),'225-240'); table(range(130,141),'130-140')
for cut in(4.5,5.0):
    for sc in (False,True):
        print(f'## pairs <= {cut} A, {"side-chain" if sc else "all"} atoms (query residue vs segment 388-407)')
        for r in list(range(225,241))+list(range(130,141)):
            A=sel(r,sc)
            for s in seg:
                B=sel(s,sc)
                d=min([float(np.linalg.norm(x[3]-y[3])) for x in A for y in B],default=9e9)
                if d<=cut: print(f'{name[r]}{r}-{name[s]}{s} {d:.2f}')
