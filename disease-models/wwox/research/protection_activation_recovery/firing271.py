"""Within-cell and between-genotype diagnostics on public eLife 71424 tables."""
from pathlib import Path
import numpy as np
from itertools import combinations
import xlrd,sys,csv,hashlib,urllib.request


def tables(cache):
    cache.mkdir(parents=True,exist_ok=True)
    data={}
    for i,line in enumerate(Path(__file__).with_suffix('.sha256').read_text().splitlines()):
        h,k=line.split()
        p=cache/k
        if not p.exists():
            u='https://pmc-oa-opendata.s3.amazonaws.com/PMC8651295.1/'+k
            p.write_bytes(urllib.request.urlopen(u,timeout=40).read())
        assert hashlib.sha256(p.read_bytes()).hexdigest()==h
        sheet=xlrd.open_workbook(p).sheet_by_index(0)
        n=[277,16,24,11,19,9][i]
        ids=sheet.col_values(0)[1:n+1]
        data[['1','5B','5C','5D','5E','6B'][i]]=(ids,sheet)
    return data


def evaluate(cache,out):
    data=tables(cache)
    rows=[]
    def record(sec,key,val):
        rows.append([sec,key,round(float(val),8)])
    for a,b in combinations(data,2):
        record('IDs',a+'_'+b,len(set(data[a][0])&set(data[b][0])))
    ids,s=data['5B']
    x,y,z=np.array([s.row_values(i)[1:4]for i in range(1,len(ids)+1)]).T
    for label,v in [('10G',x),('2.5G',y),('2.5G_plus_15L',z),('delta',z-y),('fold',z/y)]:
        record('5B',label+'_mean',v.mean())
        record('5B',label+'_median',np.median(v))
        record('5B',label+'_omit_min',(sum(v)-max(v))/(len(v)-1))
        record('5B',label+'_omit_max',(sum(v)-min(v))/(len(v)-1))
    record('5B','positive',sum(z>y))
    record('5B','group_mean_ratio',z.mean()/y.mean())
    record('5B','corr_baseline_delta',np.corrcoef(y,z-y)[0,1])
    record('5B','corr_baseline_ratio',np.corrcoef(y,z/y)[0,1])
    record('5B','corr_10G_delta',np.corrcoef(x,z-y)[0,1])
    base={k:q for k,q in zip(ids,z/y)}
    ids,s=data['5C']
    a=np.array([[float(j) if j!='' else np.nan for j in s.row_values(i)[1:9]] for i in range(1,len(ids)+1)])
    assert np.array_equal(np.sum(np.isfinite(a),axis=0),[24,5,5,6,7,7,5,17])
    for j in range(1,8):
        mask=np.isfinite(a[:,j])
        k=s.cell_value(0,j+1).split()[0]
        shared=[i for i in np.flatnonzero(mask) if ids[i] in base]
        record('5C',k+'_shared5B',len(shared))
        if j==7:
            assert len(shared)==16
            assert np.allclose([base[ids[i]]for i in shared],a[shared,j],atol=1e-10,rtol=0)
        record('5C',k+'_measured',sum(mask))
        record('5C',k+'_above1',sum(a[mask,j]>1))
        record('5C',k+'_median',np.nanmedian(a[:,j]))
        overlap=mask&np.isfinite(a[:,7])
        record('5C',k+'_common15',sum(overlap))
        if j<7 and sum(overlap)>0:
            record('5C',k+'_15higher',sum(a[overlap,7]>a[overlap,j]))
    record('5C','complete',np.isfinite(a).all(1).sum())
    record('5C','n_values',np.isfinite(a).sum())
    for fig,cols in [('5D',4),('6B',3)]:
        ids,s=data[fig]
        r=np.array([[float(v) if v!='' else np.nan for v in s.row_values(i)[1:cols+1]] for i in range(1,1+len(ids))])
        for j in range(1,cols):
            record(fig,'value'+str(j),np.nanmean(r[:,j]))
            record(fig,'n'+str(j),np.isfinite(r[:,j]).sum())
            record(fig,'increased_vs_previous'+str(j),sum(r[:,j]>r[:,j-1]))
    ids,s=data['5E']
    assert s.col_values(1)[1:20]==['WT']*9+['Kcnj11 KO']*10
    v=np.array(s.col_values(3)[1:20])
    assert np.all(v>0)
    index=np.array(list(combinations(range(19),9)))
    for label,u in [('raw',v),('log',np.log(v)),('rank',v.argsort().argsort()+1)]:
        total=u.sum()
        f=u[index].sum(1)
        dif=f/9-(total-f)/10
        a,b=u[:9],u[9:]
        diff=a.mean()-b.mean()
        record('5E',label+'_mean_WT',a.mean())
        record('5E',label+'_mean_KO',b.mean())
        record('5E',label+'_diff',diff)
        record('5E',label+'_two_sided',np.mean(abs(dif)>=abs(diff)-1e-10))
        leave=np.r_[(a.sum()-a)/8-b.mean(),a.mean()-(b.sum()-b)/9]
        record('5E',label+'_leave_min',leave.min())
        record('5E',label+'_leave_max',leave.max())
    record('5E','WT_up',sum(v[:9]>1))
    record('5E','KO_up',sum(v[9:]>1))
    record('5E','WT_higher_crosspairs',(v[:9,None]>v[None,9:]).sum())
    with (out/'firing271.tsv').open('w',newline='')as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['panel','diagnostic','value'])
        writer.writerows(rows)


if __name__=='__main__':
    evaluate(Path(sys.argv[1]),Path(sys.argv[2]))
