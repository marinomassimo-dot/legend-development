"""Exploratory paired contrast within every common, constant-demand parameter profile."""
from summarize import *
def compare(t,out,blocks=8,full=True):
    rows=[];stability=[];continuous=[]
    for law in ([0,1,2] if full else [0]):
        zz,param=read(t,law,blocks)
        for mi,label in enumerate(['Na','K']):
            this=zz[:,mi];ok=usable(this)
            for li,lesion in enumerate(losses):
                a=this[:,li]
                x,store,refill,pair=a.transpose(1,0,2)
                good=ok[:,li].all(axis=1)
                def view(metric):
                    return np.moveaxis(value(a,metric),-1,0)
                for kind,n,k in [('first','n1','k1'),('late','n10','k10'),('late_abs','NaLateAbs','KLateAbs'),('post_abs','NaRecoveryAbs','KRecoveryAbs')]:
                    sodium,potassium=view(n),view(k)
                    common=good&(np.minimum(sodium[:3],potassium[:3])>=.1).all(axis=0)
                    for name,v in [('Na',sodium),('K',potassium)]:
                        base,u,w,j=v[:,common]
                        # Improvement of the pair over the best individual on each individual end point.
                        better=np.minimum(u,w)
                        gain=1-j/better
                        interaction=(u+w-base-j)/base
                        rows.append([law,label,lesion,kind,name,len(j),*np.quantile(gain,[.1,.5,.9]),np.median(better-j),np.median(interaction),sum(interaction>0)])
                    dn,dk=[1-v[3,common]/np.minimum(v[1,common],v[2,common]) for v in (sodium,potassium)]
                    dn0,dk0=[1-v[3,common]/v[0,common] for v in (sodium,potassium)]
                    nad=view('nadir')[:,common]
                    plateau=(nad[3]>=np.maximum(nad[1],nad[2])-1e-5)
                    continuous.append([law,label,lesion,kind,common.sum(),*np.quantile(np.minimum(dn,dk),[.1,.5,.9]),np.median(np.minimum(dn0,dk0)),sum(plateau&(np.minimum(dn,dk)>=.01)),sum(plateau&(np.minimum(dn,dk)>=.05)),sum(plateau&(np.minimum(dn,dk)>=.10)),sum((dn<-.01)|(dk<-.01))])
    if full:
        data=[read(t,j,blocks,short=True)[0] for j in range(3)]
        assert all(np.array_equal(read(t,j,blocks,short=True)[1],read(t,0,blocks,short=True)[1]) for j in [1,2])
        for mi,label in enumerate(['Na','K']):
            for li,lesion in enumerate(losses):
                for old,new in [(0,1),(0,2),(0,3),(2,3)]:
                    keep=[];hits=[]
                    for z in data:
                        a=z[:,mi,li]
                        m,h=predicate(a[:,old],a[:,new])
                        keep.append(usable(a).all(axis=1)&m)
                        hits.append(h)
                    ok=np.all(keep,axis=0)
                    votes=np.stack(hits)[:,ok]
                    stability.append([label,lesion,arms[old],arms[new],ok.sum(),*votes.sum(axis=1),*np.bincount(votes.sum(axis=0),minlength=4)])
        save(out,'laws','demand lesion baseline support eligible variable_Km hip cortex zero one two three',stability)
    save(out,'continuous','law demand lesion period ion common p10_drop median_drop p90_drop median_abs_saved_AUC median_interaction interaction_positive',rows)
    save(out,'increment','law demand lesion period common p10_lower_gain median_lower_gain p90_lower_gain median_gain_vs_base pass01 pass05 pass10 adverse_any01',continuous)
if __name__=='__main__':compare(Path(sys.argv[1]),Path(sys.argv[1]) if len(sys.argv)>2 else P,int(sys.argv[2]) if len(sys.argv)>2 else 8,len(sys.argv)<3)
