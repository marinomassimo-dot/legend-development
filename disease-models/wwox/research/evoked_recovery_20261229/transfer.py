"""A second Wwox perturbation. Preserve unit and coverage including failed comparisons."""
from route import *
def main(d,out):
    prepare(d)
    args=data(d)
    rows=[]
    for n in [3,5,10]:
        m={s:source_means(args,args[-1][s],n,panel) for s in ('CA1-ProS','CA3','DG','HIP_Glut')}
        for mode,groups in [('own',list(m)),('shared',['CA1-ProS','DG'])]:
            for reg in groups:
                ids=sorted(set.intersection(*(set(m[s]) for s in groups))) if mode=='shared' else sorted(m[reg])
                if not ids:continue
                arm=[m[reg][j] for j in ids]
                x=np.stack([z[2] for z in arm])
                l=np.array([z[0] for z in arm])
                size=round(sum(z[1] for z in arm))
                for strategy,w in [('mouse',np.ones(len(l))),('litter',1/np.bincount(l)[l])]:
                    for g in ('Wwox','Slc38a2','Slc38a1'):
                        j=panel.index(g)
                        def fc(a):
                            avg=np.average(x[:,:,j],axis=0,weights=a)
                            den=np.r_[avg[1:].mean(),avg[1:]]
                            return np.divide(avg[0],den,where=den>0,out=np.full(3,np.nan))
                        folds=fc(w)
                        lo=[fc(w*(l!=h))[0] for h in np.unique(l)] if len(set(l))>=2 else [np.nan]
                        rows.append([n,mode,reg,strategy,len(ids),len(set(l)),size,int(size>=30 and len(ids)>=10),g,*folds,np.min(lo),np.max(lo)])
    tab(out/'transfer.tsv','bins support region unit mice litters weight usable gene fold nontarget safe omitLo omitHi',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
