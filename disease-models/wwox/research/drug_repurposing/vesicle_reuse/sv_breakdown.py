"""Fixed class cuts. Direct comparison is allowed only with common biological support."""
from adaptor import np,sys,Path,band,save
from paired_summary import read
from collections import defaultdict, Counter
def run(path):
    z=np.load(path/'mix.npz')
    a={k:z[k]for k in 'source batch group sub dep gu t lit age Syp Sv2a Syn1 Vamp2 Wwox Snap25 Stxbp1 Syt1 cx pv I'.split()}
    labels=list(z['labels']);wk=labels.index('Wwox');sk=labels.index('Sv2a')
    out=[];over=[]
    for site,b in [('PV',a['cx']&a['pv']&a['I']),('HIP_E',~a['cx']&~a['I']),('E',a['cx']&~a['I'])]:
        u=np.flatnonzero(b);d=a['dep'][u];g=a['gu'][u]
        code=[a[k][u] for k in ('source','batch','group','sub')]
        code.extend([band(d,5),band(g,3)])
        sel=np.flatnonzero(np.isin(a['t'][u],[wk,sk,2,3]));ix=u[sel]
        y=1e6*np.stack([a['Wwox'][ix],a['Sv2a'][ix],a['Syn1'][ix].astype(float)+a['Vamp2'][ix]+a['Syp'][ix]],1)/d[sel,None]
        for mode,m in [('grid',6),('noGuide',5),('anatomy',4)]:
            j=np.unique(np.stack(code[:m],1)[sel],axis=0,return_inverse=True)[1].ravel()
            tab=defaultdict(lambda:defaultdict(list))
            for i,k in enumerate(j):tab[k][a['t'][ix[i]]].append(i)
            for name,pair in [('Wwox',[wk,2,3]),('Sv2a',[sk,2,3]),('joint',[wk,sk,2,3])]:
                h=[k for k in tab if all(v in tab[k] for v in pair)]
                over.append(dict(site=site,mode=mode,target=name,strata=len(h),weight=sum(min(len(tab[k][v]) for v in pair)for k in h)))
                if not h:continue
                q=np.array([[y[tab[k][v]].mean(0) for v in pair]for k in h]);w=np.array([min(len(tab[k][v]) for v in pair)for k in h])
                f=ix[[tab[k][pair[0]][0]for k in h]]
                fam=a['lit'][f];src=a['source'][f];age=a['age'][f];sub=a['sub'][f];cuts={'all':w}
                for tag,z1 in [('animal',src),('family',fam)]:
                    cuts[tag]=w/np.bincount(z1,weights=w)[z1]
                for aa in np.unique(age):cuts['age'+str(aa)]=w*(age==aa)
                for ss in np.unique(sub):
                    label=z['subnames'][ss].split()[0]
                    cuts['sub'+label]=w*(sub==ss);cuts['omit'+label]=w*(sub!=ss)
                for cat,wt in cuts.items():
                    if sum(wt)==0:continue
                    mu=np.average(q,axis=0,weights=wt)
                    for ir in range(len(pair)-2):
                        ctrl=np.sqrt(mu[-1]*mu[-2])
                        ratio=np.divide(mu[ir],ctrl,out=np.full(3,np.nan),where=ctrl>0)
                        out.append(dict(site=site,mode=mode,match=name,cut=cat,target=labels[pair[ir]],weight=sum(w[wt>0]),sources=len(np.unique(src[wt>0])),families=len(np.unique(fam[wt>0])),wwox=ratio[0],sv2a=ratio[1],other=ratio[2],relative=ratio[1]/ratio[2]if ratio[2]>0 else None))
    save('sv_by_group.tsv',out);save('sv_support.tsv',over)
    for t in out:
        if t['cut']=='all'and t['match']=='Wwox'and t['mode']=='grid':
            u=[q for q in read('sv_target.tsv') if q['site']==t['site'] and q['mode']=='fullgrid' and q['target']=='Wwox']
            assert len(u)==2 and np.isclose(t['sv2a'],np.sqrt(float(u[0]['sv'])*float(u[1]['sv'])))
run(Path(sys.argv[1]))
