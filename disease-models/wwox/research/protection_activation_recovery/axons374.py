"""CC BY 4.0, PMID 32382046, supplementary MOESM4 sheet Figure 4 only."""
import hashlib,sys,zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
def load(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='d1e76ccf189da44e6410dd11592b279c0f8057affd6c4b0ff94e43c62175d5f3'
    with zipfile.ZipFile(path) as file:
        labels=[''.join(t.text or ''for t in s.findall('.//{*}t')) for s in ET.fromstring(file.read('xl/sharedStrings.xml'))]
        book=ET.fromstring(file.read('xl/workbook.xml'))
        assert book.findall('.//{*}sheet')[6].attrib['name']=='Figure 4'
        x=ET.fromstring(file.read('xl/worksheets/sheet7.xml'))
        vals={}
        for c in x.findall('.//{*}c'):
            v=c.findtext('{*}v')
            if v:vals[c.attrib['r']]=labels[int(v)] if c.attrib.get('t')=='s' else float(v)
        return vals
def run(f,o):
    from statistics import mean,median
    from csv import writer
    x=load(f)
    assert x['A1']=='Fig. 4d' and x['C4']=='ZD7288'
    y=[x['C'+str(k)]for k in range(5,17)]
    assert all(x['A'+str(k)]==k-4 and x['B'+str(k)]==1 for k in range(5,17))
    assert len(y)==12 and sum(v<1 for v in y)==7
    a=sorted(1-v for v in y)[::-1]
    om=[mean(y[:i]+y[i+1:]) for i in range(len(y))]
    with (o/'axons374.tsv').open('w')as s:
        row=writer(s,delimiter='\t',lineterminator='\n').writerow
        row('n control_mean exposed_mean exposed_median below1 below95 below75 below50 top_two_share top_three_share loo_min loo_max'.split())
        row([len(y),1,*[round(m,6)for m in (mean(y),median(y))],*[sum(v<t for v in y)for t in (1,.95,.75,.50)],*[round(m,6)for m in (sum(a[:2])/sum(a),sum(a[:3])/sum(a),min(om),max(om))]])
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
