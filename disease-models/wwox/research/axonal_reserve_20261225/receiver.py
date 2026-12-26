"""Aggregate public mouse mosaic and SFN contrasts. No spatial or metabolic inference from RNA."""
import argparse
import csv
import gzip
import hashlib
import itertools
import json
from pathlib import Path
import zlib

import numpy as np
from idh1 import weights
from mosaic import animals
from pv_transfer import save

HERE = Path(__file__).parent


def read(cache):
    genes = []
    for line in (HERE/'receiver.sha256').read_text().splitlines():
        sha, name = line.split()
        assert hashlib.sha256((cache/name).read_bytes()).hexdigest() == sha, name
        if name.endswith('.bin'):
            genes.append(name[:-4])
    fields = {v['name']: v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}

    def meta(name):
        return np.frombuffer(gzip.decompress((cache/(name+'.gz')).read_bytes()), fields[name]['arrType'].lower())

    def labels(name):
        return [s for s, n in fields[name]['valCounts']]

    def encode(name, options):
        values = meta(name)
        return np.select([values == labels(name).index(s) for s in options], list(range(len(options))), -1)

    arm = encode('gene_target', ['Wwox','Non_target','Safe_target'])
    cell = encode('neuron_type', ['Glut','GABA'])
    region = encode('region_level2', ['Isocortex','HIP'])
    keep = (arm >= 0) & (cell >= 0) & (region >= 0)
    m = {k: meta(k)[keep] for k in ('source','batch','numRNAUMIs','predicted_group','predicted_subclass')}
    info = animals(cache/'media-3.xlsx')
    m['lit'] = np.array([info[name][0] for name in labels('source')])[m['source']]
    x = {}
    for g in genes:
        b = zlib.decompress((cache/(g+'.bin')).read_bytes())
        pos = 2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode() == g
        raw = np.expm1(np.frombuffer(b,'<f4',offset=pos)[keep].astype(float))*m['numRNAUMIs']/1e4
        assert np.min(raw) >= 0 and np.max(np.abs(raw-np.rint(raw))) < .001
        x[g] = np.rint(raw)
    x['Gjd2_Sarm1'] = (x['Gjd2'] > 0) & (x['Sarm1'] > 0)
    sub = labels('predicted_subclass')
    for idx, part in [(1,'Pvalb'),(7,'Sst'),(105,'Vip'),(4,'Lamp5')]:
        assert part in sub[idx]
    return arm[keep], cell[keep], region[keep], m, x


def calc(cache, out):
    arm, cell, region, meta, x = read(cache)
    rows = []
    pairs = []
    for ri, reg in enumerate(['Isocortex','HIP']):
        # Cross-class comparisons match source, batch and depth only. Within class add subtype.
        for mode, labels in [('NT',['Glut','GABA']),('safe',['Glut','GABA']),('guide',['Glut','GABA']),
                             ('Glut',['guide','NT','safe']),('GABA',['guide','NT','safe'])]:
            cross = len(labels) == 2
            mask = (region == ri) & ((arm == ['guide','NT','safe'].index(mode)) if cross else (cell == ['Glut','GABA'].index(mode)))
            a = (cell if cross else arm)[mask]
            m = {k:v[mask] for k,v in meta.items()}
            d = m['numRNAUMIs'].astype(float)
            for bins in [3,5,10]:
                if cross:
                    bands = np.searchsorted(np.quantile(d,np.arange(1,bins)/bins),d)
                    strata = np.unique(np.column_stack([m['source'],m['batch'],bands]),axis=0,return_inverse=True)[1].ravel()
                    n = np.bincount(2*strata+a,minlength=2*(strata.max()+1)).reshape(-1,2)
                    w = n.min(1)[strata]/n[strata,a]
                else:
                    strata,_,w = weights(a,m,d,bins,None)
                    if mode == 'GABA':
                        for j, lab in enumerate(labels):
                            for subtype, code in [('all',None),('Pvalb',1),('Sst',7),('Vip',105),('Lamp5',4)]:
                                pick = (a==j) & (w>0)
                                if code is not None:
                                    pick &= m['predicted_subclass']==code
                                if not pick.any():
                                    continue
                                idx, v = strata[pick], w[pick]
                                total = np.bincount(idx,weights=v)
                                p = x['Gjd2'][mask][pick]>0
                                q = x['Sarm1'][mask][pick]>0
                                def marginal(z):
                                    return np.bincount(idx,weights=z*v)[idx]/total[idx]
                                # Fixed-margin overlap under random pairing within arm and stratum.
                                expected = np.average(marginal(p)*marginal(q),weights=v)
                                pairs.append([reg,bins,lab,subtype,len(idx),round(v.sum()),len(np.unique(m['lit'][pick])),
                                              np.average(p,weights=v),np.average(q,weights=v),np.average(p&q,weights=v),expected])
                support = w > 0
                lit = np.unique(m['lit'][support])
                if not len(lit):
                    continue
                for g, raw in x.items():
                    joint = '_' in g
                    if cross and g not in ('Gjd2','Sarm1','Nmnat2','Gjd2_Sarm1'):
                        continue
                    v = raw[mask]
                    for i, label in enumerate(labels):
                        k = (a==i) & support
                        def mean(sel):
                            y = (v[sel]>0).astype(float) if joint else v[sel]*1e6/d[sel]
                            return np.average(y,weights=w[sel])
                        omit = [mean(k & (m['lit']!=j)) for j in lit] if len(lit)>1 else []
                        rows.append([reg,mode,bins,g,label,int(k.sum()),round(w[k].sum()),len(lit),int((v[k]>0).sum()),
                                     mean(k),min(omit,default='NA'),max(omit,default='NA')])
    save(out/'receiver_pairs.tsv','region bins group subclass n weight litters Gjd2 Sarm1 both conditional_expected',pairs)
    save(out/'receiver_cells.tsv','region match bins gene group supported weight litters detected cpm_or_joint_fraction omit_min omit_max',rows)


def contrast(out):
    rows = []
    with (HERE/'debt_glia_rna.tsv').open() as f:
        data = {(r['state'],r['window'],r['gene'],r['treatment'],r['rep']):float(r['signal']) for r in csv.DictReader(f,delimiter='\t')}
    for state, window, ref in itertools.product(['NT','inflamm'],['0','500','2000'],['G6pdx','Pgd','Nqo1']):
        def within(treat, rep):
            return data[state,window,'Gsr',treat,rep]/data[state,window,ref,treat,rep]
        ratios = [within('SLF',i)/within('DMSO',j) for i,j in itertools.product('12',repeat=2)]
        rows.append([state,window,ref,np.prod(ratios)**.25,min(ratios),max(ratios)])
    save(out/'receiver_glia.tsv','state window Gsr_relative_to geometric min_cross max_cross',rows)
    # Visual, rounded cortical bars, not individual observations. Only test the point-model.
    observed = []
    for arm, p, mean in [('mouse',.56,1.3),('human',.62,1.5)]:
        ko = 9.4
        observed.append([arm,p,ko,mean,(1-p)*ko,1-mean/ko,mean/(1-p),
                         mean/((1-p)*ko), (1-p-.05)*(ko-1) - (mean+.3)])
    save(out/'receiver_bounds.tsv','transgene p ko_hz treated_hz min_if_untouched_hz implied_min_p max_negative_hz max_negative_over_ko stressed_gap_hz',observed)
    rows = []
    for p, baseline in itertools.product([.60,.65,.70], [5,6,7]):
        rows.append([p,baseline,p+(1-p)*baseline,(1-p)*baseline,1-1/baseline,(baseline-(1-p))/p])
    save(out/'receiver_mix.tsv','positive_share ko_over_wt expected_with_wt_positive floor_if_silent min_share_for_wt_mean_if_silent corrected_pre_if_other_cells_at_wt',rows)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mosaic',type=Path)
    p.add_argument('out',type=Path)
    args = p.parse_args()
    calc(args.mosaic,args.out)
    contrast(args.out)
