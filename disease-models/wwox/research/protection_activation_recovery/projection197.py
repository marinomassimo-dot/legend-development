"""Descriptive stress test transferring two background fractions at a time.
python3 projection197.py OUTPUT. No fitting of cellular abundances.
"""
from junction197 import *
def main(out):
    x=[r for r in read('source196.tsv')if r['model']=='S_CTX'and r['scale']=='TPM']
    z=np.array([[float(r[k])for k in list(x[0])[3:]]for r in x])
    inc=z[:,2]+z[:,4]+z[:,5]
    total=z.sum(1)
    F=inc/total
    refs=read('ref197.tsv')
    answer=[];miss=[]
    for y,t in [('Emx',g)for g in ['PV','Gad2','SST','VIP']]+[('P15','P7'),('P30','P110')]:
        subs=['all']+list(clock)if y=='Emx'else ['all']
        for sub in subs:
            for k in ['fraction','frac5','frac3']:
                a,b=[next(r[k]for r in refs if r['group']==g and r['sub']==sub)for g in [y,t]]
                if 'NA'in [a,b] or a==b:continue
                a,b=map(float,(a,b))
                q=(F-a)/(b-a)
                z0,z1=q[:4].mean(),q[4:].mean()
                z2,z3=[(np.mean(inc[ix])/np.mean(total[ix])-a)/(b-a)for ix in [slice(None,4),slice(4,None)]]
                answer.append([y,t,sub,k,a,b,z0,z1,z1-z0,z2,z3,int(sum((q[:4]<0)|(q[:4]>1))),int(sum((q[4:]<0)|(q[4:]>1)))])
                if sub=='all'and k=='fraction':
                    for r,f,w in zip(x,F,q):miss.append([y,t,r['library'],f,w,'outside'if w<0 or w>1 else 'inside'])
    write(out,'projection','low high exposure side a b control loss shift from_total_ctrl from_total_loss miss_ctrl miss_loss',answer)
    write(out,'extrapolation','low high library observed inferred projection_status',miss)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
