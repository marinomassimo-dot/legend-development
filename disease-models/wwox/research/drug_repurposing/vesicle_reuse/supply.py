"""Public tissue and organoid sensitivity. Gene ratios are descriptive library contrasts only."""
import gzip,sys,csv,re,hashlib
import numpy as np
from pathlib import Path
from collections import defaultdict
from paired_summary import read,save,root
from adaptor import genes,spec
extra='Doc2a Doc2b Syt9 Syt12 Syt11 Syt4 Syt5 Syt13 Rab3a Rab3b Unc13a Unc13b Rims1 Rims2 Stx1a Stx1b Snap23 Cplx1 Cplx2 Cplx3 Rabphilin3a Rph3a Bsn Pclo Dnm2 Dnm3 Syn2 Snap91 Slc6a1 Slc6a11 Syt17 Syt10 Slc17a6 Syngr1 Syp Vti1a Dnajc5 Cspg4 Sqstm1 Nsf Rbfox3 Tubb3 Map2 Elavl3 Dcx Sox11 Tmem119 C1qa Aldh1l1 GFAP Slc1a2 Mbp Mog Mag'.replace('Rabphilin3a ','').replace('GFAP','Gfap').split()
panel=sorted(set(genes+extra))
mods={**spec,'pan':'Map2 Tubb3 Elavl3 Rbfox3','precursor':'Dcx Sox11','gaba':'Gad1 Gad2 Slc32a1','priming':'Rims1 Rims2 Unc13a Unc13b','postfusion':'Stx1a Snap25 Stxbp1 Syt1'}
def digest(p):
    with open(p,'rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def inputs(r):
    cache=[];rows=[]
    def add(path):
        cache.append(dict(file=path.name,sha256=digest(path)))
        return gzip.open(path,'rt')
    x=defaultdict(list)
    with add(r/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz')as h:
        for l in h:
            if '\ttranscript\t' not in l or 'gene_name "' not in l or l.split('gene_name "',1)[1].split('"')[0] not in panel:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',l.split('\t')[-1]))
            t=a['transcript_id']+'.'+a['transcript_version'];g=a['gene_name']
            x[t].append(('all',g))
            if a['transcript_biotype']=='protein_coding' and not any(k in l for k in ('cds_start_NF','cds_end_NF')):x[t].append(('coding',g))
    groups={a['sample']:a['group'] for a in read(root.parent/'vesicle_reacidification/a1_tpm.tsv')}
    def put(s,m,g,v,group,ko):
        rows.append(dict(group=group,sample=s,loss=int(ko),mode=m,gene=g,value=v))
    for acc in ['GSE158681','GSE158682']:
        with add(next((r/'geo'/acc).glob('*TPM_Table.txt.gz')))as h:
            it=csv.reader(h,delimiter='\t');names=next(it)[3:];z=defaultdict(lambda:np.zeros(len(names)))
            for row in it:
                for k in x.get(row[0],[]):z[k]+=np.array(row[3:],float)
            for (m,g),v in sorted(z.items()):
                for s,t in zip(names,v):put(s,m,g,t,groups[s],'KO' in s)
    names=['cwt1','cwt2','cko1','cko2','cko3','cko4'];sym={g.upper():g for g in panel}
    with add(next((r/'geo/GSE156243').glob('*Salmon*gz')))as h:
        for a in csv.DictReader(h,delimiter='\t'):
            if a['gene'] in sym:
                for s in names:put(s,'counts',sym[a['gene']],float(a[s]),'org15','ko' in s)
    save('supply_libraries.tsv',rows);save('supply_sources.tsv',cache)
def run():
    data=defaultdict(dict)
    for a in read('supply_libraries.tsv'):
        data[a['group'],a['mode']].setdefault((a['sample'],int(a['loss'])),{})[a['gene']]=float(a['value'])
    out=[]
    for (model,mode),d in sorted(data.items()):
        arm=np.array([k for s,k in d])
        tab={g:np.array([a[g]for a in d.values()])for g in next(iter(d.values()))}
        for mod,gs in mods.items():
            if set(gs.split())<=set(tab):tab[mod]=sum(tab[g]for g in gs.split())
        for g in sorted(tab):
            for ref in ['raw','ref','pan','Syt1','gaba','precursor','priming']:
                if (ref=='raw' and mode=='counts') or ref==g or (ref!='raw' and ref not in tab):continue
                if min(tab[g])<=0 or (ref!='raw' and min(tab[ref])<=0):continue
                y=np.log2(tab[g]/(1 if ref=='raw' else tab[ref]))
                def r(b):return 2**(y[b&(arm==1)].mean()-y[b&(arm==0)].mean())
                om=[r(np.arange(len(y))!=j)for j in range(len(y))]
                out.append(dict(model=model,mode=mode,gene=g,reference=ref,nC=sum(arm==0),nK=sum(arm==1),ratio=r(arm>=0),omitMin=min(om),omitMax=max(om)))
    save('supply.tsv',out)
if __name__=='__main__':
    if len(sys.argv)>1:inputs(Path(sys.argv[1]))
    run()
