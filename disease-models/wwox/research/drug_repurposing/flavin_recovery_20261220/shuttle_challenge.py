"""Secondary controls chosen after the regional RNA inspection. Aggregate output only."""
from pathlib import Path
import csv
from itertools import product
import sys
import gzip
import tarfile
import io
from hashlib import sha256
import numpy as np
from shuttle_transfer import MAS, GENES, wwox, INPUTS, analyze


def context(root):
    print('model','n_ref','n_test','d_GPD2','d_MAS','d_relative','same_band_n',
          'as_low_or_lower_pct','pair_gene_min','pair_gene_max','n_pairs_genes','stays_negative',sep='\t')
    src = root / 'deepening_downloads/gse215425'
    assert sha256((src/list(INPUTS)[0]).read_bytes()).hexdigest() == INPUTS[list(INPUTS)[0]]
    for model, mode, raw, (a,b), _ in wwox(root,src):
        if mode != 'original':
            continue
        vals = {g: np.log2(1+v[a+b]) for g,v in raw.items()}
        n = len(a)
        def delta(v):
            return v[n:].mean()-v[:n].mean()
        center = vals['GPD2'].mean()
        # Abundance band selected on both groups together. Includes GPD2.
        neighbours = [delta(v) for v in vals.values() if abs(v.mean()-center)<=0.5]
        d = delta(vals['GPD2'])
        ref = np.asarray([vals[g] for g in MAS])
        s = delta(ref.mean(0))
        v = vals['GPD2']-ref
        tests = [np.delete(x[n:],j).mean()-np.delete(x[:n],i).mean()
                 for x,i,j in product(v,range(n),range(len(b)))]
        print(model,n,len(b),f'{d:.5f}',f'{s:.5f}',f'{d-s:.5f}',len(neighbours),
              f'{100*np.mean(np.array(neighbours)<=d):.3f}',f'{min(tests):.5f}',
              f'{max(tests):.5f}',len(tests),sum(y<0 for y in tests),sep='\t')


def differences(root):
    # Sensitivity only. Matching by suffix does not confirm the same animal.
    src = root / 'deepening_downloads/gse215425'
    assert sha256((src/list(INPUTS)[0]).read_bytes()).hexdigest() == INPUTS[list(INPUTS)[0]]
    with gzip.open(src/list(INPUTS)[0],'rt') as f:
        names = next(f).strip().split('\t')[2:]
    x = next(raw for model, mode, raw, *_ in wwox(root,src) if model=='P47T_HPC')
    assert len(set(names)) == len(names) == 37
    v = np.log2(x['GPD2']+1)-np.mean([np.log2(1+x[g]) for g in MAS],axis=0)
    print('P47T_relative_to_PFC','n_WT','n_mut','delta','pair_min','pair_max',sep='\t')
    for region in ('CTX','HPC','CB'):
        rows = []
        for genotype in ('WT/WT','P47T/P47T'):
            ref = 'PFC_'+genotype+'_'
            alt = region+'_'+genotype+'_'
            rows.append(np.array([v[i]-v[names.index(ref+nm[len(alt):])]
                                  for i,nm in enumerate(names) if nm.startswith(alt)]))
        a,b = rows
        assert len(a) >= 3 and len(b) >= 3
        tests = [np.delete(b,j).mean()-np.delete(a,i).mean()
                 for i,j in product(range(len(a)),range(len(b)))]
        print(region,len(a),len(b),f'{b.mean()-a.mean():.5f}',f'{min(tests):.5f}',
              f'{max(tests):.5f}',sep='\t')


def recent(folder):
    # Only the F1 group contrasts. No attempt to resolve conflicting P24 129 labels.
    f = folder/'GSE112627_Normalized_counts_file_on_ALL_groups.tab.gz'
    assert sha256(f.read_bytes()).hexdigest() == '171e8d7fc3a800d0ab4451081d621d5a4dac580e1aa9a9324869f4c13b0f9df7'
    with gzip.open(f,'rt') as fh:
        reader = csv.reader(fh, delimiter='\t')
        groups = [s.split(': ')[1] for s in next(reader)[1:]]
        raw = {}
        for r in reader:
            name = r[0].upper()
            if name in GENES:
                assert name not in raw
                raw[name] = np.asarray(r[1:],float)
    # Rebuild public F1 group contrasts directly from raw counts. Within-group
    # permutations of deposited columns are immaterial. Do not mix in 129 samples.
    path = folder / 'GSE112627_RAW.tar'
    assert sha256(path.read_bytes()).hexdigest() == 'c920455a22f024e75bb357a20a0cb2fbd625003255a069789799abb31ec9a67f'
    cpm = {g: np.zeros(len(groups)) for g in GENES}
    seen = set()
    with tarfile.open(path) as archive:
        for member in archive:
            pos = int(member.name.split('_')[0].removeprefix('GSM')) - 3074527
            if pos not in (*range(8), *range(14,20)):
                continue
            lines = gzip.decompress(archive.extractfile(member).read()).decode()
            values = {k.upper(): int(v) for k,v in csv.reader(io.StringIO(lines), delimiter='\t')
                      if not k.startswith('__')}
            scale = sum(values.values())/1e6
            # Verify each raw vector uniquely matches the normalized arm by proportionality.
            vec = np.array([values[g] for g in GENES])
            candidates = []
            for i in range(len(groups)):
                tmp = np.array([raw[g][i] for g in GENES])
                if np.allclose(vec/vec.sum(),tmp/tmp.sum(),rtol=1e-8,atol=1e-12):
                    candidates.append(i)
            assert len(candidates)==1 and groups[candidates[0]]==groups[pos] and candidates[0] not in seen
            seen.add(candidates[0])
            for g in GENES:
                cpm[g][candidates[0]] = values[g]/scale
    assert len(seen)==14
    wt,mut,sz,early_wt,early_mut = [[i for i,g in enumerate(groups) if g==k] for k in
                                 ('P24_F1_WT','P24_F1_KO','P24_F1_KO_Sz','P14_F1_WT','P14_F1_KO')]
    assert [len(g) for g in [wt,mut,sz,early_wt,early_mut]] == [3,2,3,3,3]
    print('scale','F1','ref_pools','test_pools','measure','delta','pair_min','pair_max','no_offset',sep='\t')
    for scale,mat in [('normalized',raw),('CPM',cpm)]:
        for label,a,b in [('recent_vs_unobserved',mut,sz), ('unobserved_vs_wt',wt,mut),
                          ('recent_vs_wt',wt,sz), ('all_vs_wt',wt,mut+sz), ('p14_vs_wt',early_wt,early_mut)]:
            for key,d,_,_,lo,hi,_,_,_,plain in analyze(mat,(a,b),None):
                if key in ['GPD2','GPD2_vs_MAS','GPD2_vs_clients','GPD2_vs_neural']:
                    print(scale,label,len(a),len(b),key,f'{d:.5f}',f'{lo:.5f}',f'{hi:.5f}',
                          f'{plain:.5f}' if plain is not None else 'NA',sep='\t')


if __name__ == '__main__':
    mode,root,folder = sys.argv[1:]
    if mode=='context':
        context(Path(root))
    elif mode=='region':
        differences(Path(root))
    elif mode=='event':
        recent(Path(folder))
    else:
        raise ValueError(mode)
