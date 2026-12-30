"""Public P47T marker and Syn P17 coding-path screens. Run path313.py GTF OUT from root.
GTF is the gzipped Ensembl mouse release 92 annotation pinned for ig1.py.
"""
from branch276 import design,pinned,defaultdict,gzip,csv,sys,np,Path,re
from variant178 import counts,REGIONS,labels
from receptor308 import baseline,coverage,HERE,dump
import hashlib

G='NPTN','BSG'
PANELS={'syn':'SYT1 SV2A','endothelial':'CLDN5 PECAM1 ESAM KDR','pericyte':'PDGFRB RGS5 CSPG4',
        'astrocyte':'ALDH1L1 SOX9 AQP4 HEPACAM','oligodendrocyte':'MOG MAG OPALIN MYRF',
        'granule':'GABRA6 GABRD GRM4','Purkinje':'PCP2 GRID2 ITPR1','neuronal':'SNAP25 RBFOX3 MAP2'}
def calibrated():
    with (HERE/'transfer312.tsv').open()as f:
        return {(r['study'],r['method']):r for r in csv.DictReader(f,delimiter='\t')
          if r['target']=='NPTN'and r['denominator']=='BSG' and r['study']!='GSE156243'}
def verify(ref,k,v,c):
    a=ref[k]
    baseline('NPTN/BSG',v,float(a['relative']),axes=[('control',sum(c)),('loss',sum(~c))],
       reference_axes=[('control',int(a['control'])),('loss',int(a['loss']))],
       settings=k,reference_settings=(a['study'],a['method']),atol=6e-8)

def shifts(x,c,sex):
    def one(mask):
        s=[]
        for i in np.unique(sex):
            p=mask&(sex==i)
            if not (p&c).any() or not(p&~c).any() or (x[p]<=0).any():return np.nan
            s.append(np.log(x[p&~c]).mean()-np.log(x[p&c]).mean())
        return np.exp(np.mean(s))
    omit=[one(k)for k in ~np.eye(len(c),dtype=bool)]
    ok=[v for v in omit if np.isfinite(v)]
    return [one(np.ones(len(c),bool)),len(ok),min(ok,default=np.nan),max(ok,default=np.nan)]

def tissue(out,ref,seen):
    names,t=counts();a=[]
    for r in REGIONS:
        keep=np.array([i.startswith(r+'_')for i in names])
        mut,sex,w,j=labels(np.array(names)[keep]);c=~mut
        x,y=(t[g][keep]for g in G)
        k='GSE215425',r
        verify(ref,k,shifts(x/y,c,sex)[0],c);seen.append(k)
        for tag,group in PANELS.items():
            if r!='CB' and tag in ['granule','Purkinje']:continue
            u=np.array([t[g][keep]for g in group.split()])
            for i in range(-1,len(u)):
                h=u if i<0 else np.delete(u,i,axis=0)
                den=np.prod(h,axis=0)**(1/len(h))
                for g,v in zip(G,[x,y]):
                    v=v/den if np.all(den>0)else np.zeros_like(v)
                    q=shifts(v,c,sex)
                    score=w @ np.log(v) if np.all(v>0)else None
                    ext=sum(abs(score)>=abs(score[j])-1e-10)if score is not None else 'NA'
                    a.append([r,tag,group.split()[i]if i>=0 else '-',g,*q,ext,len(w)])
    dump(out/'panel313.tsv','region panel omitted_gene target relative valid_omissions low high as_extreme assignments',a)

def annot(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==next(s.split()[0]for s in (HERE/'ig1.sha256').read_text().splitlines()if s.endswith('gtf.gz'))
    ann={};cds=defaultdict(list)
    with gzip.open(path,'rt')as f:
        for l in f:
            if 'gene_name "Nptn"'not in l and 'gene_name "Bsg"'not in l:continue
            row=l.split('\t')
            if row[2] not in ('transcript','CDS'):continue
            tid=re.search('transcript_id "([^"]+)',l)[1]
            if row[2]=='transcript':
                ann[tid]=(re.search('transcript_name "([^"]+)',l)[1],'cds_start_NF'in l or 'cds_end_NF'in l)
            else:cds[tid].append(int(row[4])+1-int(row[3]))
    return ann,cds

def transcript(out,ref,seen,gtf):
    ann,cds=annot(gtf);a=[];b=[];e=[]
    _,paths=pinned()
    for study,c,data in design(paths,G):
        s=np.zeros(len(c));paths_by_gene=defaultdict(dict)
        for tid,(g,t,eff,z) in data.items():
            n,partial=ann[tid];h=cds[tid]
            a.append([study,g,tid,n,t,int(partial),','.join(map(str,h))or'-',eff,z[c].mean(),z[~c].mean(),*shifts(z,c,s)])
            for label,ok in [('all',True),('coding',t=='protein_coding'),
                  ('noNF',t=='protein_coding'and not partial),
                  ('shared_ends',t=='protein_coding'and not partial and h[0]==(91 if g=='NPTN'else 67)and h[-1]in([58,61]if g=='NPTN'else[61])),
                  ('extra348',t=='protein_coding'and 348 in h),
                  ('common',t=='protein_coding'and 348 not in h and not partial and h[0]==(91 if g=='NPTN'else 67)and sum(h)>=800)]:
                if ok:paths_by_gene[g].setdefault(label,{})[n]=z
        def total(g,m,omit='-'):
            return sum((u for n,u in paths_by_gene[g][m].items()if n!=omit),s)
        for left in paths_by_gene['NPTN']:
            for right in paths_by_gene['BSG']:
                x,y=total('NPTN',left),total('BSG',right)
                with np.errstate(divide='ignore',invalid='ignore'):
                    q=shifts(x/y,c,s) if np.min(y)>0 else [np.nan,0,np.nan,np.nan]
                if left==right and left in ('all','coding'):
                    key=study,left;verify(ref,key,q[0],c);seen.append(key)
                b.append([study,left,right,*q])
        for kind in ['all','coding']:
            for g in G:
                for n in paths_by_gene[g][kind]:
                    x,y=(total(l,kind,n) for l in G)
                    e.append([study,kind,n,*shifts(x/y,c,s)])
    cols=' relative valid_omissions low high'
    dump(out/'map313.tsv','study gene transcript name type incomplete cds_lengths effective_length control_mean loss_mean'+cols,a)
    dump(out/'split313.tsv','study nptn bsg'+cols,b)
    dump(out/'drop313.tsv','study scope omit'+cols,e)

if __name__=='__main__':
    gtf,out=map(Path,sys.argv[1:]);ref=calibrated();seen=[]
    tissue(out,ref,seen)
    transcript(out,ref,seen,gtf)
    assert coverage('transfer312',ref,seen,required=['relative'],available=next(iter(ref.values())))['status']=='complete'
