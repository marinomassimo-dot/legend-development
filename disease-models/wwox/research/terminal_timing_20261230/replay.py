"""Rebuild from verified research intermediates, no download. Read reproduction.md first."""
import sys,hashlib,subprocess,csv,os,shutil
from pathlib import Path
src=Path(__file__).resolve().parent
def replay(d,out):
 out.mkdir(parents=True,exist_ok=False)
 def job(key,*a):
    subprocess.run([sys.executable,'-B',src/(key+'.py'),*a],cwd=out,env={**os.environ,'PYTHONHASHSEED':'0','OPENBLAS_NUM_THREADS':'1'},check=True)
    print(key,'finished',flush=True)
 a=d/'reads';b=d/'repeat'
 for z in ('geo','public_hpc','outside','access','flag'):
    shutil.copyfile(src/(z+'.tsv'),out/(z+'.tsv'))
 prof=['P'+h+'_SC_M'+l+'_HIPP' for h,m in [('14','56'),('21','15'),('28','12'),('56','1')]for l in m]
 job('geometry',d,out)
 job('links',a,out)
 job('resolution',a,out)
 job('detector',a,b,out)
 job('identity',a,out)
 job('paired_state',d/'mosaic',out)
 job('neighbors',a,b,out)
 job('return_window',out)
 job('postnatal',d/'geo',a,out)
 job('age',d/'jog',out)
 job('shift',out)
 job('paths',d/'bed',out)
 job('terminal',a,d/'bed',out)
 job('phase_sensitivity',out)
 job('lineage',d/'cells',out,*prof)
 job('paired',d/'bed',d/'cells',out,*prof)
 job('org',src.parent/'inhibitory_charge_20261230',out)
 job('harvest',a,b,out)
 for k in ('adult','guard','mixture','odds','rates'):job(k,out,out)
 matrix=d/'GSE215425_processed_data.csv.gz'
 job('boundary',out,out)
 job('scale',out,out)
 job('technical',out,out)
 job('choices',out)
 job('search_space',a,b,out)
 job('orientation',d/'mates',out)
 job('fragment_bounds',out)
 job('trace_pair',out)
 job('withdraw',out)
 job('matching',matrix,out,out)
 job('prior',matrix,out)
 if (src/'outside_result.tsv').exists():job('outside',d/'extra','collect',out)
 if (src/'bounds.tsv').exists():job('bounds',out,out)
 if (src/'offset.tsv').exists():job('offset',out)
 for p in sorted(src.glob('*.tsv')):
    if p.stem=='coverage':continue
    q=out/p.name
    print(p.name,'ok' if q.is_file()and q.read_bytes()==p.read_bytes()else 'CHECK')
    assert q.is_file()and q.read_bytes()==p.read_bytes(),p.name
if __name__=='__main__':replay(*[Path(t).resolve()for t in sys.argv[1:]])
