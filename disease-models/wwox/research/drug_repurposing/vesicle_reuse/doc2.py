"""Public Purkinje datasets (eLife 55165). Do not combine amplitudes across stages."""
from source import *
def sheet(d,k):
    fn=d/f'elife-55165-fig{k}-data1.xlsx'
    name,q=next(read(fn,[1]))
    assert name.startswith(f'Figure {k}')
    return q
def run(d):
    src=[dict(file=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),url='https://pmc-oa-opendata.s3.amazonaws.com/PMC7190354.1/'+f.name) for f in sorted(d.glob('elife-55165-fig*-data1.xlsx'))]
    save('doc2_sources.tsv',src)
    q=sheet(d,2);z=[]
    for group,c in [('WT','C'),('KO','G')]:
        v=[q[c+str(i)]for i in range(5,38) if c+str(i)in q]
        z.append(dict(group=group,n=len(v),mean=st.mean(v),median=st.median(v),se=st.stdev(v)/math.sqrt(len(v))))
    save('doc2_inputs.tsv',z)
    rows=[]
    for f,base in [(3,17),(4,8)]:
        q=sheet(d,f)
        for k in range(base,base+5):
            hz,a,s,h,b,t=[q[c+str(k)]for c in 'ABCDEF']
            assert h==hz
            rows.append(dict(fig=f,hz=h,WT=a,WTse=s,KO=b,KOse=t,change=b-a,se_independent=math.hypot(s,t),ratio=b/a,equalityIfInitialRatio=a/b))
    save('doc2_steady.tsv',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
