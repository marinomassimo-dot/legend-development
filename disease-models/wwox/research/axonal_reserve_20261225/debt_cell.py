"""Post hoc check of inhibitory sampling, transcript denominators and connectivity candidates."""
import argparse
import csv
from pathlib import Path
import tempfile
import numpy as np
import gzip,json,zlib
import idh1,idh1_screen,mosaic,redox_fork
from pv_transfer import save

GENES='Wwox Sarm1 Nmnat2 Nadk2 Nadk Nampt Cd38 Parp1 Gjd2 Gja1'.split()

def subset(folder):
    old=idh1_screen.PINS
    try:
        idh1_screen.PINS=Path(__file__).with_name('debt_cell.sha256')
        idh1_screen.verify(folder)
    finally:
        idh1_screen.PINS=old
    fields={v['name']:v for v in json.loads((folder/'dataset.json').read_text())['metaFields']}
    def read(name):
        return np.frombuffer(gzip.decompress((folder/(name+'.gz')).read_bytes()),fields[name]['arrType'].lower())
    def labels(name):
        return [s for s,n in fields[name]['valCounts']]
    targets=[labels('gene_target').index(g) for g in ('Wwox','Non_target','Safe_target')]
    code=read('gene_target')
    region=read('region_level2')
    cls=read('neuron_type')
    keep=np.isin(code,targets)&np.isin(cls,[labels('neuron_type').index(s) for s in ('Glut','GABA')])
    arm=np.argmax(code[keep,None]==np.array(targets),axis=1)
    m={k:read(k)[keep] for k in ('source','batch','predicted_group','predicted_subclass','numRNAUMIs')}
    info=mosaic.animals(folder/'media-3.xlsx')
    m['lit']=np.array([info[name][0] for name in labels('source')])[m['source']]
    cols=[]
    for gene in GENES:
        content=zlib.decompress((folder/(gene+'.bin')).read_bytes())
        pos=2+int.from_bytes(content[:2],'little')
        assert content[2:pos].decode()==gene
        raw=np.expm1(np.frombuffer(content,'<f4',offset=pos)[keep].astype(float))*m['numRNAUMIs']/1e4
        assert np.min(raw)>=0 and np.max(np.abs(raw-np.rint(raw)))<.001
        cols.append(np.rint(raw))
    for label in ('Glut','GABA'):
        sel=cls[keep]==labels('neuron_type').index(label)
        sel&=region[keep]==labels('region_level2').index('HIP')
        yield label,arm[sel],{k:v[sel] for k,v in m.items()},np.column_stack(cols)[sel]

def run(cache,out):
    rows=[]
    for label,a,m,x in subset(cache):
        d=m['numRNAUMIs'].astype(float)
        for bands in (3,5,10):
            _,_,w=idh1.weights(a,m,d,bands,None)
            for i,ref in enumerate(('guide','NT','safe')):
                k=(a==i)&(w>0)
                for j,g in enumerate(GENES):
                    v=x[k,j]
                    rows.append([label,bands,ref,g,int((a==i).sum()),int(k.sum()),round(w[k].sum()),len(np.unique(m['lit'][k])),int(v.sum()),int((v>0).sum()),np.average(v*1e6/d[k],weights=w[k]) if k.any() else 'NA'])
    save(out/'debt_cell.tsv','class bins arm gene eligible supported weight litters molecules positive mean_cpm',rows)
    with tempfile.TemporaryDirectory() as work:
        old=redox_fork.PANEL
        try:
            redox_fork.PANEL=[g.upper() for g in GENES]
            redox_fork.line(Path(work))
        finally:
            redox_fork.PANEL=old
        with (Path(work)/'redox_fork_line.tsv').open() as f:
            lines=list(csv.reader(f,delimiter='\t'))
        save(out/'debt_controls.tsv','gene denominator KO1 KO2 KO3 KO4 WT1 WT2 fold omit_min omit_max',[r for r in lines[1:] if r[1] in ('CPM','syn','SYN1','SNAP25','SYT1','MAP2')])

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    run(a.cache,a.out)
