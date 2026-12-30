"""One fixed visual cell per mouse, public Allen 2020 Patch-seq, positive and negative sweep audit.
python3 visual266.py CACHE [N_WORKERS] [start] [stop]. Local public cache, export only aggregates.
"""
from pathlib import Path
import numpy as np,re,zipfile,collections,csv,json,urllib.request as u
import xml.etree.ElementTree as ET
import h5py,hashlib,sys,io,tarfile,shutil,concurrent.futures as cf
from positive265 import detect
HOST='https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/'
RNA='https://data.nemoarchive.org/other/AIBS/AIBS_patchseq/transcriptome/scell/SMARTseq/processed/analysis/20200611/'
FILES={'meta.csv':('68d61b068b5cfcfd77c92050_20200711_patchseq_metadata_mouse.csv','2eb2a02ee1dd275b457055d6d4d57f2942d8c6d3cf329e820002010c7943c142'),
       'manifest.xlsx':('68d61b4a9560fc6f223d80f1_2021-09-13_mouse_file_manifest.xlsx','84078977810f76ccf83cf94d110d664f349c8b69166b0ac5e71fea944012f7be')}
def sha(b):return hashlib.sha256(b).hexdigest()
def get(q):
    q.mkdir(parents=True,exist_ok=True)
    for name,(url,s) in FILES.items():
        p=q/name
        if not p.is_file():p.write_bytes(u.urlopen(HOST+url,timeout=60).read())
        assert sha(p.read_bytes())==s
    z=zipfile.ZipFile(q/'manifest.xlsx')
    text=[s.text for s in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('.//{*}t')]
    rr=ET.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('.//{*}row')
    rows=[]
    for t in rr:
        d=[]
        for c in t:
            v=c.find('{*}v')
            d.append(None if v is None else text[int(v.text)]if c.get('t')=='s'else v.text)
        rows.append(d)
    m=[dict(zip(rows[0],x))for x in rows[1:]]
    return m
def selected(q,m):
    r=[x for x in csv.DictReader((q/'meta.csv').open())if x['T-type Label'].startswith('Pvalb')]
    by=collections.defaultdict(list)
    for t in r:by[t['donor_id']].append(t)
    assert len(r)==888 and len(by)==362 and len(set(t['transcriptomics_sample_id']for t in r))==888
    files={x['cell_specimen_id']:x for x in m if x['technique']=='intracellular_electrophysiology'}
    out=[]
    for d,ls in sorted(by.items()):
        r=min(ls,key=lambda v:sha(('LL4VIS266/'+v['cell_specimen_id']).encode()))
        x=files[r['cell_specimen_id']]
        assert '_ses-'+r['ephys_session_id']+'_'in x['file_name']
        assert x['archive_uri'].startswith('https://api.dandiarchive.org/api/assets/')
        out.append((r,x))
    return out

def matrix(q,m,cat):
    stem='20200513_Mouse_PatchSeq_Release_'+cat
    a=q/(cat+'.csv')
    if not a.is_file():
        with u.urlopen(RNA+stem+'.v2.csv.tar',timeout=160) as z,tarfile.open(fileobj=z,mode='r|*') as tf:
            for item in tf:
                if item.name.endswith('.csv') and item.isfile():
                    with a.with_suffix('.tmp').open('wb') as o:shutil.copyfileobj(tf.extractfile(item),o)
                    a.with_suffix('.tmp').replace(a)
    spec=next(x for x in m if x['file_name']==stem+'.csv')
    assert a.stat().st_size==int(spec['file_size'])
    with a.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==spec['sha256_checksum']
    return a
def sweep(raw,sess):
    rows=[]
    with h5py.File(io.BytesIO(raw),'r')as f:
        assert f['general/session_id'][()].decode()==sess
        for p in f['stimulus/presentation'].values():
            key=p.attrs['stimulus_description']
            if 'C1LS' not in key and not key.lower().startswith(('subthreshold','x1ps_subthresh','x3lp_rheo','x4ps_suprathresh')):continue
            i=int(p.attrs['sweep_number']);y=f['acquisition'][f'data_{i:05d}_AD0']
            assert int(y.attrs['sweep_number'])==i
            rate=p['starting_time'].attrs['rate']
            if y['starting_time'].attrs['rate']!=rate:continue
            if abs(y['starting_time'][0]-p['starting_time'][0])>1e-5:continue
            if rate<10000:continue
            a=p['data'][:]*float(p['data'].attrs['conversion']*1e12)
            steps=np.flatnonzero(abs(np.diff(a))>.2)+1
            if len(steps)<2:continue
            b,e=map(int,steps[-2:])
            if b<rate*.25 or abs((e-b)/rate-1)>.0005:continue
            delta=a[b]-a[b-1]
            amp=round(float(delta))
            if abs(delta-amp)>.11 or amp==0:continue
            v=y['data'][:]*float(y['data'].attrs['conversion']*1000)
            if len(v)<e or not np.isfinite(v[b-int(.15*rate):e]).all():continue
            pre=v[b-int(.1*rate):b];base=float(pre.mean())
            stable=-105<base<-38 and pre.max()<-20 and abs(pre[:len(pre)//3].mean()-pre[2*len(pre)//3:].mean())<5
            out=dict(sweep=i,pA=amp,label=key,stable=bool(stable),v=base,pre_sd=float(pre.std()),
                     hold=float(a[b-1]),end=float(v[e-int(.1*rate):e].mean()))
            for k,th in [('base',-10),('low',-20)]:
                t=np.array(detect(v,rate,b,e,th,20),float)*1000/rate
                out[k]=[len(t),round(float(t[0]),6)if len(t)else None,int(sum(t<600)),int(sum(t<100)),int(sum((t>=500)&(t<600)))]
            rows.append(out)
    return sorted(rows,key=lambda x:x['sweep'])
def collect(q,workers,start,stop):
    assets=selected(q,get(q));work=q/'audited';work.mkdir(exist_ok=True)
    print('fixed',len(assets),sum(int(x['file_size'])for r,x in assets),'example',sum(r['ephys_session_id']=='606098055'for r,x in assets),flush=True)
    def task(pair):
        t,x=pair;out=work/(t['cell_specimen_id']+'.json')
        if out.exists():
            cached=json.loads(out.read_text())
            if cached.get('rows') or cached.get('protocols')=='C_and_X':return True
        try:
            raw=u.urlopen(x['archive_uri'],timeout=125).read()
            assert len(raw)==int(x['file_size']) and sha(raw)==x['sha256_checksum']
            y=sweep(raw,t['ephys_session_id'])
            tmp=out.with_suffix('.tmp')
            tmp.write_text(json.dumps({'digest':sha(raw),'rows':y,'protocols':'C_and_X'},allow_nan=False))
            tmp.replace(out)
            return True
        except Exception as e:
            print(t['ephys_session_id'],type(e).__name__,str(e)[:95],flush=True);return False
    n=0
    with cf.ThreadPoolExecutor(max_workers=workers) as pool:
        for i,ok in enumerate(pool.map(task,assets[start:stop]),1):
            n+=int(ok)
            if i%20==0:print('usable',n,'of',i,flush=True)
    print('complete',n,'of',len(assets[start:stop]),flush=True)
if __name__=='__main__':collect(Path(sys.argv[1]),*[int(v)for v in (sys.argv[2:]+['2','0','99999'][len(sys.argv)-2:])])
