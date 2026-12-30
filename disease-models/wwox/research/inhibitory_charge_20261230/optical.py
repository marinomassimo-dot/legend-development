"""Public aggregate sensitivity on PMC11484818 Source Data. python3 optical.py CACHE OUT."""
import sys,hashlib,zipfile,urllib.request,xml.etree.ElementTree as ET,re
from pathlib import Path
from statistics import mean
from collections import defaultdict
from isoforms import emit
url='https://pmc-oa-opendata.s3.amazonaws.com/PMC11484818.1/41467_2024_53074_MOESM4_ESM.xlsx'
def read(d):
    p=d/'orchid.xlsx'
    if not p.exists():urllib.request.urlretrieve(url,p)
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='830e59a2a28adbc9962028b698fdd0b321470b5d32c392be16e4046b967fc535'
    book=zipfile.ZipFile(p)
    strings=[''.join(t.itertext()) for t in ET.fromstring(book.read('xl/sharedStrings.xml')).findall('{*}si')]
    def rows(sheet):
        xml=ET.fromstring(book.read('xl/worksheets/sheet%d.xml'%sheet))
        for r in xml.find('{*}sheetData'):
            if int(r.get('r'))<4:continue
            vals={}
            for c in r:
                v=c.findtext('{*}v')
                if v is not None:vals[re.sub('[0-9]','',c.get('r'))]=strings[int(v)] if c.get('t')=='s' else v
            yield vals
    for sheet,panel,cols in [(4,'4b','ABCDEF'),(4,'4d','HIJKLM'),(13,'S8b','ABCDE'),(13,'S8c','GHIJK')]:
        phases=['baseline']+(['pre'] if sheet==4 else [])+['post','late']
        obs={}
        for r in rows(sheet):
            if not r.get(cols[0]):continue
            label=r[cols[0]],r[cols[1]]
            assert label not in obs
            obs[label]={phase:float(r[k]) for k,phase in zip(cols[2:],phases) if r.get(k) not in [None,'NA','']}
        yield panel,phases,obs

def main(d,out):
    summary=[]
    for panel,phases,obs in read(d):
        for subset in ('available','complete'):
            for phase in phases[1:]:
                rec=defaultdict(list)
                for (name,_),v in obs.items():
                    if subset=='complete' and len(v)!=len(phases):continue
                    if phase in v and 'baseline' in v:rec[name].append((v['baseline'],v[phase]))
                total=[z for block in rec.values() for z in block]
                if not total:continue
                delta=[b-a for a,b in total]
                dif=[mean(b-a for a,b in z) for z in rec.values()]
                omit=[mean(dif[:i]+dif[i+1:]) for i in range(len(dif))] if len(dif)>1 else []
                summary.append([panel,subset,phase,len(obs),len(total),len(dif),max(map(len,rec.values())),mean(a for a,b in total),mean(b for a,b in total),mean(delta),sum(v>0 for v in delta),sum(a<0<b for a,b in total),mean(dif),sum(v>0 for v in dif),min(omit,default=None),max(omit,default=None)])
    emit(out/'optical.tsv','panel subset phase listed paired_cells recordings max_cells_record baseline phase_mean delta_cells positive_delta negative_to_positive delta_recordings positive_recordings omit_record_min omit_record_max',summary)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
