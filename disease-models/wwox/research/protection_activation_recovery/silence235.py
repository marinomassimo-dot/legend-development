"""What is lost by selecting on an event? Public archive citation and checks in neuro210.
python3 silence235.py CACHE .  (h5py and numpy)
"""
from neuro210 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def run(folder,out):
    summary=[];samples=[];q=[]
    for T in (20,60,200,300):
        for i,src,tot,v in load(folder):
            if tot<2*T:continue
            u=np.array([[len(x) for x in part(v,t,t+T)]for t in [0,T]])
            for cut in sorted(set([1,round(.1*T)])):
                good=u>=cut;common=good.all(axis=0)
                allrates=u.mean(1)/T
                active=[x[h].mean()/T if h.any()else np.nan for x,h in zip(u,good)]
                paired=u[:,common].mean(1)/T if common.any() else [np.nan]*2
                if cut==1 and min(good.sum(1))>0:assert np.allclose(good.mean(1)*active,allrates)
                samples.append([i,src,T,cut,*good.sum(1),common.sum(),*allrates,*active,*paired])
        for cut in sorted(set([1,round(.1*T)])):
            rec=np.array([r for r in samples if r[2]==T and r[3]==cut])
            for group,j in [('per_window',9),('shared',11)]:
                ok=np.isfinite(rec[:,j])&np.isfinite(rec[:,j+1])
                h=rec[ok];sign=np.sign(h[:,8]-h[:,7])*np.sign(h[:,j+1]-h[:,j])
                summary.append([T,cut,group,len(rec),len(h),sum(rec[:,4]!=rec[:,5]),sum(rec[:,6]<np.maximum(rec[:,4],rec[:,5])),sum(sign<0),sum(sign==0),sum(sign>0)])
    save(out,'inclusion','record source s events n1 n2 both all1 all2 window1 window2 shared1 shared2',samples)
    save(out,'switch','s events rule n evaluated active_n_diff membership_diff opposite ties same',summary)
    for rate in [.47,.38,.50,.43]:
        m=rate*200/60
        q.append([rate,m,max(0.,2-m)])
    save(out,'bounds','per_min events min_fraction_single',q)
    scen=[]
    for h in (0.65,0.70,0.75,0.8,0.85,0.9):
        x=np.array([.47,.38,.50,.43])*[.80,.80,.80,h]
        scen.append([.8,.8,.8,h,*x,x[3]-x[1],x[3]-x[2]-x[1]+x[0]])
    save(out,'possible','pC pM pCS pMS C M CS MS gain adjusted',scen)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
