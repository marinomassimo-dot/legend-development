"""State sensitivity. P17 hippocampal nuclei comprise one pool per arm.
Run python3 neuron180.py OUT from root with cycle 176 readers and pinned public inputs.
"""
from mix179 import read, PANEL, np, sys, Path, save
from itertools import combinations

EXTRA = "DCX SOX11 CALB1 PROX1 WFS1 GRIK4 C1QL2 BCL11B NEUROD1 SLC17A6 SNAP25 SYT1 MAP2 SYN1 GRIN1 GRIN2A GRIN2B".split()
FOCUS = "SRR PHGDH SLC38A2 SLC7A5 SLC38A1 SLC1A4 SLC7A10 SLC6A9".split()
SYN = ["SYN1","MAP2","SNAP25","SYT1"]
PANEL.extend(EXTRA+["SLC6A9"])


def prepare():
    d,k,x,hits = read()
    a = {name:x[:,j] for j,name in enumerate(PANEL)}
    assert len(a)==x.shape[1]
    masks = {}
    for key in ["Exc","Inh"]:
        off = np.sum([h>=2 for g,h in hits.items() if g!=key],axis=0)
        for t in (2,3):
            masks[key+str(t)] = (hits[key]>=t)&(off==0)
    return d,k,a,hits,masks


def match(k,d,mask,levels,bins,minimum):
    ix = np.flatnonzero(mask)
    q = np.searchsorted(np.quantile(d[ix],np.arange(1,bins)/bins),d[ix])
    u = q
    for v in levels:
        u = u*(v.max()+1)+v[ix]
    st = np.unique(u,return_inverse=True)[1].ravel()
    ct = np.bincount(2*st+k[ix],minlength=2*(st.max()+1)).reshape(-1,2)
    support = ct.min(1)
    w = support[st]/ct[st,k[ix]]
    ok = support[st]>=minimum
    return ix[ok],w[ok],st[ok]

def run(out):
    d,k,a,hits,masks = prepare()
    state = [(a["DCX"]+a["SOX11"]>0),a["CALB1"]>0,a["PROX1"]>0,a["WFS1"]>0,a["GRIK4"]>0,a["C1QL2"]>0,a["NEUROD1"]>0]
    state = [s.astype(int) for s in state]
    states = "immature calb prox1 wfs1 grik4 c1ql2 neurod1".split()
    output,stress = [],[]
    for key,sel in masks.items():
        identity = hits[key[:3]]
        for bins in [5,10,20]:
            for n in range(8):
                for subset in combinations(range(7),n):
                    if key[:3]=="Inh" and subset not in ((),(0,1)):
                        continue
                    terms = [identity]+[state[i] for i in subset]
                    ix,w,st = match(k,d,sel,terms,bins,1)
                    if w.sum()<10:
                        continue
                    label = "-".join(states[i] for i in subset) or "depth"
                    groups = [ix[k[ix]==arm] for arm in (0,1)]
                    weights = [w[k[ix]==arm] for arm in (0,1)]
                    base = [key,bins,label,len(np.unique(st)),int(round(w.sum()/2)),*map(len,groups)]
                    t = a["SRR"]
                    def mean(x):
                        return np.array([np.average(x[p],weights=h) for p,h in zip(groups,weights)])
                    def ratio(x):
                        v,u = mean(x)
                        return u/v if v>0 else np.nan
                    cp = t*1e6/d
                    marker = sum(a[z] for z in SYN)*1e6/d
                    raw = mean(cp)
                    pooled = mean(t)/mean(d)
                    if min(raw)>0:
                        stress.append(base+[*raw,ratio(cp),ratio(cp>0),ratio(cp)/ratio(cp>0),pooled[1]/pooled[0],
                                            ratio(cp)/ratio(marker)])
                    if subset not in ((),(0,1),tuple(range(5)),tuple(range(7))):
                        continue
                    for g in FOCUS+SYN+["GRIN1","GRIN2A","GRIN2B"]:
                        v = a[g]
                        x,y = mean(1e6*v/d)
                        output.append(base+[g,*[int(v[j].sum()) for j in groups],x,y,y/x if x else "NA"])
    save(out/"state180.tsv","gate bins detected strata support ctrl mutant gene umiC umiK cpmC cpmK ratio",output)
    save(out/"srr180.tsv","gate bins detected strata support ctrl mutant cpmC cpmK fold positive given_positive pooled relative_syn",stress)


if __name__=="__main__":
    run(Path(sys.argv[1]))
