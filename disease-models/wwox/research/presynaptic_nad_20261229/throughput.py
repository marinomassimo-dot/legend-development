"""eLife 19749 Fig 4 source data 1 and 3. Contrast fractional vs ATP-normalized label.
No inferred pairing across workbooks. Use triplet blocks only as a layout sensitivity.
"""
from pathlib import Path
import statistics as st,sys,hashlib
from sheet import sheets
from fraction_tables import emit

def book(i,digest):
    p=Path(sys.argv[1])/f'elife-19749-fig4-data{i}.xlsx'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
    return next(sheets(p.read_bytes()))[1]
a=book(1,'e981fc65ec26d68213da3069ffbff0413c51cae2a826e3f02a5d9e7098c4a947')
b=book(3,'b4c6ef8421b6630d56d1329419ed27dc9a45509fccd37e355ab03a33b4fb1a3d')
rounded=lambda xs:[round(x,6) for x in xs]
comp=[]
for label,summary,start,blocks in [('control',4,22,3),('Sarm1KO',6,43,3),('Nampt',8,64,4),('cytNmnat1',10,92,3),('deamidase',12,113,3),('cytNmnat1_NR',14,155,3),('deamidase_SN_NR',16,134,3)]:
    group=[]
    for off in [0,1]:
        detail=[-float(a['AA'+str(start+7*k+3*off+h)]) for k in range(blocks) for h in range(3)]
        values=[-float(a[col+str(summary+off)]) for col in 'CDEFGHIJKLMN'[:blocks*3]]
        if rounded(sorted(detail))!=rounded(sorted(values)):
            print(label,off,'summary differs from AA',rounded(detail),rounded(values))
        assert abs(st.mean(values)-float(a['P'+str(summary+off)]))<1e-6
        leave=[st.mean(detail[:j]+detail[j+3:]) for j in range(0,len(detail),3)]
        comp.append([label,'cut' if off else 'uncut',summary+off,len(values),*rounded([st.mean(values),st.stdev(values),st.median(values),st.mean(detail),min(leave),max(leave)])])
emit('throughput_relative','arm exposure row wells meanPercentHour sd median detailMean minDropBlock maxDropBlock',comp)
out=[]
for label,first in [('control',6),('deamidase',9),('cytNmnat1',12),('Nampt',15),('Sarm1KO',18)]:
    d,f,u,v=[[float(b[col+str(first+h)])for h in range(3)] for col in 'DFBC']
    assert all(abs(q-z-y)<1e-10 for q,z,y in zip(d,u,v))
    assert abs(st.mean(d)/4-float(b['L'+str(first)]))<1e-6
    if first==6:ref=d
    loo=[st.mean(d[:i]+d[i+1:])/st.mean(ref[:j]+ref[j+1:]) for i in range(3)for j in range(3)]
    out.append([label,first,len(d),*rounded([st.mean(d),st.mean(f),st.mean(d)/4,st.mean(d)/st.mean(ref),min(loo),max(loo),st.mean(x/y for x,y in zip(d,f)),st.mean(x/y for x,y in zip(u,d))])])
emit('throughput_norm','arm row wells meanLabel meanPool meanLabelRate rateVsControl minDropBoth maxDropBoth meanFraction D3share',out)
