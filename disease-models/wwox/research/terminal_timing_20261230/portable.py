"""Offline checks from deposited aggregates. Python 3.12 with numpy and requests.
Rebuilding these summaries cannot independently validate the source files.
"""
from pathlib import Path
import math,sys,shutil,tempfile,subprocess,csv,os
root=Path(__file__).resolve().parent
def run():
  def rows(t):
    with (root/(t+'.tsv')).open()as f:return list(csv.DictReader(f,delimiter='\t'))
  with tempfile.TemporaryDirectory() as temp:
    d=Path(temp)
    inp='chain observed shared qc postnatal normal normal_by_label mapping panel cdf other_mate'.split()
    for t in inp:shutil.copyfile(root/(t+'.tsv'),d/(t+'.tsv'))
    checks=[]
    def execute(s,*args):
        p=subprocess.run([sys.executable,'-B',root/(s+'.py'),*args],check=True,cwd=d,env={**os.environ,'PYTHONHASHSEED':'0'})
    execute('phase_sensitivity',d)
    execute('shift',d)
    execute('return_window',d)
    execute('bounds',d,d)
    execute('offset',d)
    for s in ('adult','guard','mixture','odds','rates','boundary','scale'):execute(s,d,d)
    execute('choices',d)
    execute('verify_selection')
    execute('technical',d,d)
    import orientation
    orientation.estimate(d)
    execute('fragment_bounds',d)
    execute('trace_pair',d)
    execute('withdraw',d)
    execute('org',root.parent/'inhibitory_charge_20261230',d)
    for t in sorted(d.glob('*.tsv')):
        if t.stem in inp:continue
        assert t.read_bytes()==(root/t.name).read_bytes(),t.name
        checks.append(t.name)
    print('Rebuilt identically from aggregate inputs:',len(checks),', '.join(checks))
  z=rows('qc')
  assert len(z)==20 and len(set(t['gsm']for t in z))==10
  assert sum(int(t['reads'])for t in z)==538274725
  assert all(t['rank_own']=='1' for t in rows('matching'))
  paths=[t for t in rows('dual')if t['class']=='InhibNeuron'and t['selection']=='both' and t['path']=='only172']
  assert (len(paths),sum(int(t['units'])for t in paths),max(int(t['max_cell'])for t in paths))==(7,26,25)
  for t in rows('cdf'):
    assert math.isclose(float(t['ctrl_small'])/float(t['ko_small']),float(t['q_upper']),rel_tol=1e-6)
  print('Verified totals, profile ranks, inhibitory support and 21 conditional CDF bounds')
if __name__=='__main__':run()
