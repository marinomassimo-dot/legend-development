"""Recheck legacy human labels and downstream panels using the previously pinned public GEO data."""
import argparse
import csv
import gzip
import hashlib
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
READER = HERE.parent/'drug_repurposing/redox_lipid_recovery_20261225/replay.py'
SECTIONS = {
    'supply': 'NAMPT NMNAT2 SARM1 SLC25A51 SIRT3 NADK2 NADK NNT IDH2 GLUD1',
    'mtfas': 'MCAT OXSM MECR NDUFAB1',
    'lipoylation': 'LIAS LIPT1 LIPT2',
    'pdh': 'PDHA1 PDHB DLAT DLD',
    'context': 'DLST OGDH PDK1 PDK2 PDP1 MPC1 MPC2 SLC16A7 CKB SLC6A8 SLC25A20 CRAT',
    'mito': 'SDHA MDH2 VDAC1 TOMM20 NDUFS1',
    'neuronal': 'SYN1 SNAP25 SYT1 MAP2'
}


def gm(a):
    import numpy as np
    return np.exp(np.mean(np.log(a), axis=0))


def bulk(source, path, columns, ko, names):
    import numpy as np
    with gzip.open(path,'rt') as stream:
        table = list(csv.reader(stream, delimiter='\t'))
    head = table.pop(0)
    assert head[1:] == columns
    legacy = {'NADKD1':'NADK2','MCART1':'SLC25A51','BRP44L':'MPC1'}
    symbols = [legacy.get(x[0],x[0]) for x in table]
    mat = np.array([x[1:] for x in table], float)
    if source.startswith('H9'):
        j = int(source.endswith('neurons'))
        mat = mat[:,[j,j+2]]
    loss = np.array(ko, bool)
    ok = mat.min(1)>0
    values = {s:mat[i] for i,s in enumerate(symbols) if s in names and symbols.count(s)==1 and ok[i]}
    if source.startswith('H9'):
        center = np.array([1.,np.median(mat[ok,1]/mat[ok,0])])
    else:
        center = np.median(mat[ok]/gm(mat[ok].T)[:,None], axis=0)
    ref = {}
    for key in ['mito','neuronal']:
        requested = SECTIONS[key].split()
        if all(g in values for g in requested):
            ref[key] = gm([values[g] for g in requested])
    def fold(x):
        return gm(x[loss])/gm(x[~loss])
    for name,x in values.items():
        yield [source,name,table[symbols.index(name)][0],fold(x),fold(x/center),
               *[fold(x/ref[r]) if r in ref else 'NA' for r in ['mito','neuronal']], 'NA','NA']


def collect():
    spec = importlib.util.spec_from_file_location('public_reader', READER)
    r = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths = r.check_inputs()
    cfile = Path('files/geo/GSE126075/GSE126075_TPMexpression_all_genes_all_samples_merged.txt.gz')
    pinned = (HERE.parent/'neural_nad_20261225/extra.sha256').read_text().split()[0]
    assert hashlib.sha256(cfile.read_bytes()).hexdigest() == pinned
    names = [g for expr in SECTIONS.values() for g in expr.split()]
    master = []
    for model in ['H9-progenitors','H9-neurons']:
        master.extend(bulk(model, cfile, ['hNSC','Neurons','hNSC_WWOX_del','Neurons_WWOX_del'], [0,1], names))
    master.extend(bulk('organoid', next(p for p in paths if 'Salmon' in p.name),
                       ['cko1','cko2','cko3','cko4','cwt1','cwt2'],[1,1,1,1,0,0],names))
    r.GENES = [gene for gene in names if gene != 'NNT']  # Duplicate Nnt symbols in each nuclear feature list.
    records = []
    r.write = lambda name, header, rows: records.extend(rows)
    r.nuclei(paths)
    for mode in ['pattern','strict','state']:
        selection = {t[2]:t for t in records if t[:2]==['exc',mode] and t[8]!='NA'}
        ref = [gm([selection[g][8] for g in SECTIONS[k].split()]) for k in ['mito','neuronal']]
        for gene,row in selection.items():
            ratio = row[8]
            master.append(['P17-'+mode,gene,gene,ratio,'NA',ratio/ref[0],ratio/ref[1],row[4],row[5]])
    # Reuse the same input validation and coding annotations as the preceding study.
    import contextlib
    import io
    records = {}
    r.write = lambda name, header, rows: records.update({name: rows})
    with contextlib.redirect_stdout(io.StringIO()):
        r.bulk(paths)
    for source in ['GSE158681','GSE158681-nestin','GSE158681-null','GSE158682']:
        for spec in ['coding','all']:
            take = {v[1]:v for v in records['bulk.tsv'] if v[0]==source and v[2]==spec and v[5]!='NA'}
            refs = [gm([take[g][5] for g in SECTIONS[key].split()]) for key in ['mito','neuronal']]
            for g,row in take.items():
                master.append([source+'-'+spec,g,g,row[5],row[8],row[5]/refs[0],row[5]/refs[1],'NA','NA'])
    return master


def panels(out, master):
    import numpy as np
    with (out/'resolution.tsv').open() as stream:
        for t in csv.DictReader(stream, delimiter='\t'):
            if t['match'] in ('base','subclass') and t['group'] in ('glut','hip_glut','gaba'):
                master.append([t['group']+'-'+t['match'],t['gene'].upper(),t['gene'],
                               t['guide_nt'],'NA',t['mitochondrial_ref'],'NA','NA',t['guide_umi']])
    for model in sorted({r[0] for r in master}):
        rows = {r[1]:r for r in master if r[0]==model and r[5]!='NA' and float(r[5])>0}
        for family in ['mtfas','lipoylation','pdh']:
            names = SECTIONS[family].split()
            retained = [g for g in names if g in rows]
            if len(retained)!=len(names):
                yield [model,family,len(retained),len(names),'NA','NA','NA','NA']
                continue
            y = np.array([float(rows[g][5]) for g in names])
            yield [model,family,len(y),len(y),round(float(gm(y)),4),int((y<1).sum()),
                   round(float(y.min()),4),round(float(y.max()),4)]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    folder = parser.parse_args().output
    data = collect()
    with (folder/'transfer.tsv').open('w') as stream:
        writer = csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow('source gene symbol fold center mitochondrial_ref neuronal_ref ctrl_umi loss_umi'.split())
        for row in data:
            writer.writerow([round(float(x),6) if isinstance(x,float) else x for x in row])
    with (folder/'panels.tsv').open('w') as stream:
        writer = csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow('source family present requested geometric_mito n_lower min_ratio max_ratio'.split())
        writer.writerows(panels(folder,data))
