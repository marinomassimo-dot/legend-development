"""Prediction sensitivity, repeated deletion of one type before cross-validation.
Run python3 stress188.py CACHE OUT after fit188.py.
"""
from fit188 import *
def run(cache,out):
    tbl=[]
    for arm,j in [('v1',2),('v1',3),('m1',2)]:
        data=obs(cache/(arm+'.xlsx'),j)
        for group in ('all','Pvalb','Sst'):
            keys=[k for k in data if group=='all' or data[k]['class']==group]
            for feature in ['Kcnc1','Kcnc2','Cacna1g','HW']:
                diff=[];rhos=[]
                for omit in ['none']+keys:
                    use=[data[k] for k in keys if k!=omit]
                    m=np.array([i['class'] for i in use])
                    x=np.array([i[feature] for i in use])
                    y=np.array([i['AI'] for i in use])
                    base=np.stack([m==c for c in sorted(set(m))],axis=1).astype(float)
                    y0=pred(base,y)
                    y1=pred(np.column_stack([base,x]),y)
                    diff.append(err(y,y0)-err(y,y1))
                    rhos.append(r(residual(x,m),residual(y,m)))
                tbl.append([arm,j,group,feature,len(keys),sum(x>0 for x in diff[1:]),
                            *fmt([diff[0],min(diff[1:]),max(diff[1:]),min(rhos[1:]),max(rhos[1:])]),
                            keys[np.argmin(diff[1:])],keys[np.argmax(diff[1:])]])
    write_table(out/'stress188.tsv','area sheet class feature n improvement_count base_gain min_gain max_gain min_r max_r worst_omission best_omission',tbl)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
