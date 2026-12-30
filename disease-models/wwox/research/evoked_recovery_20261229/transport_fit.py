"""Fixed two-class test with an independent check on other transcripts.
Compare fractions of neuronal RNA in equally weighted class profiles, not cell numbers.
"""
from substitute import Path,sys,np,targets,tab,groups
import csv
def fit(x,y):
    # For every gene i, (1 + k*(v_i-1)) = observed_i * (1+c*(v_i-1)).
    m=x.copy()
    # Joint linear system in c and k. Works with a zero class mean.
    base=m[0,:2]
    delta=m[1,:2]-base
    a=np.column_stack((-y*delta,delta))
    if np.min(m[:,:2].max(0))<=0 or np.linalg.matrix_rank(a)<2:return 'unsupported',None
    c,k=np.linalg.solve(a,(y-1)*base)
    if not 0<=c<k<=1:return 'outside',None
    z=m[0]+c*(m[1]-m[0])
    t=m[0]+k*(m[1]-m[0])
    pred=np.divide(t,z,out=np.full_like(z,np.nan),where=z>0)
    assert np.allclose(pred[:2],y)
    return 'possible',[c,k,*pred[2:]]
def run(d,out):
    obs={x['gene']:np.array([int(x[s]) for s in ['C1','C2','K1','K2','K3','K4']]) for x in csv.DictReader((out/'junction_genes.tsv').open(),delimiter='\t') if x['panel']=='cds' and x['quality']=='exact'}
    size=np.array([int(x['reads']) for x in csv.DictReader((out/'library.tsv').open(),delimiter='\t') if x['panel']=='cds'])
    pair=np.log(np.array([obs[t] for t in targets[:2]])/size)
    rows=[];sc=[]
    data=list(groups(d))
    for bins in [1,5]:
        for age in ['75_135','45_180']:
            for cutoff in [10,30,60]:
                zb=[(id,z) for id,x,z in data if id[7]=='tel' and id[8]==bins and id[11]>=cutoff and id[12]>.99 and (age=='45_180' or 75<=id[6]<=135)]
                for omit in range(-1,6):
                    y=np.exp(np.mean(pair[:,[j for j in range(2,6) if j!=omit]],axis=1)-np.mean(pair[:,[j for j in range(2) if j!=omit]],axis=1))
                    possible=[];supported=0
                    for i,z in zb:
                        status,result=fit(z,y)
                        supported+=status!='unsupported'
                        if result is None:continue
                        possible.append(result)
                        rows.append([bins,age,cutoff,omit,i[0],i[1],i[11],*y,*result])
                    def hits(r):
                        ts=dict(zip(targets[2:],r[2:]))
                        return all(ts[k]<1 for k in ['SYN1','SNAP25','SYT1','SLC17A7']) and ts['GAD1']>1
                    sc.append([bins,age,cutoff,omit,*y,len(zb),supported,len(possible),sum(hits(r) for r in possible)])
    tab(out/'joint.tsv','bins age limit omit target8 target10 n supported feasible other_signs',sc)
    tab(out/'joint_possible.tsv','bins age limit omit study stratum support target8 target10 control_GABA KO_GABA '+' '.join(targets[2:]),rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
