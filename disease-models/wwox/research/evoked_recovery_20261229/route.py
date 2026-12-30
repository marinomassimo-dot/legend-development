"""Supply sensitivity in paired mosaic mice from the original public assignments."""
from paired import source_means,targets,download,data,tab,np,sys,Path
import hashlib
panel='Wwox Slc4a8 Slc4a10 Slc38a1 Slc38a2 Gls Gad1 Gad2 Slc32a1 Slc6a1 Car2 Car4 Car7 Car12 Car14 Syn1 Snap25 Syt1 Gabrb2 Gabrb3 Abat'.split()
targets[:]=panel
def prepare(d):
    download(d)
    f=Path(__file__).with_name('route.sha256')
    t=''.join(hashlib.sha256((d/(g+'.bin')).read_bytes()).hexdigest()+' '+g+'.bin\n' for g in panel)
    if f.exists():assert t==f.read_text()
    else:f.write_text(t)
def main(d,out):
    prepare(d)
    args=data(d)
    cats=['CTX_Glut','CTX_PV']
    rows=[];support=[]
    for n in [5,3,10]:
        m=[source_means(args,args[-1][g],n,panel) for g in cats]
        shared=sorted(set(m[0])&set(m[1]))
        l=np.array([m[0][j][0] for j in shared])
        assert all(m[0][j][0]==m[1][j][0] for j in shared)
        if n==5:assert len(shared)==45
        for region,z in zip(cats,m):
            sel=args[-1][region]
            y=np.stack([z[j][2] for j in shared])
            # Count summaries from the parent class before restricting to shared animals.
            c,positive=source_means(args,sel,n,panel,True)
            for i,g in enumerate(panel):support.append([region,n,g,*c[:,i],*positive[:,i]])
            for mode,w in [('mouse',np.ones_like(l)),('litter',1/np.bincount(l)[l])]:
                def calculate(weights):
                    q=np.average(y,axis=0,weights=weights)
                    result={}
                    for i,g in enumerate(panel):
                        for den in ['all','synaptic']+(['Gad1','Gad2','Slc32a1'] if region=='CTX_PV' and g not in ['Gad1','Gad2','Slc32a1'] else []):
                            a=np.ones(3) if den=='all' else np.prod(q[:,[panel.index(k) for k in ['Syn1','Snap25','Syt1']]],axis=1)**(1/3) if den=='synaptic' else q[:,panel.index(den)]
                            p=q[:,i]/a if min(a)>0 else np.full(3,np.nan)
                            r=p[0]/np.array([p[1:].mean(),p[1],p[2]]) if min(p)>0 else np.full(3,np.nan)
                            result[g,den]=np.r_[p,r]
                    return result
                obs=calculate(w)
                omit=[calculate(w*(l!=j)) for j in np.unique(l)]
                for (g,den),v in obs.items():
                    omissions=[r[g,den][3] for r in omit]
                    rows.append([region,n,mode,len(l),len(set(l)),g,den,*v,np.min(omissions),np.max(omissions)])
    tab(out/'route_support.tsv','region bins gene Wwox N S detected_W detected_N detected_S',support)
    tab(out/'route.tsv','region bins weights mice litters gene denominator Wwox N S ratio ratio_N ratio_S omit_lo omit_hi',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
