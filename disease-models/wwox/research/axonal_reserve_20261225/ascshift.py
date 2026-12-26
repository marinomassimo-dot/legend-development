"""Use the existing public cross-model gates with a targeted substrate-recycling panel."""
import argparse, tempfile
from pathlib import Path
import hiftransfer
from pv_transfer import save


def panel(cache, out, stem=Path(__file__)):
    old=hiftransfer.GENES,hiftransfer.PINS
    name=stem.stem
    pins=stem.with_suffix('.sha256')
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        try:
            hiftransfer.GENES=[s.split()[1][:-4] for s in pins.read_text().splitlines()]
            hiftransfer.PINS=pins
            hiftransfer.run(cache,tmp)
        finally:
            hiftransfer.GENES,hiftransfer.PINS=old
        for key in ['context','mosaic']:
            (out/f'{name}_{key}.tsv').write_bytes((tmp/f'hiftransfer_{key}.tsv').read_bytes())


def scales(out, stem, pairs):
    data=hiftransfer.read(out/f'{stem}_context.tsv')
    rows=[]
    for group in sorted({(s['model'],s['reference']) for s in data}):
        f={s['gene']:s for s in data if (s['model'],s['reference'])==group and s['fold']!='NA'}
        for top,bot in pairs:
            if top not in f or bot not in f:continue
            base=float(f[bot]['fold'])
            vals=[float(f[g][a]) for g in (top,bot) for a in ('ctrl_UMI','loss_UMI') if f[g][a]!='NA']
            if base>0 and float(f[top]['fold'])>0:
                rows.append([*group,top,bot,float(f[top]['fold'])/base,min(vals,default='NA')])
    save(out/f'{stem}_contrast.tsv','model reference numerator denominator ratio smallest_UMI',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    panel(a.cache,a.out)
    scales(a.out,'ascshift',[(g,d) for g in ['PGD','GSR','TXNRD1','GSTO2','GCLC','GLRX'] for d in ['SLC2A1','SLC2A3','SLC23A2']])
