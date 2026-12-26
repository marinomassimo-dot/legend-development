"""Public transfer check of the metabolic transcript panel in Fig. 3A of PMID 25012504."""
import argparse,csv,importlib.util,tempfile
from pathlib import Path
import numpy as np
from pv_transfer import save
import redox_fork,astrostate
HERE=Path(redox_fork.__file__).parent
PINS=Path(__file__).with_suffix('.sha256')
GENES=[s.split()[1][:-4] for s in PINS.read_text().splitlines()]
CORE='SLC2A1 LDHA PDK1 HK2'.split()


def read(path):
    with path.open()as f:return list(csv.DictReader(f,delimiter='\t'))


def run(cache,out):
    spec=importlib.util.spec_from_file_location('vitamin',HERE/'vitamin-ce.py')
    v=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v)
    # Pins and IDs only for the mosaic call. Human GPI and G6PD symbols differ.
    v.PINS=PINS
    v.GENES=GENES
    base=redox_fork.PANEL,astrostate.PANEL
    records=[]
    def add(model,method,g,fc,c='NA',k='NA'):
        records.append([model,method,g.upper(),fc,c,k])
    with tempfile.TemporaryDirectory()as tmp:
        tmp=Path(tmp)
        old=redox_fork.line,redox_fork.mouse
        def line(t):
            redox_fork.PANEL=[{'G6PDX':'G6PD','GPI1':'GPI'}.get(g.upper(),g.upper()) for g in GENES]
            old[0](t)
        def mouse(t):
            redox_fork.PANEL=[g.upper() for g in GENES]
            old[1](t)
        try:
            redox_fork.line,redox_fork.mouse=line,mouse
            v.summarise(cache,tmp)
            astrostate.PANEL=sorted(set(astrostate.PANEL+[g.upper() for g in GENES]))
            r,paths,d,x,arm=astrostate.read()
            astrostate.analyse(r,d,x,arm,tmp)
            astrostate.tissue(r,paths,tmp)
        finally:
            redox_fork.line,redox_fork.mouse=old
            redox_fork.PANEL,astrostate.PANEL=base
        (out/'hiftransfer_mosaic.tsv').write_bytes((tmp/'vitamin-ce_mosaic.tsv').read_bytes())
        for s in read(tmp/'vitamin-ce_mosaic.tsv'):
            if s['bins']=='5' and s['condition']=='depth':
                for ref in ['NT','safe']:
                    add('guide',ref,s['gene'],s['fold_'+ref],s[ref+'_umi'],s['guide_umi'])
        for s in read(tmp/'vitamin-ce_transfer.tsv'):
            add(s['source']+'_'+s['class'],s['reference'],s['gene'],s['fold'],s['ctrl_umi'],s['ko_umi'])
        targets={g.upper() for g in GENES}
        for s in read(tmp/'astrostate_mouse.tsv'):
            if s['gate'] in ['state','strict','depth'] and s['gene'] in targets:
                add('GSE158684_astro',s['gate'],s['gene'],s['ratio'],s['umi0'],s['umi1'])
        for s in read(tmp/'astrostate_tissue.tsv'):
            if s['scope']=='coding' and s['gene'] in targets:
                add(s['series'],'coding_centred',s['gene'],s['centred'])
    save(out/'hiftransfer_context.tsv','model reference gene fold ctrl_UMI loss_UMI',records)
    table=[]
    for model,ref in sorted(set((s[0],s[1]) for s in records)):
        index={g:(f,u,v) for m,r,g,f,u,v in records if (m,r)==(model,ref)}
        f=[index[g][0] for g in CORE+['PKM']]
        count=sum(float(z)>1 for z in f[:4] if z!='NA')
        lowest=min([float(y) for g in CORE for y in index[g][1:] if y!='NA'],default='NA')
        table.append([model,ref,*f,count,sum(z!='NA' for z in f[:4]),lowest])
    save(out/'hiftransfer_panel.tsv','model reference SLC2A1 LDHA PDK1 HK2 PKM_total up eligible smallest_umi_either_arm',table)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mosaic',type=Path)
    p.add_argument('out',type=Path)
    a=p.parse_args()
    run(a.mosaic,a.out)
