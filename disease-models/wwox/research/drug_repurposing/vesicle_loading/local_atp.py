"""Reconcile total and isoform-resolved Pkm RNA. Never assigns protein to a vesicle."""
import gzip,sys,re
from collections import defaultdict
from common import *
def main(files,cache):
    gtf=files/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'
    fasta=files/'reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz'
    ref=cache/'refseq.mm10.gz'
    protein=cache/'pkm_annot.txt'
    types={};cds=defaultdict(list);label={}
    with gzip.open(gtf,'rt') as stream:
        for line in stream:
            if 'gene_name "Pkm"' not in line:continue
            f=line.split('\t')
            if f[2] not in ('transcript','CDS'):continue
            assert f[0]=='9' and f[6]=='+'
            r=dict(re.findall(r'(\w+) "([^"]+)"',f[-1]))
            t=r['transcript_id']+'.'+r['transcript_version']
            if f[2]=='CDS':cds[t].append((int(f[3]),int(f[4])))
            else:
                types[t]='partial_CDS' if 'cds_end_NF' in line else r['transcript_biotype']
                label[t]=r['transcript_name']
    form={'NM_001253883.2':('M1','P52480-2'),'NM_011099.4':('M2','P52480-1')}
    anchors={}
    for s in protein.read_text().split('DR   RefSeq; ')[1:]:
        for gene,(iso,uid) in form.items():
            if gene in s.splitlines()[0]:assert uid in s.splitlines()[0]
    with gzip.open(ref,'rt') as st:
        for line in st:
            if '\tPkm\t' not in line:continue
            f=line.split('\t')
            if f[1] not in form:continue
            assert f[2:4]==['chr9','+']
            lo,hi=int(f[6])+1,int(f[7])
            coords=[(max(lo,int(a)+1),min(hi,int(b))) for a,b in zip(f[9].strip(',').split(','),f[10].strip(',').split(',')) if int(b)>=lo and int(a)<hi]
            # RefSeq includes the 3-base stop in the last CDS segment.
            coords[-1]=(coords[-1][0],coords[-1][1]-3)
            t,=[t for t in types if sorted(cds[t])==coords]
            anchors[form[f[1]][0]]=t
    assert len(anchors)==2
    sequences=defaultdict(str)
    with gzip.open(fasta,'rt') as st:
        for l in st:
            if l.startswith('>'):t=l[1:].split()[0]
            elif t in types:sequences[t]+=l.strip()
    meta=[];windows=[]
    for t in sorted(types):
        name=next((k for k,s in anchors.items() if s==t),'-')
        exclusive=sorted(set(cds[t])-set(cds[anchors['M1' if name=='M2' else 'M2']])) if name!='-' else []
        meta.append([label[t],t,len(sequences[t]),types[t],sum(b-a+1 for a,b in cds[t]),name,exclusive[0][0] if exclusive else '-',exclusive[0][1] if exclusive else '-'])
    save('pkm_annotation.tsv','label transcript length status cds_nt coding exon_start exon_end',meta)
    for k in (50,75,100,150):
        sets={t:{s[i:i+k] for i in range(len(s)-k+1)} for t,s in sequences.items()}
        for name,t in anchors.items():
            rival=anchors['M1' if name=='M2' else 'M2']
            v=sets[t]-sets[rival]
            w=sets[t]-set.union(*(sets[a] for a in sets if a!=t))
            windows.append([k,name,len(sets[t]),len(v),len(w),len(w)/len(sets[t])])
    save('pkm_windows.tsv','k label distinct unlike_other unlike_all unique_fraction',windows)
    refbulk=list(csv.DictReader(open('../continuous_compounds/mitapivat/native_bulk.tsv'),delimiter='\t'))
    outputs=[];obs=[];check=[]
    for acc,arms in [('GSE158681',[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),('GSE158682',[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        path,=(files/'geo'/acc).glob('*TPM_Table.txt.gz')
        with gzip.open(path,'rt') as st:
            lines=csv.reader(st,delimiter='\t')
            names=next(lines)[3:]
            v={}
            for r in lines:
                if r[0] in types:
                    assert int(r[1])==len(sequences[r[0]])
                    v[r[0]]=np.array(r[3:],float)
        assert set(v)==set(t for t in types if len(sequences[t]))
        for region,con,loss in arms:
            cc=np.array([i for i,n in enumerate(names) if n.startswith(con)])
            kk=np.array([i for i,n in enumerate(names) if n.startswith(loss)])
            m1,m2=[v[anchors[s]] for s in ('M1','M2')]
            full=m1+m2
            allv=sum(v.values())
            other=allv-full
            if region.startswith('Syn_'):
                p,=[r for r in refbulk if list(r.values())[1:3]==[acc,'PKM']]
                for j,idx in enumerate((cc,kk)):
                    old=float(list(p.values())[6+j])
                    check.append([region,'control' if j==0 else 'KO',len(idx),allv[idx].mean(),old,allv[idx].mean()-old])
            for t,y in v.items():
                for j in np.r_[cc,kk]:
                    obs.append([region,names[j],label[t],y[j]])
            for key,y in [('total',allv),('complete',full),('other',other),('M1',m1),('M2',m2),('M2_M1',m2/m1),('M2_share',m2/full),('coding_share',full/allv),*[(label[t],v[t]) for t in sorted(v)]]:
                a,b=y[cc],y[kk]
                def ratio(a,b):return b.mean()/a.mean() if a.mean()>0 else np.nan
                loo=[ratio(np.delete(a,i),b) for i in range(len(a))]+[ratio(a,np.delete(b,i)) for i in range(len(b))]
                swap=abs(a.mean()-b.mean())/(other[cc].mean() if b.mean()>a.mean() else other[kk].mean()) if key in ['M1','M2','complete'] else np.nan
                outputs.append([region,key,len(a),len(b),a.mean(),b.mean(),ratio(a,b),np.exp(np.mean(np.log(b))-np.mean(np.log(a))) if min(y[np.r_[cc,kk]])>0 else np.nan,min(loo),max(loo),swap])
    save('pkm_samples.tsv','region library label TPM',obs)
    save('pkm_prior.tsv','region arm n present older difference',check)
    save('pkm.tsv','region endpoint ctrl loss ctrl_avg loss_avg arithmetic geometric min_single_omit max_single_omit differential_reassignment',outputs)
    save('pkm_inputs.tsv','file sha256',[[f.name,digest(f)] for f in [gtf,fasta,ref,protein]])
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
