"""Public tissue and hippocampal nuclei. Run shunt326.py OUT with cycle 308 inputs."""
from receptor308 import np,HERE,sys,Path,baseline,coverage,dump,ratio,csv
import receptor308 as r

panel=['CLCN2','SLC12A5','SLC12A2','GABRA1','GABRG2','GAD1','NPTN','HEPACAM','MLC1']
refg=['SLC12A5','GABRA1','GABRG2','NPTN']
def nuclei(out):
    r.GENES=panel
    ref={tuple(v[k]for k in 'group min_markers bins state floor gene'.split()):v for v in csv.DictReader(open(HERE/'detected308.tsv'),delimiter='\t') if v['gene']in refg}
    seen=[];rows=[]
    for key,arms in r.groups():
        data=[]
        for u,d,w,k in arms:
            cp=(w/d)@u*1e6
            data.append([len(d),u.sum(0),cp,w@u*1e6/(w@d),w@(u>0)])
        a,b=data
        for j,g in enumerate(panel):
            if g in refg:
                k=tuple(map(str,key[:5]+[g]));q=ref[k];seen.append(k)
                for m,y in zip(['control_cpm','loss_cpm','control_umi','loss_umi'],[a[2][j],b[2][j],a[1][j],b[1][j]]):
                    baseline(m,y,float(q[m]),axes=[('overlap',key[5])],reference_axes=[('overlap',int(q['support']))],settings=k,reference_settings=(q['group'],q['min_markers'],q['bins'],q['state'],q['floor'],q['gene']),atol=1.1e-6)
            rows.append(key+[g,a[0],b[0],a[1][j],b[1][j],a[2][j],b[2][j]]+[ratio(b[i][j],a[i][j])for i in [2,3,4]])
    assert coverage('detected308',ref,seen,required=ref,available=seen)['status']=='complete'
    dump(out/'cell326.tsv','group threshold bins state min_depth support gene control_n loss_n control_umi loss_umi control_cpm loss_cpm cpm_fold pooled_fold detect_fold',rows)
def tissue(out):
    r.GENES=panel
    rows=[];seen=[]
    ref={(v['study'],v['method']):v for v in csv.DictReader(open(HERE/'context308.tsv'),delimiter='\t')
          if v['target']=='GABRA1'and v['denominator']=='GABRG2'}
    for study,method,c,m,x in r.panels():
        den={g:x[g]for g in ['SLC12A5','SLC12A2','GABRG2','GAD1','HEPACAM','MLC1']}
        den['syn']=np.sqrt(x['SV2A']*x['SYT1'])
        for g in panel:
            for d,z in den.items():
                if g==d:continue
                def run(j):
                    if (z[j]<=0).any()or (x[g][j]<=0).any():return np.nan
                    shifts=[]
                    for b in np.unique(m):
                        h=j&(m==b)
                        if not ((h&c).any()and(h&~c).any()):return np.nan
                        fn=lambda a:np.log(x[g][a]/z[a]).mean()
                        shifts.append(fn(h&~c)-fn(h&c))
                    return np.exp(np.mean(shifts))
                val=run(np.ones(len(c),bool));omit=[run(j)for j in ~np.eye(len(c),dtype=bool)]
                ok=[v for v in omit if np.isfinite(v)]
                rows.append([study,method,g,d,c.sum(),(~c).sum(),min(x[g]),min(z),val,len(ok),min(ok,default=np.nan),max(ok,default=np.nan)])
                if g=='GABRA1'and d=='GABRG2':
                    h=study,method;q=ref[h];seen.append(h)
                    if q['relative']=='NA':assert not np.isfinite(val)
                    else:baseline('relative',val,float(q['relative']),axes=[('control',sum(c)),('loss',sum(~c))],reference_axes=[('control',int(q['control'])),('loss',int(q['loss']))],settings=h,reference_settings=(q['study'],q['method']),atol=1.1e-6)
    assert coverage('context308',ref,seen,required=ref,available=seen)['status']=='complete'
    dump(out/'tissue326.tsv','study method gene denominator control loss min_target min_ref fold omit_valid omit_low omit_high',rows)
if __name__=='__main__':
    dest=Path(sys.argv[1]);tissue(dest);nuclei(dest)
