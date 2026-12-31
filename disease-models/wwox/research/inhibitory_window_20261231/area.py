"""Compare true areas to control scatter. Units fC = pA ms."""
from injection import np,sys,Path,save,observations,mix,synth,t,window
from holding import vc_match,stats,defaultdict
def integral(x,l,u,start,end):
    return (window(x,l,u)-window(x,start,end))*(u-l)
def run(rows,out):
    summary=[];error=[]
    for rule in ['all','stable']:
        bg=mix(rows,rule)
        for ref,l,u in [('train',-390,-355),('local',-15,-2)]:
            for a,b in [(4,16),(2,55),(2,110),(2,220),(60,110)]:
                noise=integral(bg,a,b,l,u)
                for scale in [1.5,3,6]:
                    models=synth(scale)
                    vals={key:integral(w,a,b,l,u) for key,w in models.items()}
                    cut=.5*(vals['amount']+vals['reference'])
                    for kind,v in vals.items():
                        y=noise+v
                        error.append([rule,ref,a,b,scale,kind,len(y),round(v,5),round(cut,5),sum(y>cut),round(np.median(abs(noise)),4),*stats(y)])
        groups=defaultdict(list)
        for i,s,h,(r,x,y),m in vc_match(rows,rule):
            groups[i,h].append(x.astype(float)-np.mean([k for _,k,_ in m],axis=0,dtype=float))
        idx=sorted({i for i,h in groups if (i,-55)in groups and (i,-70)in groups})
        for typ,X in [('ordered_controls',bg),('connected',np.stack([np.mean(groups[i,-55],0)-np.mean(groups[i,-70],0)for i in idx]))]:
            for a,b in [(-350,-310),(-350,0),(-350,220),(2,55),(2,110),(2,220),(60,110),(110,220)]:
                for ref,l,u in [('train',-390,-355),('local',-15,-2)]:
                    if ref=='local'and a<0:continue
                    y=integral(X,a,b,l,u)
                    summary.append([rule,typ,ref,a,b,len(y),*stats(y)])
    save(out/'area.tsv','rule comparison baseline start end experiments positive q25 median q75 mean leave_low leave_high',summary)
    save(out/'area_check.tsv','rule baseline start end scale scenario experiments added midpoint above median_abs_error positive q25 median q75 mean leave_low leave_high',error)
if __name__=='__main__':run(observations(Path(sys.argv[1]),33,100)[1],Path(sys.argv[2]))
