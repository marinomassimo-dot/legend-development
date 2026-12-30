"""Align raw positive commands to the fitted and observed author features without phenotypic labels.
Run python3 verify265.py CACHE OUT [Pvalb|IT|Sst] [output_suffix] after positive265.py.
"""
from predict265 import *
def raw(r,q,k):
    src=q/'positive'/(r['asset']+'.json')
    if not src.is_file():return {}
    z=json.loads(src.read_text())
    a={int(i):x for i,x in z['trace'].items()}
    assert a
    pos=sorted(i for i,row in a.items()if row[k][0])
    if not pos:return {}
    first=pos[0]
    exact=list(range(20,first+1,20))
    if first%20 or any(i not in a for i in exact):return {}
    if any(a[j]['seq']+1!=a[j+20]['seq']for j in exact[:-1]):return {}
    b={**r,'I':first,'bracket':first-20-.01<=r['rheo']<=first+.01,'sha':z['digest']}
    good=r['good']
    for i in sorted(set(exact+[first+20,first+100])):
        if i not in a:continue
        row=a[i]
        good=good and row['premax']<-20 and -105<row['pre']<-38 and abs(row['prechange'])<5 and not row['duplicate']
        key=str(i-first)
        if i>=first:
            count,latency,early,late=row[k]
            if count:b['lat'+key]=latency
            b['N'+key]=count;b['E'+key]=early;b['F'+key]=late
    b['clean']=good
    return b
def main(q,out,fam,suffix):
    tables=[];scores=[]
    control=[r for r in combined(q,q,'exon')[0]if r['group']==fam]
    size=dict((uid,n)for (tag,f,l),m,uid,n,md,rec in labelled(q)if f==fam)
    hashes=[]
    for r in control:
        p=q/'positive'/(r['asset']+'.json')
        if not p.is_file():continue
        hashes.append((r['asset'],json.loads(p.read_text())['digest']))
    print(len(hashes),sum(size[k]for k,h in hashes))
    manifest=hashlib.sha256(json.dumps(sorted(hashes)).encode()).hexdigest()
    for k in ('base','low','high'):
        ready=[raw(r,q,k) for r in control]
        ready=[a for a in ready if a]
        for qc in (False,True):
            subset=[a for a in ready if not qc or a['clean']]
            for prep in ('room','warm'):
                rs=[a for a in subset if a['prep']==prep]
                if not rs:continue
                for target,author in [('lat0','latency'),('lat20','late'),('lat100','')]:
                    x=[a for a in rs if target in a]
                    if not x:continue
                    y=col(x,author)if author else np.full(len(x),np.nan)
                    delta=abs(np.exp(col(x,target))-np.exp(y))
                    tables.append([k,int(qc),prep,target,len(rs),sum(a['bracket'] for a in rs),len(x),len(set(col(x,'mouse'))),np.median(np.exp(col(x,target))),np.median(delta) if author else np.nan,(delta<.5).sum()if author else np.nan,manifest])
            if not qc and k!='base':continue
            for target in ['I','lat0','lat20','lat100','N20','N100','E20','F20','E100','F100']:
                s=[a for a in subset if target in a and all(np.isfinite(a[j]) for j in ('reads','age','r','v','genes','quality'))]
                if not s:continue
                measure(s,target,'passive',['Kcnq5','Kcna1','Kcnq2','panel','Gpx1','sag'],k+str(int(qc)),scores)
    dump(out/('validation'+suffix+'.tsv'),'criteria strict series target total bracketed with_target mice median_ms median_abs_diff_ms within_half_ms input_digest',tables)
    dump(out/('rawfit'+suffix+'.tsv'),'mode family series target base feature n mice positive_or_detected slope min_train max_train base_RMSE candidate_RMSE fractional_MSE_drop min_omit_eval max_omit_eval improved_mice median_MSE_drop',scores)
if __name__=='__main__':main(*map(Path,sys.argv[1:3]),sys.argv[3]if len(sys.argv)>3 else 'Pvalb',sys.argv[4]if len(sys.argv)>4 else '265')
