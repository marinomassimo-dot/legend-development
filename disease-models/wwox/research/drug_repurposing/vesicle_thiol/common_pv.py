"""Same mice and support for two mechanistic comparators, one screen. No assumption of equal perturbation strength."""
from perturb import *
def main(cache):
 a=np.load(cache/'all_inh.npz')
 n=list(a['names']);tag=a['tag'];sub=a['sub'][a['cat'][:,3]]
 picks='Non_target Safe_target Wwox Gclc Gclm Atp6v0a1 Atp6v1a'.split()
 p={g:n.index(g) for g in picks}
 genes='Wwox Gclc Gclm Atp6v0a1 Atp6v1a Gss Gpx1 Gsr Glrx Srxn1 Prdx2 Slc25a39 Syp Syt2 Gad1 Gad2 Slc32a1 Slc6a1 Pvalb Kcnc1 Kcnc2'.split()
 panel=np.column_stack([a[g]for g in genes]).astype(float)
 cat=a['cat'];lit=a['lit'];dep=a['dep'];age=a['age']
 raw=np.column_stack([panel,dep])
 genes+=['depth']
 coverage=[];out=[];stress=[]
 for site,y in [('PV','052 Pvalb Gaba'),('SST','053 Sst Gaba')]:
    use=(sub==y)&a['cx']&a['inh']
    for group in ('Gclm','Gclc','Gclc+Gclm','Atp6v1a','Atp6v0a1'):
        labels=picks[:3]+group.split('+')
        allowed=np.array([p[g]for g in labels])
        ok=use&np.isin(tag,allowed)
        for k in ('whole_mouse','group','depth_3','depth_5'):
            bins={'whole_mouse':1,'group':1,'depth_3':3,'depth_5':5}[k]
            q=np.searchsorted(np.quantile(dep[use],np.arange(1,bins)/bins),dep)
            strata=defaultdict(lambda:[[]for _ in labels])
            for i in np.flatnonzero(ok):
                key=tuple(cat[i,:2 if k=='whole_mouse' else 3])+(q[i],)
                strata[key][labels.index(n[tag[i]])].append(i)
            keep=[h for h in strata.values()if all(len(z)>0 for z in h)]
            mass=np.array([min(map(len,z))for z in keep])
            if not len(mass):
                coverage.append([site,group,k,0,0,0,0,0,*([0]*4)]);continue
            mo=np.array([cat[x[0][0],0] for x in keep]);ll=np.array([lit[x[0][0]]for x in keep])
            assert all(len({cat[i,0] for u in z for i in u})==1 for z in keep)
            wt=np.column_stack([mass,np.array([a0/mass[mo==m].sum()for a0,m in zip(mass,mo)])])
            count=np.sum([[len(z) for z in h]for h in keep],axis=0)
            coverage.append([site,group,k,len(mass),sum(mass),len(set(mo)),len(set(ll)),sum(mass[j]for j,h in enumerate(keep)if age[h[0][0]]==37),*count[:3],min(count[3:])])
            mu=np.array([[raw[ix].mean(0) for ix in h] for h in keep])
            norm=np.array([[(raw[ix,:-1]/dep[ix,None]).mean(0)*1e6 for ix in h]for h in keep])
            norm=np.concatenate([norm,mu[:,:,-1:]],axis=2)
            totals=np.array([[raw[ix].sum(0) for ix in h]for h in keep]).sum(0)
            for hi,weight in enumerate(wt.T):
                for method in ('aggregate','average'):
                    def values(w):
                        s=np.average(mu if method=='aggregate' else norm,axis=0,weights=w)
                        if method=='aggregate':s[:,:-1]*=1e6/s[:,[-1]]
                        return s
                    mean=values(weight)
                    ref=mean[:2].mean(0)
                    leave=np.array([ratio(u[2:],u[:2].mean(0)) for d in sorted(set(ll)) if np.any(ll!=d) for u in [values(weight*(ll!=d))]])
                    for j,g in enumerate(genes):
                        for h,label in enumerate(labels[2:],2):
                            r=ratio(mean[h,j],ref[j])
                            lo,up=intervals(leave[:,h-2,j]) if len(leave)else (None,None)
                            row=[site,group,k,['mass','mouse'][hi],method,g,label,*clear(totals[[0,1,h],j]),*clear(mean[[0,1,h],j]),*clear([r]),lo,up]
                            if hi==0 and method=='aggregate':out.append(row)
                            if g in [label,'Gss','Gpx1','Slc25a39','Gsr','Slc6a1']:stress.append(row)
 write('multi_overlap','cell comparator strata blocks weight mice litters P37 NT ST Wwox min_other',coverage)
 hdr='cell comparator strata weighting scale gene group total_NT total_ST total_test mean_NT mean_ST mean_test ratio leave_litter_min leave_litter_max'
 write('multi_comparison',hdr,out);write('multi_sensitivity',hdr,stress)
if __name__=='__main__':main(Path(sys.argv[1]))
