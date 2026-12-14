"""Recompute the non-WWOX RNA comparisons. Input folder contains GEO tables and V4_0."""
import csv
import gzip
import hashlib
import re
import subprocess
from pathlib import Path
import sys
import numpy as np
import xlrd
from xl import extract

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import screen

MARKERS = set(screen.TARGETS) | set(' '.join(screen.PANELS.values()).split())
EXTRA = {'HMGCR','HMGCS1','MVK','SQLE','DHCR7','FDFT1','LDLR','SREBF2','HMOX1','NQO1','WWOX','VIM','GFAP'}
ALL = MARKERS | EXTRA
summaries, individual, samples, files = [], [], [], set()


def file(pattern):
    f, = Path.cwd().glob(pattern)
    files.add(f)
    return f


def tab(pattern):
    with gzip.open(file(pattern),'rt') as f:
        yield from csv.reader(f, delimiter='\t')


def label(g):
    g=g.upper()
    return {'ATP5F1A':'ATP5A1','ATP5F1B':'ATP5B'}.get(g,g)


def expr(header, rows, key, cols, cpm=False):
    x={}
    totals=np.zeros(len(cols))
    for row in rows:
        g=label(row[key])
        if g not in ALL and not cpm: continue
        vals=np.array([row[k] for k in cols],float)
        totals+=vals
        if g in ALL:
            if g in x:
                if g in screen.TARGETS: raise ValueError('duplicate '+g)
                vals=vals+x[g]
            x[g]=vals
    if cpm:
        x={k:v*1e6/totals for k,v in x.items()}
    return [header[c] for c in cols],x


def contrast(drug,acc,tissue,unit,data,ref,exposed,form='free',logged=False):
    names,x=data
    assert min(len(ref),len(exposed))>=2 and not set(ref)&set(exposed)
    y=x if logged else {g:np.log2(1+v) for g,v in x.items()}
    def diff(j=None):
        a,b=[i for i in exposed if i!=j],[i for i in ref if i!=j]
        delta={g:float(np.mean(v[a])-np.mean(v[b])) for g,v in y.items()}
        for panel,gs in screen.PANELS.items():
            present=[delta[g] for g in gs.split() if g in delta]
            if present:delta[panel]=float(np.mean(present))
        return delta
    base=diff()
    views=[diff(j) for j in ref+exposed]
    coverage={k:len(set(gs.split()) & set(x)) for k,gs in screen.PANELS.items()}
    ok=all(coverage[k]>=.75*len(gs.split()) for k,gs in screen.PANELS.items())
    anchors=all(g in x for g in screen.TARGETS)
    def classify(e):
        if not (anchors and ok):return 'NA','NA'
        return int(screen.stages(e)[3] and screen.checks(e)['selectivity']),int(screen.stages(e)[4])
    a,b=classify(base)
    meta=dict(exposure=drug,accession=acc,context=tissue,form=form,unit=unit,control_n=len(ref),treated_n=len(exposed))
    samples.append(dict(**meta,control=','.join(names[i] for i in ref),treated=','.join(names[i] for i in exposed)))
    summaries.append(dict(**meta,**{k:base.get(k,'NA') for k in (*screen.TARGETS,*screen.PANELS)},
                   covered='/'.join(str(c) for c in coverage.values()),selective_floor=a,selective_band=b,
                   all_omissions_floor=int(all(classify(v)[0] for v in views)) if a!='NA' else 'NA'))
    for g in list(screen.TARGETS)+list(screen.PANELS)+sorted(ALL-set(screen.TARGETS)):
        individual.append(dict(**meta,marker=g,vehicle_mean=np.mean(x[g][ref]) if g in x else 'NA',
                       exposed_mean=np.mean(x[g][exposed]) if g in x else 'NA',delta=base.get(g,'NA'),
                       omit_min=min(v[g] for v in views) if g in base else 'NA',
                       omit_max=max(v[g] for v in views) if g in base else 'NA'))


def run(out):
    for acc in ('GSE111945','GSE174820-GPL13112','GSE355443','GSE244966'):
        file(acc+'_series_matrix.txt.gz')
    file('GSE111945*.xlsx')
    rows=extract('GSE111945',3)
    h=next(rows)
    data=expr(h,rows,'B',list('HIJKLMNOPQRS'))
    for sex,i in [('F',0),('M',6)]:
        contrast('pravastatin','GSE111945',sex+' cortical neurospheres','author_expression',data,
                 [i,i+2,i+4],[i+1,i+3,i+5])
    rows=tab('GSE174820_gene*gz')
    h=next(rows)
    data=expr(h,rows,1,[i for i,c in enumerate(h) if c.startswith('TPM (')])
    for arm,ctrl,drug in [('sham','TPM (sham_','TPM (sham_xmo_'),('OVX','TPM (OVX_','TPM (OVX_Xmo_')]:
        ref=[i for i,c in enumerate(data[0]) if c in {ctrl+str(j)+')' for j in range(1,5)}]
        exp=[i for i,c in enumerate(data[0]) if c.startswith(drug)]
        assert (len(ref),len(exp))==((3,4) if arm=='sham' else (4,4))
        contrast('xanthohumol','GSE174820',arm+' hippocampus','TPM',data,ref,exp)
    ann={r[0]:label(r[2]) for r in tab('GPL6246.annot.gz') if len(r)>2 and label(r[2]) in ALL}
    arr=tab('GSE84156_series*gz')
    h=next(r for r in arr if r and r[0]=='ID_REF')
    signals={}
    for r in arr:
        if r and r[0] in ann:signals.setdefault(ann[r[0]],[]).append(np.array(r[1:],float))
    data=h[1:],{g:np.mean(x,axis=0) for g,x in signals.items()}
    contrast('withaferin A','GSE84156','DIO hypothalamus','RMA_log2',data,list(range(4)),list(range(8,12)),logged=True)
    rows=tab('GSE208530_mouse*COUN*')
    h=next(rows)
    data=expr(h,rows,2,list(range(3,len(h))),cpm=True)
    meta=[r[1:] for r in tab('GSE208530-GPL24247*gz') if r and r[0] in ('!Sample_title','!Sample_characteristics_ch1')]
    md={r[0].split('(')[1][:-1].replace('-','_'):r for r in zip(*meta)}
    assert set(md)==set(data[0])
    for tissue in ('Cortex','Hippocampus','Medulla'):
        for genotype in ('Wild-type','Ndufs4-knockout'):
            def matches(t):
                return [i for i,c in enumerate(data[0]) if md[c][1]=='tissue: '+tissue and
                        md[c][-2]=='genotype: '+genotype and md[c][-1]=='treatment: '+t]
            contrast('pioglitazone','GSE208530',genotype+' '+tissue,'CPM',data,matches('vehicle'),matches('pioglitazone'))
    rows=tab('GSE355443_TBI*gz')
    h=next(rows)
    data=expr(h,rows,h.index('gene_name'),[i for i,c in enumerate(h) if c.endswith('.Count')],cpm=True)
    contrast('parthenolide','GSE355443','TBI cortex','CPM',data,list(range(6,12)),list(range(6)),form='PTLCDs')
    file('GSE244966*.xlsx')
    rows=extract('GSE244966')
    h=next(rows)
    data=expr(h,rows,'E',[k for k,v in h.items() if v and v.endswith('_FPKM')])
    contrast('disulfiram','GSE244966','TBI brain','FPKM',data,[3,4,5],[6,7,8],form='C-beta-LG/DSF')
    sheet=xlrd.open_workbook(str(file('V4_0'))).sheet_by_index(0)
    hits=[]
    for i in range(1,sheet.nrows):
        r=sheet.row_values(i)
        if label(r[1]) in ALL:
            hits.append(dict(gene=r[1],row=i+1,author_log2FC=str(r[3]),stat=str(r[5]),padj=str(r[7])))
    # Transcript lists report only genes above study-specific cutoffs.
    text = subprocess.check_output(['pdftotext','-layout',str(file('r-supp.pdf')),'-'],text=True)
    table2,table3 = text.split('Supplementary Table 2.',1)[1].split('Supplementary Table 3.',1)
    ribo=[]
    for number,body in [(2,table2),(3,table3)]:
        for gene in screen.TARGETS:
            match=re.findall(r'^\s*\d+\s+'+gene+r'\s+([-0-9.,]+)\s*$',body,flags=re.M)
            if len(match)>1:raise ValueError(gene)
            ribo.append(dict(table=number,gene=gene,log2_ratio=match[0].replace(',','.') if match else 'not_listed'))
    out.mkdir(exist_ok=True,parents=True)
    screen.write(out,'riboflavin',ribo)
    for n,r in [('contrasts',summaries),('markers',individual),('samples',samples),('four_ap',hits)]:
        screen.write(out,n,r)
    (out/'sources.sha256').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n' for f in sorted(files)))


if __name__=='__main__':
    run(Path(sys.argv[1]))
