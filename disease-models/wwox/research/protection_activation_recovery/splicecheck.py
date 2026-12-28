"""Audit T-channel transcript scope and local cassette estimates in public P17 libraries."""
from pathlib import Path
import csv,gzip,sys,hashlib,itertools,re
from collections import defaultdict
import numpy as np
from preservation import HERE
cache,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True,parents=True)
inputs={}
for l in (HERE/'ig1.sha256').read_text().splitlines():
    d,p=l.split()
    if p.startswith(('GSE158681','GSE158682','gtf.gz')):
        assert hashlib.sha256((cache/p).read_bytes()).hexdigest()==d
        inputs[p.split('_')[0]]=cache/p
group={}
ex=defaultdict(list)
with gzip.open(inputs['gtf.gz'],'rt') as f:
    for s in f:
        if not any(t in s for t in ('"Cacna1g"','"Cacna1h"','"Cacna1i"','"Hcn2"')):continue
        row=s.split('\t')
        if row[2] not in ('transcript','exon') or 'transcript_biotype "protein_coding"' not in s:continue
        tags=dict(re.findall(r'(\w+) "([^"]+)"',row[8]))
        t=tags['transcript_id']+'.'+tags['transcript_version']
        if row[2]=='transcript':
            group[t]=[tags['gene_name'],tags['transcript_name'],int('cds_start_NF' not in s and 'cds_end_NF' not in s)]
        else:
            ex[t].append((int(tags['exon_number']),int(row[3]),int(row[4])))
ref=next(t for t,x in group.items() if x[1]=='Cacna1g-202')
def locus(n):return next((a,b) for i,a,b in ex[ref] if i==n)
e14,e25,e26=map(locus,(14,25,26))
assert [b-a+1 for a,b in (e14,e25,e26)]==[69,214,54]
for t,(g,name,ok) in group.items():
    c=[(a,b) for _,a,b in ex[t]]
    rec=[len(c),'NA','NA','NA']
    if g=='Cacna1g':
        alt=[z for z in c if z[0]==e25[0] or z[1]==e25[1]]
        assert len(alt)==1 and alt[0][1]-alt[0][0]+1 in [214,193]
        rec[1:]=[int(z in c) for z in (e14,e25,e26)]
    group[t]=[g,name,ok,*rec]
def save(file,cols,rows):
    with (out/('splicecheck_'+file+'.tsv')).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split())
        for row in rows:w.writerow([round(float(v),6) if isinstance(v,(float,np.floating)) else v for v in row])
save('paths','transcript gene name no_CDS_NF n_exons plus69 long214 plus54',[[k,*v] for k,v in sorted(group.items())])
stats=[];support=[];parts=[]
for series in ['GSE158681','GSE158682']:
    with gzip.open(inputs[series],'rt') as f:
        r=csv.reader(f,delimiter='\t')
        names=next(r)
        ix=[i for i,n in enumerate(names) if n.startswith(('S_Ctrl_','S_KO_','CRTX_S_Ctrl_','CRTX_S_KO_'))]
        k=np.array(['KO_' in names[i] for i in ix])
        tab={l[0]:(float(l[2]),np.array([float(l[i]) for i in ix])) for l in r if l[0] in group}
    assert set(group)==set(tab)
    for t,(length,v) in tab.items():
        support.append([series,t,length,v[~k].mean(),v[k].mean(),sum(v>0)])
    gt=[t for t,q in group.items() if q[0]=='Cacna1g']
    whole=sum(tab[t][1] for t in gt)
    for col,name in enumerate(['plus69','long214','plus54'],4):
        inside=sum(tab[t][1] for t in gt if group[t][col])
        def diff(z):return 100*(z[k].mean()-z[~k].mean())
        for t in sorted(gt):
            v=tab[t][1]
            amt=diff(v/whole)
            restricted='NA' if ((whole-v)<=0).any() else diff((inside-v*group[t][col])/(whole-v))
            parts.append([series,name,group[t][1],group[t][col],amt,amt*group[t][col],restricted])
    for mode in ('coding','no_CDS_NF'):
        for basis in ('TPM','weighted_proxy'):
            def total(g,col=None):
                ts=[t for t,q in group.items() if q[0]==g and (q[2] or mode=='coding') and (col is None or q[col])]
                return sum(tab[t][1]*(tab[t][0] if basis!='TPM' else 1) for t in ts)
            def line(term,a,b,pp=False):
                if (b<=0).any() or (not pp and (a<=0).any()):
                    stats.append([series,mode,basis,term,'incomplete',*['NA']*7])
                    return
                z=100*a/b if pp else np.log2(a/b)
                def delta(mask):return z[mask&k].mean()-z[mask&~k].mean()
                conv=lambda v:v if pp else 2**v
                d=delta(np.ones(len(k),bool))
                loo=[conv(delta(np.arange(len(k))!=i)) for i in range(len(k))]
                perms=[np.isin(np.arange(len(k)),ii) for ii in itertools.combinations(range(len(k)),int(sum(k)))]
                extreme=sum(abs(z[u].mean()-z[~u].mean())>=abs(d)-1e-10 for u in perms)
                stats.append([series,mode,basis,term,'pp' if pp else 'fold',conv(z[~k].mean()),conv(z[k].mean()),conv(d),min(loo),max(loo),extreme,len(perms)])
            for j,g in enumerate(['plus69','long214','plus54'],4):line(g,total('Cacna1g',j),total('Cacna1g'),True)
            for gene in ['Cacna1g','Cacna1h','Cacna1i']:
                line(gene+'/Hcn2',total(gene),total('Hcn2'))
            line('G/I',total('Cacna1g'),total('Cacna1i'))
save('support','series transcript effective_length mean_control_tpm mean_KO_tpm n_detected',support)
save('changes','series scope basis term scale ctrl ko change omit_min omit_max extreme total',stats)
save('contributions','series term transcript carries_feature delta_share_pp direct_contribution_pp feature_delta_if_removed_pp',parts)
