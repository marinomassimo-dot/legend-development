"""Exploratory Wwox codon-only audit. Matching labels do not establish matched animals."""
import sys
from pathlib import Path
from links import read,save
from pipe_reads import run
base=Path(__file__).parent
def check(d,mode):
 rows=read(base/'outside.tsv')
 assert len(rows)==8 and all(t['sample_title'].endswith('WT/WT_F4')for t in rows)
 if mode=='prepare':
    p=d.parent/'repeat'
    d.mkdir(exist_ok=True)
    (d/'combined.tsv').write_text(''.join(v for v in (p/'combined.tsv').read_text().splitlines(True)if 'QC47:'in v))
    assert len((d/'combined.tsv').read_text().splitlines())==2
    if not (d/'scan').exists():(d/'scan').symlink_to((p/'scan').resolve())
    return
 results=[]
 for t in sorted(rows,key=lambda x:x['run_accession']):
    lab=t['sample_title'].split('_')[0]
    if lab=='HPC':continue
    if mode==lab:run(d,t)
    if mode=='collect':
        path=d/(t['run_accession']+'.counts')
        data={k:(int(x),int(y))for k,x,y,z in map(str.split,path.read_text().splitlines())}
        assert data['TOTAL'][0]==int(t['read_count'])
        results.append([t['sample_title'],t['experiment_accession'],t['run_accession'],data['TOTAL'][0],*data['Wwox:QC47:WT'],*data['Wwox:QC47:P47T']])
 if mode=='collect':
    assert len(results)==6
    save(Path(sys.argv[3])/'outside_result.tsv','label srx srr reads WT wt_q20 P47T p47t_q20',results)
if __name__=='__main__':check(Path(sys.argv[1]).resolve(),sys.argv[2])
