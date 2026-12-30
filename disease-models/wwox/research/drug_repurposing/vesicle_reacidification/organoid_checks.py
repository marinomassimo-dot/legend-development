"""Secondary robustness and composition challenges on the six already verified count profiles."""
from organoids import *
from itertools import combinations
def run():
    manifest=read('human_verified.tsv'); samples=[r['sample']for r in manifest]
    depth=np.array([int(r['reads'])for r in manifest])
    def series(t,feature,measure,tag='gene'):
        y=[r for r in t if r[tag]==feature]
        assert [r['sample'] for r in y]==samples
        return np.array([int(r[measure])for r in y])
    j=read('junctions.tsv');raw=read('human_counts.tsv')
    rows=[];obs=[];support=[];checks=[];idx=([0,1],[2,3,4,5])
    for m in ['reads','Q20','reverse','offsets']:
        def junction(t):
            a=lambda h:series(j,t,h,'junction')
            return a(m) if m!='reverse' else a('reads')-a('forward')
        l,r,s=[junction(t)for t in ('Cleft','Cright','Cskip')]
        f=((l+r)/2)/(s+(l+r)/2)
        for k,g in [('C',f),('left',l/(l+s)),('right',r/(r+s))]:
            c,h,*d=omit(g,idx)
            flags=[]
            for w in combinations(range(6),2):
                use=np.array([i in w for i in range(6)])
                u=g[~use].mean()-g[use].mean()
                flags.append(u)
            support.append([m,k,c,h,h-c,*d[3:],sum(t<=h-c+1e-10 for t in flags),sum(abs(t)>=abs(h-c)-1e-10 for t in flags),len(flags)])
        if m=='offsets':continue
        markers={'SV':'SYP SV2A VAMP2 SYN1','neural':'TUBB3 MAP2 RBFOX3','progenitor':'VIM SOX2 DCX',
          'early':'DLX1 DLX2 LHX6','GABA':'GAD1 GAD2 SLC32A1','glut':'SLC17A7 SLC17A6',
          'house':'HPRT1 TBP POLR2A ACTB RPLP0'}
        gene=lambda t:series(raw,t,'Q20'if m=='Q20' else 'reads')
        refs={'depth':depth/1e6,'flank':(junction('C_up')+junction('C_down'))/2,'a1':gene('ATP6V0A1')}
        for k,v in markers.items():refs[k]=sum(gene(g)for g in v.split())
        for h,a in refs.items():
            if min(a)<=0:continue
            for t,x in [('C',(l+r)/2),('skip',s),('left',l),('right',r),('total_local',(l+r)/2+s),
                        ('gene_times_C',f*gene('ATP6V0A1')),('gene_times_skip',(1-f)*gene('ATP6V0A1'))]:
                rows.append([m,t,h,*omit(x/a,idx)[:5]])
        for i,k in enumerate(samples):obs.append([k,m,l[i],r[i],s[i],depth[i],f[i],refs['a1'][i],refs['flank'][i]])
    a=read('human_reconcile.tsv')
    for s in samples:
        for h in ['reads','Q20','five_words','twenty_words']:
            v=sorted([r for r in a if r['sample']==s and r['metric']==h],key=lambda r:float(r['log2_MAD']))
            checks.append([s,h,v[0]['n'],v[0]['vs'],v[0]['log2_MAD'],v[1]['vs'],v[1]['log2_MAD']])
    save('junction_allocations.tsv','metric target control loss diff diff_low diff_high lower_equal abs_extreme allocations',support)
    save('junction_levels.tsv','metric side ref control loss fold omit_min omit_max',rows)
    save('junction_support.tsv','sample metric left right skip depth frac gene flank',obs)
    save('profile_identity.tsv','sample metric genes best MAD runnerup MAD_next',checks)
if __name__=='__main__':run()
