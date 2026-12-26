"""Denominators, cytobands and the paired kinase countercheck, aggregate only."""
from pdp import *
from gclreserve import contrasts

# HGNC protein coding symbols with exact cytoband entries in the 22 October 2026 snapshot.
BANDS={'Xp22.12':'BCLAF3 CNKSR2 EIF1AX KLHL34 MAP3K15 MAP7D2 MBTPS2 PDHA1 RPS6KA3 SH3KBP1 SMPX YY2',
       'Xp22.11':'ACOT9 APOO CBLL2 CXorf58 DDX53 EIF2S3 KLHL15 PCYT1B PDK3 PHEX PRDX4 PTCHD1 SAT1 SMS SUPT20HL1 SUPT20HL2 ZFX'}


def xp(out):
    with READER.with_name('inputs.tsv').open()as f:
        record,=[x for x in csv.DictReader(f,delimiter='\t') if 'Salmon' in x['input']]
    path=Path(record['input'])
    assert hashlib.sha256(path.read_bytes()).hexdigest()==record['sha256']
    with gzip.open(path,'rt')as f:
        rd=csv.reader(f,delimiter='\t')
        assert next(rd)[1:]==['cko1','cko2','cko3','cko4','cwt1','cwt2']
        x={s[0]:np.array(s[1:],float) for s in rd}
    ctrl=np.arange(6)>=4
    depth=sum(x.values())/1e6
    rows=[]
    for band,syms in BANDS.items():
        vals=[]
        for g in syms.split():
            if g in x and np.min(x[g])>0:
                vals.append([g,*contrasts(x[g]/depth,ctrl)])
        other=[s[1] for s in vals if s[0] not in ('PDHA1','PDK3')]
        med=np.median(other)
        for g,v,lo,hi,p in vals:
            rows.append([band,g,v,lo,hi,p,len(other),med,v/med])
    save(out/'pdp_bands.tsv','location gene CPM_fold omit_low omit_high pairs_lower ref_n ref_median scaled',rows)


def check(out):
    data=hiftransfer.read(out/'pdp_context.tsv')
    rows=[]
    for group in sorted({(s['model'],s['reference']) for s in data}):
        f={s['gene']:float(s['fold']) for s in data if (s['model'],s['reference'])==group and s['fold']!='NA'}
        if min(f.get(g,0) for g in ('PDK1','PDK2','PDP1'))<=0:continue
        rows.append([*group,f['PDP1']/f['PDK1'],f['PDP1']/f['PDK2'],f['PDPR']/f['PDP1'] if 'PDPR' in f else 'NA',
                     *[f.get(g,'NA') for g in ('MCU','MICU1','MICU2','MPC1','SLC25A19','TPK1')]])
    save(out/'pdp_compete.tsv','model reference PDP1_PDK1 PDP1_PDK2 PDPR_PDP1 MCU MICU1 MICU2 MPC1 SLC25A19 TPK1',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    out=p.parse_args().out
    xp(out)
    check(out)
