"""Reallocate drug labels on the same nine paired animals. Control, injected, paired kept together."""
from transfer import *
def run(files,cache):
    carrier.keep.add('TBC1D24')
    modules=dict(pump='V1 V0 RAVE coat',traffic='TLDc endolys lysosome retromer',inhibitory='GABA GABA_AR PV',excitatory='GLU AMPA',stress='HSP astro IEG')
    chosen={k:(' '.join(sets[h]for h in v.split())).upper().split()for k,v in modules.items()}
    for k in ['OXR1','TBC1D24','NCOA7','ATP6V1A','GRIA1','SLC32A1','SLC17A7','GAD2','VPS35','MEAK7']:chosen[k]=[k]
    rows=[];stats=[];unit=[];inf=[]
    prev=load('transfer.tsv','model group treatment ref contrast')
    for name,labels,gs,gp,ref,ko,d,x in expression(files,cache):
        nt={g:i for i,g in enumerate(gp)}
        for key,mat in calc(labels,gs,x):
            tr,r,spec,side,n,m=key
            if (tr,r,spec)!=('R55','veh.','matched'):continue
            perms=np.array([np.isin(np.arange(n+m),q)for q in combinations(range(n+m),n)])
            assert (n,m)==(5,4)
            w=perms/n-(~perms)/m
            for k,query in chosen.items():
                a=np.array([nt[g]for g in query if g in nt],int)
                if not len(a):continue
                g=-np.sign(d[a]);y=mat[a]*g[:,None]
                effect=y@w.T;z=effect.mean(0)
                assert abs(float(prev[name,k,tr,r,side]['sign_alignment'])-z[0])<1e-8
                rows.append([name,side,k,len(a),z[0],sum(abs(z)>=abs(z[0])-1.e-10)])
                stats.append(z/z.std())
                if len(a)>1:
                    omit=(len(a)*z[0]-effect[:,0])/(len(a)-1)
                    inf.append([name,side,k,min(omit),max(omit),min(effect[:,0]),max(effect[:,0])])
                if name=='Syn_C' and k=='inhibitory':
                    unit.extend([[side,gp[i],d[i],effect[j,0]*g[j],effect[j,0]] for j,i in enumerate(a)])
    mx=np.max(abs(np.array(stats)),axis=0)
    write('burden','model side group n shift abs_ge z max_ge allocations tests',[a+[z[0],sum(mx>=abs(z[0])-1.e-10),len(mx),len(rows)]for a,z in zip(rows,stats)])
    write('burden_member','contrast gene model_log2 drug_log2 opposition',unit)
    write('burden_omit','model side group drop_gene_min drop_gene_max member_min member_max',inf)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
