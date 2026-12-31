"""OOXML source table checks for two public eLife articles."""
from pathlib import Path
import xml.etree.ElementTree as ET,zipfile,sys,hashlib
import numpy as np
from bulk import save
def collect(p):
    with zipfile.ZipFile(p)as z:
        def xml(k):return ET.fromstring(z.read('xl/'+k+'.xml'))
        strings=[''.join(t.itertext())for t in xml('sharedStrings')] if 'xl/sharedStrings.xml'in z.namelist()else []
        for j,s in enumerate(xml('workbook').find('{*}sheets'),1):
            t=xml('worksheets/sheet'+str(j))
            m={}
            for c in t.findall('.//{*}c'):
                v=c.findtext('{*}v')
                if v is None:continue
                if c.get('t')=='s':v=strings[int(v)]
                elif c.get('t') in (None,'n'):v=float(v)
                m[c.get('r')]=v
            yield s.get('name'),m
def inspect(folder):
    for p in sorted(folder.glob('elife-*.xlsx')):
        print(p.name)
        for k,m in collect(p):
            print(k,len(m),' '.join(str(a)+':'+str(b)[:29] for a,b in list(m.items())[:7]))
if __name__=='__main__':inspect(Path(sys.argv[1]))

def analyze(folder,out):
    inputs=[];rows=[]
    for paper,n in [('90632','10972563'),('55165','7190354')]:
        for fig in [3,4]:
            p=folder/f'elife-{paper}-fig{fig}-data1.xlsx'
            inputs.append([f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{n}.1/{p.name}',hashlib.sha256(p.read_bytes()).hexdigest()])
            name,x=next(collect(p))
            def row(endpoint,cond,k,cols):
                z=np.array([x[c+str(k)]for c in cols])
                rows.append([paper,fig,endpoint,cond,','.join(c+str(k)for c in cols),*[round(y,7)for y in z],*(['-']*(3-len(z))),round(z[1]/z[0],6),round(z[2]/z[0],6) if len(z)==3 else '-'])
            if paper=='90632'and fig==3:
                for k in (4,5,23,53):
                    assert x['B'+str(k)]==k-3
                    for rate,a,b in [(10,'C E G','S U W'),(20,'J L N','Z AB AD')]:
                        row('async',str(rate)+'Hz_'+str(k-3),k,a.split())
                        row('peak_normalized',str(rate)+'Hz_'+str(k-3),k,b.split())
            elif paper=='90632':
                for k in (3,4,22,52):
                    assert x['B'+str(k)]==k-2
                    row('EPSC_normalized','20Hz_'+str(k-2),k,['C','E','G'])
                row('tonic_nC','20Hz_train',21,'NOP')
                for c in 'NOP':
                    v=[x[c+str(k)]for k in range(3,21) if c+str(k)in x]
                    assert abs(np.mean(v)-x[c+'21'])<.001
                    print(c,len(v),np.mean(v))
            else:
                for k in (range(17,22) if fig==3 else range(8,13)):
                    row('IPSC_steady',str(int(x['A'+str(k)]))+'Hz',k,'BE')
    save(out/'source_files.tsv','url sha256',inputs)
    save(out/'source_checks.tsv','study fig variable condition cells WT Doc2KO Syt7KO doc_relative syt7_relative',rows)
if __name__=='__main__'and len(sys.argv)>2:analyze(*map(Path,sys.argv[1:]))
