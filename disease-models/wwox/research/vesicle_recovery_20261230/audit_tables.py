"""Recompute tables in an empty directory and compare bytes. Count files are aggregates, no FASTQs."""
import argparse,sys,subprocess,tempfile,shutil,hashlib,os
from pathlib import Path
src=Path(__file__).resolve().parent
def verify(d,early,primary):
    cmds=[['read_analysis',d/'ves'],['replay',d/'ves'],['short_compare',d,'hs'],['short_controls','hs'],
          ['a1_decompose'],['swap'],['underfill'],['transfer'],['salvage'],['kinetics']]
    inputs=['nuclei.tsv','input_panel.tsv','homology.tsv','a1_inputs.tsv','short_reads.sha256','read.sha256']
    if not early:
        cmds.append(['geometry',d/'ves'])
        inputs.append('offset.sha256')
    if primary:
        cmds.extend([['peak_bounds',d/'bms.xlsx'],['trace_audit',d/'bms.xlsx'],['ampk',d],['covariance',d/'bms.xlsx'],
            ['mixture',d,'92'],['mixture',d,'100'],['short_compare',d,'mm92'],['short_controls','mm92']])
        inputs.extend(['geo.sha256','a1.sha256'])
    with tempfile.TemporaryDirectory() as work:
        root=Path(work)
        for f in inputs:shutil.copyfile(src/f,root/f)
        for args in cmds:
            subprocess.run([sys.executable,'-B',src/(args[0]+'.py'),*args[1:]],check=True,cwd=root,
                      env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONHASHSEED='0'))
        n=0
        for f in sorted(root.iterdir()):
            if f.name in inputs:continue
            if (src/f.name).read_bytes()!=f.read_bytes():raise ValueError(f.name+' differs')
            print('match',f.name,hashlib.sha256(f.read_bytes()).hexdigest())
            n+=1
        print(n,'tables reproduced from selected inputs. Not a complete reprocessing of every source.')
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('directory',type=Path)
    a.add_argument('--early',action='store_true')
    a.add_argument('--primary',action='store_true')
    b=a.parse_args()
    verify(b.directory.resolve(),b.early,b.primary)
