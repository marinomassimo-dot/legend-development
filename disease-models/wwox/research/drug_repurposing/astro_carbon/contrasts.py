"""Within-library double ratios. Public cross-model checks after screening, not tests of causation."""
from collections import defaultdict
import sys,csv,gzip,numpy as np
from pathlib import Path
import openpyxl
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'gsh_entry'))
import entry as e
e.P=P
F,E=map(Path,sys.argv[1:3])
pairs=[('Slc13a5','Slc13a3'),('Glul','Phgdh'),('Slc38a3','Glul'),
       ('Slc38a1','Slc38a2'),('Mmaa','Mut'),('Mpc1','Mpc2'),('Slc1a4','Phgdh'),('Mmaa','Mcee'),('Gpt2','Glul'),('Pcca','Pccb')]
pairs += [('Slc25a4', g) for g in 'Slc25a5 Atp5a1 Atp5b Cs Ndufs1 Vdac1 Pcx Atp1a2 Slc1a2 Slc1a3'.split()]
genes=sorted(set(x for p in pairs for x in p))
rows=[]
def report(ctx,tag,z,i,j,sex=None):
    def avg(v,I):
        if sex is None:return np.mean(v[I])
        return np.mean([np.mean(v[[i for i in I if sex[i]==s]]) for s in ('M','F')])
    for g,h in pairs:
        if g not in z or h not in z:continue
        n,m=z[g],z[h]
        first=[ctx,tag,g,h,len(i),len(j)]
        if min(n[i+j])<=0 or min(m[i+j])<=0:
            rows.append(first+['NA']*7)
            continue
        def delta(y):return avg(y,j)-avg(y,i)
        a,b=np.log2(np.where(n>0,n,np.nan)),np.log2(np.where(m>0,m,np.nan))
        v=a-b
        effect=delta(v)
        om=[avg(v,j)-avg(v,[k for k in i if k!=d]) for d in i if sex is None or sum(sex[k]==sex[d] for k in i)>1]
        om.extend(avg(v,[k for k in j if k!=d])-avg(v,i) for d in j if sex is None or sum(sex[k]==sex[d] for k in j)>1)
        rows.append(first+[round(x,6) for x in (2**effect,2**min(om),2**max(om),effect,delta(a),delta(b))]+[len(om)])
def choose(labs,prefix):return [i for i,s in enumerate(labs) if s.startswith(prefix)]
ann={r['transcript']:r for r in csv.DictReader(open(P/'annotation.tsv'),delimiter='\t')}
for acc,arms in [('GSE158681',[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),
                 ('GSE158682',[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
    with gzip.open(next((F/'geo'/acc).glob('*TPM_Table.txt.gz')),'rt') as f:
        rd=csv.reader(f,delimiter='\t')
        labs=next(rd)[3:]
        y={r[0]:np.array(r[3:],float) for r in rd if r[0] in ann}
    for mode in ('all','complete','exact'):
        z=defaultdict(lambda:np.zeros(len(labs)))
        for t,r in ann.items():
            if mode=='all' or int(r[mode]):z[r['gene']]+=y[t]
        for ctx,c,k in arms:
            report(ctx,mode,z,choose(labs,c),choose(labs,k))
with gzip.open(E/'GSE302277_normalized_countsSNAT3.csv.gz','rt') as f:
    rd=csv.reader(f);labs=next(rd)[4:]
    z={r[2]:np.array(r[4:],float) for r in rd if r[2] in genes}
    i=[k for k,t in enumerate(labs) if t.endswith('_wt')]
    j=[k for k,t in enumerate(labs) if t.endswith('_cKO')]
    report('endo','gene',z,i,j)
    # GSM9101193..201 as specified in the series matrix, using mouse numbers, not row order.
    sexes=['M' if t.split('_')[0] in ('1','2','12','13') else 'F' for t in labs]
    report('endo','equal_sexes',z,i,j,sexes)
for item in ['GSE237321_counts_all_samples.xlsx','GSE79380_complete_GEO_rnaseq.xlsx']:
    rd=openpyxl.load_workbook(E/item,read_only=True,data_only=True).worksheets[0].values
    sl=slice(1,None) if item.startswith('GSE23') else slice(10,22)
    labs=next(rd)[sl]
    z=defaultdict(lambda:np.zeros(len(labs)))
    for r in rd:
        if r[0] in genes:z[r[0]]+=np.array(r[sl],float)
    if sl.start==1:
        for t in ('input','IP'):report('KA_'+t,'gene',z,choose(labs,'PBS_'+t+'_'),choose(labs,'KA_'+t+'_'))
    else:
        for t,s in [('P7','P15'),('P15','P30')]:report(t+'_vs_'+s,'gene',z,choose(labs,s+'_'),choose(labs,t+'_'))
with open(P/'samples.tsv') as f:
    ctx=defaultdict(lambda:defaultdict(dict))
    for r in csv.DictReader(f,delimiter='\t'):
        if r['model'].startswith(('W15','P47T')) and r['gene'] in genes:
            ctx[r['model']][r['gene']][r['label']]=float(r['expression'])
for name,v in ctx.items():
    labs=sorted(next(iter(v.values())))
    z={g:np.array([a[i] for i in labs]) for g,a in v.items()}
    wt=lambda t:'WT/' in t or t.startswith('cwt')
    report(name,'gene',z,[i for i,l in enumerate(labs) if wt(l)],[i for i,l in enumerate(labs) if not wt(l)])
# Extra ANT panel was added after selecting maturation genes. Keep original marker list frozen.
for name,v in ctx.items():
    human=name=='W15'
    folder=next((F/'geo/GSE156243').glob('*count_table.txt.gz')) if human else F/'deepening_downloads/gse215425/GSE215425_processed_data.csv.gz'
    with gzip.open(folder,'rt') as f:
        rd=csv.reader(f,delimiter='\t')
        start=1 if human else 2
        lab=next(rd)[start:]
        ix=[i for i,k in enumerate(lab) if k in next(iter(v.values()))]
        assert len(ix)==len(next(iter(v.values())))
        z=defaultdict(lambda:np.zeros(len(ix)))
        for r in rd:
            g=r[start-1].capitalize()
            g={'Atp5f1a':'Atp5a1','Atp5f1b':'Atp5b'}.get(g,g)
            if g in genes:z[g]+=np.array(r[start:],float)[ix]
        wt=lambda t:'WT/' in t or t.startswith('cwt')
        ref=[j for j,i in enumerate(ix) if wt(lab[i])]
        ko=[j for j,i in enumerate(ix) if not wt(lab[i])]
        orig=pairs
        pairs=[p for p in orig if p[0]=='Slc25a4']
        report(name,'gene',z,ref,ko)
        pairs=orig
e.save('contrasts','model level numerator denominator ref_n loss_n ratio omit_min omit_max log2_difference numerator_log2 denominator_log2 finite_omissions',rows)
