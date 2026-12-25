"""Ask whether a broad transcript shift or reference choice explains either external comparison."""
import argparse
import csv
import gzip
from pathlib import Path
import perturb
import alternative


def center(path, label):
    import numpy as np
    csv.field_size_limit(5000000)
    with gzip.open(path,'rt',encoding='utf-8-sig') as f:
        rows = csv.reader(f, delimiter=',' if label!='HEK' else '\t')
        labels = next(rows)[1:]
        if label == 'HEK':
            labels = labels[:labels.index('gene_name')]
        groups = [('HEK25a51ko','wtHEK293'),('HEK25A51oe','wtHEK293')] if label=='HEK' else [
            ('shMCART1','shScramble'), ('oeMCART1','oeNC'), ('oeNC','shScramble')]
        matrix = {g:x[:len(labels)] for g,*x in rows if g.startswith('ENSG') and len(g)==15}
    genes = list(matrix)
    for arm,ref in groups:
        pos = [i for name in (arm,ref) for i,col in enumerate(labels) if col.startswith(name+'_')]
        assert len(pos)==6
        valid = np.array([[v[i] for i in pos] for v in matrix.values()],float)
        positive = valid[valid.min(axis=1)>0]
        gm = np.exp(np.mean(np.log(positive),axis=1))
        scale = np.median(positive/gm[:,None],axis=0)
        norm = valid / scale
        for g in ['CKB','NADK2','NADK','SLC25A51','SARM1','MECR','MPC1']:
            i=genes.index(perturb.GENES[g])
            def effect(values):
                return np.mean(values[:3])/np.mean(values[3:])
            raw, adjusted = effect(valid[i]),effect(norm[i])
            yield [label,arm,ref,g,len(positive),f'{raw:.5f}',f'{adjusted:.5f}']


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache',type=Path)
    parser.add_argument('out',type=Path)
    args = parser.parse_args()
    *_,hek = alternative.inputs(args.cache)
    with (args.out/'centering.tsv').open('w',newline='') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow('model arm reference target positive raw centered'.split())
        for label,key in zip(['baseline','MPP'],list(perturb.FILES)[1:],strict=True):
            with perturb.read(args.cache,key):
                writer.writerows(center(args.cache/Path(key).name,label))
        writer.writerows(center(hek,'HEK'))
