"""Secondary current ratio check in the same M1 Pvalb cells. python3 relative266.py CACHE OUT."""
from independent266 import nearest
from grid266 import *
def relative(q,out):
    r=[a for a in combined(q,q,'exon')[0]if a['group']=='Pvalb'and a['prep']=='room']
    r=[b for b in [add(t,q)for t in r]if b and b['bracket']and b['rheo']>0]
    for b in r:
        tr=json.loads((q/'positive'/(b['asset']+'.json')).read_text())['trace']
        points={int(a):v['base'][1]for a,v in tr.items()}
        for lab,amp in [('step',b['I']),('fit',b['rheo'])]:
            for ratio in [1.1,1.25,1.5,2.0]:
                b[lab+str(ratio)]=nearest(points,amp*ratio,span=20)
    table=[]
    for lab in ['step','fit']:
        for together in (0,1):
            for ratio in [1.1,1.25,1.5,2.0]:
                label=lab+str(ratio)
                a=[t for t in r if np.isfinite(t[label])and (not together or all(np.isfinite(t[lab+str(r)])for r in [1.1,1.25,1.5,2.0]))]
                X,n=features(a,'passive');x=X[:,:n];c=X[:,n:];m=col(a,'mouse')
                for ctrl in [0,1]:
                    adj=x if not ctrl else np.c_[x,col(a,'I'),col(a,'off'),col(a,'off')**2,col(a,'I')**2]
                    keys=['Kcnq5','detect','Kcna1','Kcnq2']
                    z=np.column_stack([col(a,k) if k!='detect'else col(a,'Kcnq5')>0 for k in keys])
                    ans=runmodels(adj,c,z,col(a,label),m)
                    for key,v in zip(keys,ans):
                        table.append([lab,together,ratio,ctrl,key,len(a),len(set(m)),*v])
    dump(out/'relative266.tsv','current common ratio adjusted feature n mice slope min_train max_train base_MSE candidate_MSE fractional_MSE_drop improved_mice',table)
if __name__=='__main__':relative(*map(Path,sys.argv[1:]))
