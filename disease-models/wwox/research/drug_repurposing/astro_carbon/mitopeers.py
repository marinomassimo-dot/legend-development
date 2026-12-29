"""Descriptive cross-context comparisons. Explicit gene-symbol intersections, no guessed orthology."""
import csv, gzip, hashlib, re, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
import xlrd
P=Path(__file__).parent
files,external=map(Path,sys.argv[1:3])
def write(name,cols,rows):
    with open(P/(name+'.tsv'),'w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)
def norm(g):
    g=g.capitalize()
    return dict(Mmut='Mut',Fh='Fh1',Pc='Pcx',Atp5f1a='Atp5a1',Atp5f1b='Atp5b').get(g,g)
provenance=[]
lookup=[]
for species in ['mouse','human']:
    file=external/(species+'.mitocarta3.0.xls')
    provenance.append([file.name,hashlib.sha256(file.read_bytes()).hexdigest()])
    tbl=xlrd.open_workbook(str(file)).sheet_by_index(1)
    lookup.append({norm(tbl.cell_value(i,2)):tuple(tbl.row_values(i)[:2]) for i in range(1,tbl.nrows)})
write('mito_inputs','file sha256',provenance)
terms={g for g,(m,h) in lookup[0].items() if g in lookup[1] and (h,m)==lookup[1][g] and isinstance(h,float) and isinstance(m,float)}
focus='Mmaa Mmab Mut Pcca Pccb Mcee Mpc1 Mpc2 Gpt2 Pcx'.split()
assert set(focus)<=terms
ann={}
with gzip.open(files/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz','rt') as f:
    for r in f:
        if '\ttranscript\t' not in r or 'gene_name "' not in r:continue
        g=norm(r.split('gene_name "',1)[1].split('"',1)[0])
        if g not in terms or 'cds_start_NF' in r or 'cds_end_NF' in r:continue
        a=dict(re.findall(r'(\w+) "([^"]+)"',r))
        if a['transcript_biotype']=='protein_coding':ann[a['transcript_id']+'.'+a['transcript_version']]=g
# Retain the same measured libraries as the primary analysis.
data={};labels={}
for r in csv.DictReader(open(P/'samples.tsv'),delimiter='\t'):
    if r['gene']=='Mmaa':labels.setdefault(r['model'],[]).append(r['label'])
paths=[next((files/'geo'/x).glob('*TPM_Table.txt.gz')) for x in ('GSE158681','GSE158682')]
paths.extend([files/'deepening_downloads/gse215425/GSE215425_processed_data.csv.gz',
              next((files/'geo/GSE156243').glob('*count_table.txt.gz'))])
for file,start in zip(paths,[3,3,2,1]):
    with gzip.open(file,'rt') as f:
        rd=csv.reader(f,delimiter='\t')
        labs=next(rd)[start:]
        z=defaultdict(lambda:np.zeros(len(labs)))
        for r in rd:
            g=ann.get(r[0]) if start==3 else norm(r[start-1])
            if g in terms:z[g]+=np.array(r[start:],float)
        for ctx,L in labels.items():
            if not set(L)<=set(labs):continue
            idx=[labs.index(l) for l in L]
            data[ctx]={g:np.log2(z[g][idx]) for g in z if min(z[g][idx])>0}
n={r['model']:int(r['ref_n']) for r in csv.DictReader(open(P/'ratios.tsv'),delimiter='\t') if r['readout']=='Mmaa'}
def avg(ctx,v,i,balanced):
    if not balanced:return v[i].mean()
    return np.mean([v[[j for j in i if '_'+sex in labels[ctx][j]]].mean() for sex in ['M','F']])
def contrast(ctx,v,balanced=False,omit=None,ctrl=False):
    a=avg(ctx,v,[i for i in range(n[ctx]) if i!=omit],balanced)
    b=avg(ctx,v,[i for i in range(n[ctx],len(v)) if i!=omit],balanced)
    return np.array([a if ctrl else (a+b)/2,b-a])
def delta(ctx,v,balanced=False,omit=None):
    return contrast(ctx,v,balanced,omit)[1]
paired=[];result=[]
def fmt(*v):return [round(float(x),6) for x in v]
for ctx,Z in data.items():
    for bal in ([False,True] if ctx in ('P47T_CTX','P47T_HPC','P47T_PFC') else [False]):
        for ref in ['Mut','Mmab','Pcca','Pccb','Mcee']:
            if ref not in Z or 'Mmaa' not in Z:continue
            v=Z['Mmaa']-Z[ref]
            om=[delta(ctx,v,bal,j) for j in range(len(v))]
            paired.append([ctx,int(bal),ref,*fmt(delta(ctx,v,bal),min(om),max(om))])
        for training in [ctx]+(['Syn_H'] if ctx!='Syn_H' else []):
            valid=set(Z)&set(data[training])
            peers=sorted(valid-set(focus)-set('Hlcs Mmachc Mmadhc Btd Acadm'.split()))
            for ctrl in [False,True]:
                # Abundance matching uses logs of unscaled positive abundance.
                # All offsets from library scaling cancel within each difference or rank.
                feat={g:contrast(training,data[training][g],bal and training==ctx,ctrl=ctrl) for g in sorted(valid)}
                dims=1 if training==ctx else 2
                sd=np.std([feat[g][:dims] for g in peers],axis=0)
                outcomes={g:delta(ctx,Z[g],bal) for g in valid}
                for g in focus:
                    if g not in valid:continue
                    dist=[(np.linalg.norm((feat[h][:dims]-feat[g][:dims])/sd),h) for h in peers]
                    for k in [25,50,0]:
                        names=([h for d,h in sorted(dist)[:k]] if k else [h for h in peers if abs(feat[g][0]-feat[h][0])<=.5 and (dims==1 or abs(feat[g][1]-feat[h][1])<=.25)])
                        if not names:
                            result.append([ctx,int(bal),training,'ctrl' if ctrl else 'both',len(peers),k,g,0,*['NA']*7])
                            continue
                        mid=np.median([outcomes[h] for h in names])
                        pct=np.mean([outcomes[h]<outcomes[g] for h in names])
                        # Center each control at its control-group mean before taking the across-gene median.
                        centered=[Z[h]-Z[h][:n[ctx]].mean() for h in names]
                        rel=Z[g]-np.median(centered,axis=0)
                        om=[delta(ctx,rel,bal,j) for j in range(len(rel))]
                        dd=[abs(feat[h]-feat[g]) for h in names]
                        result.append([ctx,int(bal),training,'ctrl' if ctrl else 'both',len(peers),k,g,len(names),
                            *fmt(pct,outcomes[g]-mid,delta(ctx,rel,bal),min(om),max(om),*np.median(dd,axis=0))])
write('mito_pairs_rna','context sex_balance reference log2_difference omit_low omit_high',paired)
write('mito_peers','context sex_balance train abundance eligible k gene matched fraction_lower log2_vs_median centered_log2 omit_centered_low omit_centered_high median_abs_abundance_gap median_abs_initial_d_gap',result)
