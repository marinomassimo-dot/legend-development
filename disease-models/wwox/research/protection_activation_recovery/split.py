"""Identify the term behind the annotation sensitivity in vpack.py."""
from vpack import GTF,SHA,Path,np,csv,hashlib,sys,re,gzip,save,defaultdict
TARGETS='Gad1 Gad2 Slc32a1 Syp Sv2a Vamp2 Syn1 Slc6a1 Lhx6 Erbb4 Pvalb Sst'.split()


def read(root,genes):
    with open(root/GTF,'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==SHA
    meta={}
    with gzip.open(root/GTF,'rt') as f:
        for l in f:
            if '\ttranscript\t' not in l:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',l))
            if a.get('gene_name') in genes:
                biotype=a['transcript_biotype']
                if biotype=='protein_coding' and ('cds_start_NF' in l or 'cds_end_NF' in l):
                    biotype='incomplete_cds'
                meta[a['transcript_id']]=(a['gene_name'],biotype)
    for ac,prefix in [('158681',''),('158682','CRTX_')]:
        with gzip.open(next((root/'files/geo'/('GSE'+ac)).glob('*TPM_Table.txt.gz')),'rt') as f:
            t=csv.reader(f,delimiter='\t')
            names=next(t)[3:]
            keep=[i for i,s in enumerate(names) if s.startswith((prefix+'S_Ctrl_',prefix+'S_KO_'))]
            ko=np.array([names[i].startswith(prefix+'S_KO_') for i in keep])
            assert ko.sum()==3 and (~ko).sum()==(2 if not prefix else 4)
            x={}
            for r in t:
                tid=r[0].split('.')[0]
                if tid not in meta:continue
                g,kind=meta[tid]
                assert tid not in x
                x[tid]=(g,kind,np.array(r[3:],float)[keep])
        yield ac,ko,x


def run(root,out):
    tx,groups=[],[]
    for ac,ko,x in read(root,TARGETS):
        for tid,(g,kind,y) in x.items():
            tx.append([ac,g,tid,kind,y[~ko].mean(),y[ko].mean(),y[ko].mean()-y[~ko].mean()])
        def total(keys,pc=False):
            return sum(y for g,k,y in x.values() if g in keys.split() and (not pc or k=='protein_coding'))
        def log(v,mask):
            m=np.log2(v)
            return m[ko&mask].mean()-m[~ko&mask].mean()
        for ref in ('Gad1 Gad2','Gad1','Gad2','Syp Sv2a Vamp2 Syn1','Slc6a1','Lhx6 Erbb4','Pvalb Sst'):
            for tag,keys in [('numerator','Slc32a1'),('denominator',ref)]:
                raw,pc=total(keys),total(keys,True)
                if min(pc)<=0:continue
                delta=lambda q:log(pc/raw,q)*(1 if tag=='numerator' else -1)
                om=[delta(np.arange(len(ko))!=i) for i in range(len(ko))]
                all_rows=raw>0
                groups.append([ac,ref.replace(' ','+'),tag,2**log(raw,all_rows),2**log(pc,all_rows),
                               delta(all_rows),min(om),max(om),
                               2**log(total('Slc32a1')/total(ref),all_rows),
                               2**log(total('Slc32a1',True)/total(ref,True),all_rows)])
    save(out/'split_tx.tsv','gse gene id class ctrl_mean ko_mean difference',sorted(tx))
    save(out/'split.tsv','gse ref part all_fold complete_fold shift_log2 low high all_ratio complete_ratio',groups)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

