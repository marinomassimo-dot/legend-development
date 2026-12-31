"""Public matched-expression screen. Inputs as drive381.py and benchmark365.py.
SCRATCH BLOCKS LO HI to fit. SCRATCH BLOCKS OUT to summarize after coverage check."""
from drive381 import *
def design(b,data):
    a=sorted(subset(b,'exon',100,joint=True),key=lambda q:q['asset'])
    r={k:i for i,k in enumerate(data['assets'])}
    waves=[json.load(open(b/'wavecache374'/(q['asset']+'.json')))['records']for q in a]
    mat=data['val']
    for p,d in [(600,1),(500,1),(800,1),(600,2),(600,0)]:
        members=[r[q['asset']]for q,u in zip(a,waves) if str(p)in u]
        v=mat[:,:,members]
        for adj,g,y,ds in make(b,p,d,'exon'):
            if adj=='weak'and (p,d)!=(600,1):continue
            base,n=ds[0];w=np.ones(g.max()+1)
            assert len(y)==len(members)
            for i,k in enumerate(genes):
                if k in data['genes']:assert np.allclose(v[0,list(data['genes']).index(k)],ds[i+1][0][:,n])
            yield p,d,adj,v,base,n,g,y,w,score([ds[0]],g,y,w)[0]
def block(b,z,lo,hi):
    data=np.load(b/'all365.npz')
    vals=list(design(b,data))
    path=z/f'spec_{lo:05d}_{hi:05d}.tsv';tmp=path.with_suffix('.partial')
    t=time.monotonic()
    with tmp.open('w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        for i in range(lo,hi):
            results=[]
            for p,d,adj,v,x,n,g,y,w,s in vals:
                mats=[(np.column_stack([x[:,:n],v[m,i],x[:,n:]]),n+1)for m in range(2)]
                s0,s1=score(mats,g,y,w)
                results.extend([s-s0,s-s0+s1])
            wr([i,*np.round(results,10)])
            if (i-lo)%50==0:f.flush();print(i,round(time.monotonic()-t,2),flush=True)
    tmp.replace(path)
def report_all(b,z,out):
    data=np.load(b/'all365.npz');gs=list(data['genes']);s=data['stat']
    assert len(set(gs))==len(gs)==15409
    rows=[row for f in sorted(z.glob('spec_*.tsv'))for row in csv.reader(f.open(),delimiter='\t')]
    assert [int(r[0])for r in rows]==list(range(len(gs)))
    scores=np.array([r[1:]for r in rows],float).reshape(len(gs),6,2)
    assert np.isfinite(scores).all()
    ans=[]
    for gene in genes+'Syt1 Syt2 Syt7 Syn1 Syn2 Slc32a1 Gad1 Gad2 Dnm1 Doc2a Doc2b Snap25 Nptn Slc12a5 Wwox'.split():
        if gene not in gs:continue
        i=gs.index(gene)
        distance=np.linalg.norm((s-s[i])/s.std(0),axis=1);distance[i]=np.inf
        close=np.argsort(distance,kind='stable')[:250]
        for j,(p,d,adj,v,x,n,g,y,w,t) in enumerate(design_cached):
            low=scores[:,j].min(1)
            ans.append([gene,p,d,adj,len(y),g.max()+1,t,*scores[i,j],low[i],sum(low>=low[i])-1,sum(low[close]>=low[i]),sum(low>0)])
    dump(out/'specific381.tsv','gene pA rule prior cells mice loss exon total minimum others_ge peers_ge panel_positive',ans)
if __name__=='__main__':
    b,z=map(Path,sys.argv[1:3])
    if len(sys.argv)==5:block(b,z,*map(int,sys.argv[3:]))
    else:
        design_cached=list(design(b,np.load(b/'all365.npz')))
        report_all(b,z,Path(sys.argv[3]))
