"""Evaluate an alternate identity behind the P17 joint-Gad marker pattern. Not a classifier."""
from region import np,sys,nu,Path,tab,classes,csv,labels
def main(z,out):
    d=np.load(z)
    a,ko=d['counts'],d['ko']
    idx={s:j for j,s in enumerate(d['genes'].tolist())}
    depth=a.sum(0)
    hits=lambda names:(a[[idx[x] for x in names]]>0).astype(int)
    i=hits(nu.I)
    e=hits(nu.E).sum(0)
    mask=(i.sum(0)>=2)&(e<2)
    exact=np.array([1,2,4,8])@i
    age=2*(hits(['DCX','SOX11']).sum(0)>0)+4*hits(['CALB1'])[0]
    q=np.floor(2*np.log2(depth)).astype(int)
    M=list(csv.DictReader((out/'markers.tsv').open(),delimiter='\t'))
    marks={g:[r['symbol'] for r in M if r['class']==g] for g in classes}
    base='PROX1 SLC17A7 SLC30A3 NEUROD1 CAMK2A SATB2 NEUROD6'.split()
    sets=dict(zip(base,hits(base)>0))
    sets['early']=hits(['DCX','SOX11']).sum(0)>0
    sets['dlx']=hits(['DLX1','DLX2','DLX5','DLX6']).sum(0)>0
    for j in [10,20,40]:
        ref=labels(a,idx,marks,j)
        sets['DG'+str(j)]=(ref[0]>=2)&(ref[0]>ref[1:].max(0))
    sets['pDG']=sets['PROX1']&sets['DG20']
    sets['pV']=sets['PROX1']&sets['SLC17A7']
    sets['vDG']=sets['SLC17A7']&sets['DG20']
    sets['pvDG']=sets['SLC17A7']&sets['pDG']
    rows=[]
    for group,gate in [('gads',mask&(exact==3)),('rest',mask&(exact!=3)),('ex',(i.sum(0)<2)&(e>=2)),('all',depth>0)]:
        for arm,h in [('ko',ko),('ctrl',~ko)]:
            s=h&gate
            rows.append([group,arm,s.sum(),int(np.median(depth[s])),*[val[s].sum() for val in sets.values()]])
    tab(out/'p17_origin.tsv','gate group total depth '+' '.join(sets),rows)
    rows=[]
    for name in ['PROX1','SLC17A7','DG20','pDG','pV','dlx','CAMK2A']:
        for exact_match in [False,True]:
            for mode in ('positive','negative','balance'):
                use=mask.copy()
                if mode!='balance':use&=(sets[name]==(mode=='positive'))
                code=2*((8*q+age)*16+(exact if exact_match else 0))+sets[name]
                size=np.bincount(2*code[use]+ko[use],minlength=2*(1+max(code))).reshape(-1,2)
                v=size.min(1)[code]/np.maximum(size[code,ko.astype(int)],1)*use
                if not v.any():continue
                w=np.stack([v*ko,v*(~ko)])
                g=a[idx['SLC38A2']]
                f=w@(g*1.e6/depth)/w.sum(1)
                rows.append([name,int(exact_match),mode,round(w[0].sum()),*(w>0).sum(1),*((w>0)@g.astype(float)),*f,f[0]/f[1] if f[1]>0 else np.nan])
    tab(out/'p17_phenotype.tsv','marker exact mode weight ko ctrl umiKO umiCtrl meanKO meanCtrl ratio',rows)
    rows=[]
    for dl in [0,1]:
        for cam in [0,1]:
            use=mask&(exact==3)&(sets['dlx']==dl)&(sets['CAMK2A']==cam)
            code=8*q+age
            size=np.bincount(2*code[use]+ko[use],minlength=2*(1+max(code))).reshape(-1,2)
            v=size.min(1)[code]/np.maximum(size[code,ko.astype(int)],1)*use
            w=np.stack([v*ko,v*(~ko)])
            g=a[idx['SLC38A2']].astype(float)
            full=np.stack([use&ko,use&~ko])
            f=w@(g*1.e6/depth)/w.sum(1) if v.any() else np.full(2,np.nan)
            rows.append([dl,cam,*full.sum(1),*(full@(g>0).astype(int)),*(full@g),round(w[0].sum()),*(w>0).sum(1),*((w>0)@(g>0).astype(int)),*((w>0)@g),*f,f[0]/f[1] if f[1]>0 else np.nan])
    tab(out/'p17_cross.tsv','dlx cam k c kp cp ku cu weight k_in c_in kp_in cp_in ku_in cu_in meanK meanC ratio',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
