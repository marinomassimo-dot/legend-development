"""Cross-model event correspondence on exact cassette and flanking endpoints.
Run from root with GSE294763 workbook directory, ig1 cache, output. Descriptive only.
"""
import gzip,sys,csv,hashlib
from collections import defaultdict
from pathlib import Path
import numpy as np
from pt259 import rows
from pooled256 import Counts
from interaction249 import dump
focus={'SE_15298','SE_12071','SE_20364'}
def family2(src):
    it=rows(src,'PSI_matrix_sample');h=next(it)[2:]
    order=[h.index(i)for i in ('WT_F_1','WT_F_2','WT_F_3','KO_F_1','KO_M_3','KO_M_4')]
    events={}
    for k,pos,*obs in it:
        if not pos or not pos.startswith('SE@'):continue
        try:v=np.array([float(obs[i])for i in order])
        except (ValueError,TypeError):continue
        if not ((v>=0)&(v<=1)).all():continue
        _,chrom,coords,outer=pos.split('@')
        a,b=map(int,coords.split('-'));l,r=map(int,outer.split('-'))
        events[k]=(chrom.removeprefix('chr'),l,a,b,r,v)
    assert len(events)==11687
    return events
def paths(source,events):
    inc=defaultdict(set);sk=defaultdict(set);types={};reverse=defaultdict(list);exact=defaultdict(list)
    for k,(chrom,l,a,b,r,_)in events.items():
        reverse[chrom,l,r].append(k);exact[chrom,l,a,b,r].append(k)
    exons=defaultdict(list);high=defaultdict(set)
    for ch,l,r in reverse:high[ch].add(l)
    with gzip.open(source,'rt')as f:
        for line in f:
            if '\texon\t' not in line or 'gene_name "'not in line:continue
            ch,_,_,a,b,_,strand,_,details=line.split('\t')
            if ch not in high:continue
            tid=details.split('transcript_id "')[1].split('"')[0]
            gene=details.split('gene_name "')[1].split('"')[0]
            types[tid]=details.split('transcript_biotype "')[1].split('"')[0]
            exons[ch,gene,tid,strand].append((int(a),int(b)))
    for (ch,gene,t,s),ex in exons.items():
        ex.sort()
        for i,(_,l)in enumerate(ex[:-1]):
            if l not in high[ch]:continue
            a,b=ex[i+1]
            for k in reverse.get((ch,l,a),()):sk[k].add((gene,s,t))
            if i+2<len(ex):
                for k in exact.get((ch,l,a,b,ex[i+2][0]),()):inc[k].add((gene,s,t))
    output=[]
    for k in sorted(inc.keys()&sk.keys()):
        names={(g,s)for g,s,t in inc[k]|sk[k]}
        if len(names)!=1 or inc[k]&sk[k]:continue
        gene,strand=names.pop()
        output.append((k,gene,strand,[sorted(t for g,s,t in f[k])for f in (inc,sk)]))
    return output,types
def check(cache):
    for line in Path(__file__).with_name('ig1.sha256').read_text().splitlines():
        hx,name=line.split()
        if name.startswith(('gtf.gz','GSE158681_','GSE158682_')):
            assert hashlib.file_digest((cache/name).open('rb'),'sha256').hexdigest()==hx
def effects(a,b):
    v=np.mean(b)-np.mean(a);z=[np.mean(b)-np.mean(np.delete(a,i))for i in range(len(a))]+[np.mean(np.delete(b,i))-np.mean(a)for i in range(len(b))]
    return v,min(z),max(z)
def bulk(cache,matched,types,events,o):
    keep={t for _,_,_,arms in matched for arm in arms for t in arm}
    details=[];summary=[];picked=[];probes=[]
    for study,cohorts in [('158681',{'S_H':('S_Ctrl_','S_KO_'),'N_H':('N_Ctrl_','N_KO_'),'whole_H':('WT_','KO_')}),('158682',{'S_C':('CRTX_S_Ctrl_','CRTX_S_KO_')})]:
        with gzip.open(next(cache.glob('GSE'+study+'_*.gz')),'rt')as f:
            it=csv.reader(f,delimiter='\t');h=next(it)[3:];m={}
            for row in it:
                t=row[0].split('.')[0]
                if t in keep:
                    assert t not in m
                    m[t]=np.array(row[3:],float)
        for group,(ctrl,loss)in cohorts.items():
            first=[j for j,x in enumerate(h)if x.startswith(ctrl)]
            second=[j for j,x in enumerate(h)if x.startswith(loss)]
            assert min(len(first),len(second))>=2
            for paths in ('all','coding'):
                by=defaultdict(list)
                for k,g,s,arms in matched:
                    select=[[t for t in arm if t in m and (paths=='all' or types[t]=='protein_coding')]for arm in arms]
                    if not all(select):continue
                    a,b=[sum(m[t]for t in arm)[first+second]for arm in select]
                    if min(a+b)<=0 or max(a)<=0 or max(b)<=0:continue
                    u=a/(a+b);v=events[k][-1];n=len(first)
                    left=effects(v[:3],v[3:]);right=effects(u[:n],u[n:])
                    record=[group,paths,k,g,s,min(a+b),*left,*right,np.mean(u[:n]),np.mean(u[n:])]
                    if k in focus:details.append(record)
                    by[g].append(record)
                # Select before sign comparison, maximin TPM then event ID.
                for g in sorted(by):
                    picked.append(min(by[g],key=lambda t:(-t[5],t[2])))
                for cutoff in (1,10):
                    choices=[t for t in picked if t[0:2]==[group,paths]and t[5]>=cutoff]
                    for criterion in ('all','sorted_large','sorted_large_robust','both_robust'):
                        for block in ('retain','omit_three'):
                            sel=[t for t in choices if block=='retain' or t[3] not in ('Slc4a4','Ppp3ca','Nptn')]
                            if criterion!='all':sel=[t for t in sel if abs(t[6])>=.1]
                            if 'robust'in criterion:sel=[t for t in sel if t[7]*t[8]>0]
                            if criterion=='both_robust':sel=[t for t in sel if t[10]*t[11]>0]
                            sel=[t for t in sel if t[6]*t[9]!=0]
                            if not sel:continue
                            x=np.array([t[6]for t in sel]);y=np.array([t[9]for t in sel])
                            same=int((x*y>0).sum());marg=float((x>0).mean()*(y>0).mean()+(x<0).mean()*(y<0).mean())
                            summary.append([group,paths,cutoff,criterion,block,len(sel),same,same/len(sel),marg,np.median(abs(y)),np.corrcoef(x,y)[0,1] if len(sel)>1 else np.nan])
    keys='model paths event gene strand min_TPM d_sorted sorted_omit_low sorted_omit_high d_bulk bulk_omit_low bulk_omit_high mean_control mean_loss'
    assert len({t[2]for t in details})==3
    dump(o/'same259.tsv',keys,details)
    dump(o/'joint259.tsv','model paths min_TPM criterion block genes same fraction independent_margins median_abs_d_bulk pearson',summary)
    dump(o/'selected259.tsv',keys,[t for t in picked if t[3] in ('Slc4a4','Ppp3ca','Nptn')])
def lineage(o):
    d=Counts();g='SLC4A4 SNX27 PPP3CA PPP3CB PPP3R1 PTBP1 PTBP2 NPTN CAR4 CAR14 SLC1A2 GSR GCLC SLC7A11'
    result=[]
    for group,mask in d.select().items():
        if group not in ('Astro','A_alt','A_quiet','Exc','Inh','E_DG','E_other'):continue
        overlap,w=d.weight(mask,5)
        (a,p,_,na),(b,q,_,nb)=d.layer(w,d.loc(g))
        for gene,x,y,l,r in zip(g.split(),a,b,p,q):
            result.append([group,gene,overlap,na,nb,l,r,x,y,y/x if x else np.nan])
    dump(o/'enzyme259.tsv','gate gene weight n_ctrl n_loss UMI_ctrl UMI_loss CPM_ctrl CPM_loss fold',result)
if __name__=='__main__':
    src,cache,o=map(Path,sys.argv[1:])
    check(cache);events=family2(src);matched,types=paths(cache/'gtf.gz',events)
    print(len(events),len(matched));bulk(cache,matched,types,events,o);lineage(o)
