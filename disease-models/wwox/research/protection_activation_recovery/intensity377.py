"""Public M1 cells and wavecache374. Use one BLAS thread, SCRATCH OUT."""
from strong375 import np,sys,json,Path,features,col,subset,extend,score,dump,defs
from batch375 import together
grid=[300,500,600,700,800]
marks='Acan Glrx Ethe1 Nptx2 Kcnc1 Kcnc2 Kcnb1 Kcnq5 Gpx1 Kcnj11 Abcc8 Pvalb Syt2'.split()
def common(b):
    ref=np.load(b/'all365.npz',allow_pickle=False)
    assets=list(ref['assets']);names=list(ref['genes'])
    keep=[];idx=[];z=[]
    for r in sorted(subset(b,'exon',joint=True),key=lambda q:q['asset']):
        v=json.loads((b/'wavecache374'/(r['asset']+'.json')).read_text())['records']
        if not all(str(i)in v for i in grid):continue
        keep.append(r);idx.append(assets.index(r['asset']))
        z.append([[v[str(i)][str(when)][:3]for when in (0,500)]for i in grid])
    data=ref['val'][:,[names.index(q)for q in marks]][:,:,idx]
    assert np.allclose(data[0,marks.index('Kcnq5')],col(keep,'Kcnq5'))
    x,n=features(keep,'identity')
    x,n=extend(keep,x,n,['negative_v','log_neg','inverse_neg'])
    mice,g=np.unique(col(keep,'mouse'),return_inverse=True)
    return keep,x,n,g,np.ones(len(mice)),data,np.array(z)
def resid(x,g):
    # Equal weight per mouse. Projection on an intercept and baseline, no predictive claim.
    wt=1/np.bincount(g)[g]
    q=np.column_stack([np.ones(len(g)),x])*np.sqrt(wt[:,None])
    return (np.eye(len(g))-q @ np.linalg.pinv(q))*np.sqrt(wt[None,:])
def run(b,out):
    r,x,n,g,w,arr,z=common(b)
    rows=[];slopes=[];base=[];summary=[]
    adj=resid(x,g)
    for k,t in enumerate(grid):
        yy=(z[:,k,1,:].T>=3).astype(float)
        for h,name in enumerate(marks):
            for m,source in enumerate(['exon','total']):
                u=adj@arr[m,h]
                slopes.append([name,t,source,*((yy@adj.T@u)/(u@u)*np.std(arr[m,h]))])
        early=z[:,k,0,0]
        for kind in ['prior','early']:
            v=x;d=n
            if kind=='early':
                v=np.column_stack([x[:,:n],np.log1p(early),early>=1,x[:,n:]])
                d+=1
            targets=[(y,score([(v,d)],g,y,w)[0]) for y in yy]
            base.append([t,kind,len(g),len(w),*yy.sum(1),*[l for _,l in targets]])
            for h,name in enumerate(marks):
                a=together(v,d,g,w,targets,arr[:,h])
                rows.append([name,t,kind,*a,np.min(a),sum(a>0)])
                if name=='Acan':
                    u=np.column_stack([v[:,:d],arr[0,h],v[:,d:]])
                    j=1
                    assert abs(a[2*j]-score([(v,d),(u,d+1)],g,yy[j],w)[1])<1.1e-8
    for name in marks:
        s=np.array([v[3:]for v in slopes if v[0]==name]).reshape(len(grid),6)
        for kind in ['prior','early']:
            a=np.array([v[3:9]for v in rows if v[0]==name and v[2]==kind])
            summary.append([name,kind,int((a.min(1)>0).sum()),*a.min(1),s[0].min(),s[0].max(),s[-1].min(),s[-1].max()])
    dump(out/'input377.tsv','pA adjustment n mice cross moderate strict loss_cross loss_moderate loss_strict',base)
    dump(out/'direction377.tsv','gene pA counts cross moderate strict',slopes)
    dump(out/'intensity377.tsv','gene pA adjustment cross_exon cross_total moderate_exon moderate_total strict_exon strict_total min positive',rows)
    dump(out/'screen377.tsv','gene adjustment passing p300 p500 p600 p700 p800 min_slope300 max_slope300 min_slope800 max_slope800',summary)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
