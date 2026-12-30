"""Public mouse Figshare data for Fig 2 of PMID 37774097.
python3 dual253.py SOURCE.prism OUT
Read only the four numerical input tables. Report aggregates only. No raw file redistribution.
"""
import numpy as np
from pathlib import Path
from ph242 import save
import csv,io,sys,hashlib,itertools,zipfile,json,math

PIN='05613213c28b05ffb0241c0e650113cc3fab00bb079209e975512e80082349e6'
def exclusion(s):
    drop=set()
    for entry in s.get('cellAttributes',[]):
        if 'EXCLUDED' in entry.get('attributes',[]):
            x=list(map(int,entry['rows'].split('~')))
            assert 0<len(x)<=2
            drop.update(range(x[0],x[-1]+1))
    return drop
def parse(src):
    assert hashlib.sha256(src.read_bytes()).hexdigest()==PIN
    with zipfile.ZipFile(src)as z:
        def js(key):return json.loads(z.read(key))
        doc=js('document.json')
        assert len(doc['sheets']['data'])==4
        for t in doc['sheets']['data']:
            obj=js('data/sheets/'+t+'/sheet.json')
            title=obj['title']
            kind='K' if '(K+, column)'in title else 'NE'
            code=title.split()[0]+'_'+kind
            w=obj['table'];assert w['format']=='column'
            raw=list(csv.reader(io.StringIO(z.read('data/tables/'+w['uid']+'/data.csv').decode())))
            y=np.array([[float(v)if v else np.nan for v in row[1:]]for row in raw])
            assert y.shape[1]==2
            levels=[];ex=set()
            for k in w['dataSets']:
                d=js('data/sets/'+k+'.json')
                levels.append(float(d['title']))
                assert len(d['replicates'])==1
                ex|=exclusion(d['replicates'][0])
            assert sorted(levels)==[2.5,5.]
            yield code,y[:,np.argsort(levels)],np.array([j not in ex for j in range(len(raw))])
def paired_p(d):
    # Two-sided Student tail by a tangent substitution of the t density.
    n=len(d);df=n-1
    t=abs(d.mean())*math.sqrt(n)/d.std(ddof=1)
    theta=math.atan(t/math.sqrt(df))
    x,w=np.polynomial.legendre.leggauss(48)
    den=math.sqrt(math.pi)*math.gamma(df/2)/(2*math.gamma((df+1)/2))
    r=(math.pi/2-theta)/2
    return (np.cos(theta+r*(x+1))**(df-1))@w*r/den
def run(src,out):
    expected={'Posterior_K':(7,0.),'Posterior_NE':(5,.0378),'Anterior_K':(7,.0012),'Anterior_NE':(7,.0360)}
    rows=[]
    for key,data,use in parse(src):
        assert key in expected
        finite=np.isfinite(data).all(1)
        for mask,condition in [(use&finite,'as_flagged'),(finite,'all_complete')]:
            z=data[mask]
            d=z[:,1]-z[:,0]
            m=len(d)
            p=paired_p(d)
            if condition=='as_flagged':
                n,ref=expected[key];assert n==m
                assert (p<.0001 if not ref else abs(p-ref)<.000051),(key,p)
            alt=np.array(list(itertools.product([-1,1],repeat=m)))@d
            extreme=int((np.abs(alt)>=abs(d.sum())-1.e-9).sum())
            omitted=(d.sum()-d)/(m-1)
            rows.append([key,condition,len(data),finite.sum(),(finite&~use).sum(),m,*z.mean(0),d.mean(),
             np.median(d),int((d>0).sum()),omitted.min(),omitted.max(),p,extreme,len(alt),extreme/len(alt)])
    save(out/'dual253.tsv','source_label sensitivity rows complete flagged_complete paired low_mean high_mean high_minus_low median_difference higher omit_min omit_max p_t two_tail flips flip_fraction',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
