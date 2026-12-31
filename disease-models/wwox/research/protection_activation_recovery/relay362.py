"""Public rat aggregate sensitivity. Source 10.7554/eLife.77791 Fig6 data 1, CC BY 4.0.
Script input elife-77791-fig6-data1.xlsx and output directory. Python NumPy SciPy only."""
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile,sys,re,hashlib
def read(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='801a1116c2f3d94536da95c785760871851edd2f2966efbdf2f9cb28a1ec8efd'
    with zipfile.ZipFile(path) as z:
        def get(k):
            root=ET.fromstring(z.read('xl/'+k+'.xml'))
            for v in root.iter():v.tag=v.tag.split('}')[-1]
            return root
        labels=[''.join(t.itertext())for t in get('sharedStrings').iter('si')]
        for i,s in enumerate(get('workbook').iter('sheet'),1):
            values={}
            for c in get('worksheets/sheet%d'%i).iter('c'):
                a=c.findtext('v')
                if a is None:continue
                if c.get('t')=='s':a=labels[int(a)]
                else:
                    try:a=float(a)
                    except ValueError:pass
                values[c.get('r')]=a
            yield s.get('name'),values
import numpy as np
from scipy.stats import t
import csv
def xl(c):
    return chr(64+c) if c<=26 else 'A'+chr(64+c-26)
def summarize(path,out):
    d=list(read(path))
    assert len(d)==6
    rows={}
    def collect(m,key,pair):
        rows.setdefault(key,[]).extend(pair)
        assert len(rows[key])==2*m
    def column(v,key):
        return np.array([a for k,a in v.items()if k.rstrip('0123456789')==key and isinstance(a,float)])
    for m in (1,2):
        a,b,c=d[m-1][1],d[m*2][1],d[m*2+1][1]
        assert all(v['C3'].startswith(f'D{m}-') for v in (a,b,c))
        for k,r,s in [('peak_pA','I','K'),('interval_ms','J','L')]:
            collect(m,k,[column(a,x)for x in [r,s]])
        for i,k in enumerate(['Ri_MOhm','Cm_pF','Vrmp_mV','Vthres_mV','Rheobase_pA']):
            collect(m,k,[column(b,xl(x+i))for x in (3,8)])
        ranges=[(3,18),(21,35)]if m==1 else [(3,13),(16,30)]
        matrices=[]
        for arm,(start,stop)in zip(['veh','NAC'],ranges):
            assert c[xl(start)+'5'].lower()==arm.lower()
            arr=np.array([column(c,xl(i))for i in range(start,stop+1)])
            assert arr.shape==(stop-start+1,6)
            matrices.append(arr)
        for i in range(6):
            collect(m,'ramp'+str(i+1),[v[:,i]for v in matrices])
            collect(m,'any'+str(i+1),[(v[:,i]>0).astype(float)for v in matrices])
        collect(m,'ramp_mean',[v.mean(1)for v in matrices])
        collect(m,'last_minus_first',[v[:,-1]-v[:,0]for v in matrices])
    with (out/'relay362.tsv').open('w',newline='')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('endpoint veh1_n nac1_n veh2_n nac2_n veh1 nac1 veh2 nac2 delta1 delta2 interaction naive_low naive_high omit_low omit_high'.split())
        for key,x in rows.items():
            n=np.array(list(map(len,x)))
            avg=np.array([a.mean()for a in x])
            v=np.array([a.var(ddof=1)for a in x])/n
            est=np.diff(avg)[::2]
            delta=est[0]-est[1]
            margin=t.ppf(.975,v.sum()**2/np.sum(v*v/(n-1)))*np.sqrt(v.sum())if v.sum()>0 else np.nan
            sims=np.concatenate([delta+sign*(avg[j]-a)/(n[j]-1)for j,(sign,a)in enumerate(zip([-1,1,1,-1],x))])
            z=[*avg,*est,delta,delta-margin,delta+margin,sims.min(),sims.max()]
            write([key,*n,*[round(float(a),6)if np.isfinite(a)else 'NA'for a in z]])
if __name__=='__main__':summarize(*map(Path,sys.argv[1:]))
