"""Public P17 transcript sums with complete CDS, mouse developmental and cell references."""
import numpy as np
from collections import Counter,defaultdict
import re,gzip,xlrd
from tools_vt import *
from features import glist
models={'Syn_H':('S_Ctrl_','S_KO_'),'Syn_C':('CRTX_S_Ctrl_','CRTX_S_KO_'),'Nestin_H':('N_Ctrl_','N_KO_'),'global_H':('WT_','KO_')}
ref_types=['Neuron','Astrocyte','OPC','NFO','MO','Microglia','Endothelial']
def build(root,cache):
    meta=[]
    def record(p):meta.append((p.name,sha(p)));return p
    tx={};geneid=defaultdict(set);cds=Counter()
    with gzip.open(record(root/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'),'rt') as f:
        for line in f:
            if ('\ttranscript\t' not in line and '\tCDS\t' not in line) or 'gene_name "' not in line:continue
            r=line.split('\t');a=dict(re.findall(r'(\w+) "([^"]+)"',r[-1]))
            t=a['transcript_id']+'.'+a['transcript_version']
            if r[2]=='CDS':cds[t]+=int(r[4])-int(r[3])+1
            elif a['transcript_biotype']=='protein_coding' and not any(k in line for k in ('cds_start_NF','cds_end_NF')):
                g=a['gene_name'];tx[t]=g;geneid[g].add(a['gene_id'])
    use={t:g for t,g in tx.items() if cds[t]>0 and len(geneid[g])==1}
    names=sorted(set(use.values()));key={g:i for i,g in enumerate(names)}
    ids={next(iter(geneid[g])):g for g in names}
    z=[];samples=[];trans=[]
    for acc in ('GSE158681','GSE158682'):
        fn=record(next((root/'geo'/acc).glob('*TPM_Table.txt.gz')))
        with gzip.open(fn,'rt')as f:
            it=csv.reader(f,delimiter='\t');labels=next(it)[3:];samples+=labels
            vals=np.zeros((len(names),len(labels)));seen=set()
            for row in it:
                if row[0] not in use:continue
                t=row[0];g=use[t];assert t not in seen;seen.add(t)
                x=np.array(row[3:],float)
                vals[key[g]]+=x
                if g in glist:trans.append((acc,g,t,cds[t],np.mean(x),np.max(x)))
            z.append(vals)
    total=np.concatenate(z,axis=1)
    ages=['P3','P14','P28'];development=np.full((len(names),len(ages)),np.nan)
    with record(root/'geo/E-MTAB-6798_mouse_timecourse/Mouse.RPKM.txt').open() as f:
        hdr=next(f).replace('"','').split()
        cols=[[j+1 for j,t in enumerate(hdr) if t.startswith('Brain.'+a+'.')]for a in ages]
        assert list(map(len,cols))==[4]*len(ages)
        for line in f:
            val=line.split();g=ids.get(val[0].strip('"'))
            if not g:continue
            development[key[g]]=np.array([[float(val[j])for j in ix] for ix in cols]).mean(1)
    types=np.full((len(names),len(ref_types)),np.nan)
    for k,t in enumerate(ref_types):
        arr=[]
        for path in sorted((root/'geo/GSE52564_raw').glob('*_'+t+'*.xls.gz')):
            w=xlrd.open_workbook(file_contents=gzip.open(record(path)).read()).sheet_by_index(0)
            a=defaultdict(list)
            for g,v in zip(w.col_values(0)[1:],w.col_values(1)[1:]):
                if g in key and isinstance(v,(float,int)):a[g].append(v)
            arr.append([a[g][0] if len(a[g])==1 else np.nan for g in names])
        assert len(arr)==2
        types[:,k]=np.array(arr).mean(0)
    np.savez(cache/'rna.npz',genes=names,sample=samples,tpm=total,types=types,dev=development)
    write('public_inputs','file sha256',meta)
    write('transcript_coverage','study gene transcript cds_length across_groups_tpm_mean maximum',trans)
    write('external_covariates','gene '+' '.join(ages+ref_types),[(g,*development[key[g]],*types[key[g]]) for g in glist if g in key])
    print(total.shape,len(names),set(glist)-set(names),np.isfinite(development).all(1).sum(),np.isfinite(types).all(1).sum())
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
