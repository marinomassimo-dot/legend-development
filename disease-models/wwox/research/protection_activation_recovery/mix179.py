"""Descriptive decomposition in two public GSE158684 pools.
Run from repository root with the pinned inputs. No cell-level inferential tests.
"""
import glia176 as g
from glia176 import np, Path, save, sys, importlib, PANELS, READER

PANEL = ("SLC38A1 SLC38A2 SLC38A3 SLC38A5 SLC7A5 SLC3A2 PHGDH PSAT1 PSPH "
         "SRR SHMT1 SHMT2 SLC1A4 SLC7A10 SLC1A5 ABCC1 GGT1 GGT5").split()


def read():
    spec = importlib.util.spec_from_file_location("public_reader",READER)
    r = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths = r.check_inputs()
    original = g.TARGETS
    try:
        g.TARGETS = PANEL.copy()
        inputs = [g.read(paths,s) for s in ("ctrl","ko")]
    finally:
        g.TARGETS = original
    d = np.concatenate([a for a,_ in inputs])
    k = (np.arange(len(d))>=len(inputs[0][0])).astype(int)
    x = np.concatenate([a for _,a in inputs],axis=1).T
    hits = {}
    i = len(PANEL)
    for group,names in PANELS.items():
        j = i+len(names.split())
        hits[group] = np.sum(x[:,i:j]>0,axis=1)
        i = j
    return d,k,x[:,:len(PANEL)].astype(int),hits


def run(out):
    d,k,x,hits = read()
    m = x/d[:,None]*1e6
    rows,mix,joint = [],[],[]
    for h in (1,2,3):
        flags = np.stack([hits[key]>=h for key in PANELS])
        classes = np.array(list(PANELS))[flags.argmax(0)]
        cls = np.where(flags.sum(0)==1,classes,np.where(flags.sum(0)>1,"Mixed","Other"))
        for bins in [1,5,10]:
            q = np.searchsorted(np.quantile(d,np.arange(1,bins)/bins),d)
            terms = []
            for group in sorted(set(cls)):
                mask = cls==group
                ix = np.flatnonzero(mask)
                c = np.bincount(2*q[mask]+k[mask],minlength=2*bins).reshape(-1,2)
                both = c.min(1)>0
                n = c[both].sum(0)
                if (n==0).any():
                    continue
                support = c.min(1)
                vals = []
                for a in range(2):
                    sub = ix[(k[ix]==a)&both[q[ix]]]
                    w = support[q[sub]]/c[q[sub],a]
                    avg = np.average(m[sub],axis=0,weights=w)
                    vals.append((len(sub),x[sub].sum(0),(x[sub]>0).sum(0),avg))
                    for ga,gb in [("SLC38A2","SLC7A5"),("SLC7A5","SLC3A2"),("PHGDH","PSAT1"),("PHGDH","PSPH")]:
                        pos = (x[sub][:,[PANEL.index(ga),PANEL.index(gb)]]>0)
                        expected = 0
                        for z in np.unique(q[sub]):
                            mat = pos[q[sub]==z]
                            expected += mat.sum(0).prod()/len(mat)
                        joint.append([h,bins,group,a,ga,gb,len(sub),*pos.sum(0),int(pos.all(1).sum()),expected])
                for i,t in enumerate(PANEL):
                    u = [h,bins,group,t,support.sum()]
                    for na,s,p,f in vals:
                        u.extend([na,s[i],p[i],f[i]])
                    num,den = vals[1][-1][i],vals[0][-1][i]
                    rows.append(u+[num/den if den else "NA"])
                for z in np.flatnonzero(both):
                    cells = mask & (q==z)
                    terms.append((c[z],np.stack([m[cells&(k==a)].mean(0) for a in range(2)])))
            sizes = np.stack([a for a,v in terms])
            weights = sizes/sizes.sum(0)
            means = np.stack([v for a,v in terms])
            total = (means*weights[:,:,None]).sum(0)
            state = (weights.mean(1)[:,None]*(means[:,1]-means[:,0])).sum(0)
            comp = ((weights[:,1]-weights[:,0])[:,None]*means.mean(1)).sum(0)
            assert np.allclose(state+comp,total[1]-total[0])
            for i,t in enumerate(PANEL):
                mix.append([h,bins,t,len(terms),*sizes.sum(0),*total[:,i],total[1,i]-total[0,i],state[i],comp[i]])
    save(out/"origin179.tsv","threshold bins group gene support nC countC posC meanC nK countK posK meanK fold",rows)
    save(out/"mixture179.tsv","threshold bins gene strata ctrl mutant meanC meanK delta within composition",mix)
    save(out/"concurrence179.tsv","threshold bins group mutant a b n na nb both independent",joint)


if __name__=="__main__":
    run(Path(sys.argv[1]))
