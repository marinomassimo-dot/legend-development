"""Cycle 97. Descriptive screening of matching exon paths, never junction counts.
Run python3 -B ig1.py DIRECTORY_OF_PUBLIC_INPUTS OUTPUT_DIRECTORY.
"""
import csv
import gzip
import hashlib
from collections import defaultdict
from pathlib import Path
import re
import itertools
import sys
import numpy as np
import zipfile
import xml.etree.ElementTree as ET
def sheets(f):
 z=zipfile.ZipFile(f)
 text=lambda e:''.join(t.text or '' for t in e.findall('.//{*}t'))
 s=[text(e) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
 for name in z.namelist():
  if name.startswith('xl/worksheets/sheet') and name.endswith('.xml'):
   for row in ET.fromstring(z.read(name)).findall('.//{*}row'):
    a={}
    for cell in row.findall('{*}c'):
     v=cell.findtext('{*}v')
     if v is not None:a[cell.get('r').rstrip('0123456789')]=s[int(v)] if cell.get('t')=='s' else v
    yield name,row.get('r'),a

here=Path(__file__).resolve().parent
cache,out=map(Path,sys.argv[1:])
out.mkdir(parents=True,exist_ok=True)
for ln in (here/'ig1.sha256').read_text().splitlines():
    digest,name=ln.split()
    if hashlib.sha256((cache/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
def write(name,cols,rows):
    with (out/('ig1_'+name+'.tsv')).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split())
        for row in rows:
            w.writerow([round(x,7) if isinstance(x,float) else x for x in row])

dev={a['B']:a for _,_,a in sheets(cache/'7.xlsx') if a.get('G') and a.get('H') in ('M1','M2','M3','M4')}
targets={a['B']:''.join({'1':'+','-1':'-','0':'.'}.get(a.get(k),'?') for k in 'IJKL')
         for _,_,a in sheets(cache/'11.xlsx') if a.get('B') in dev}
panel='Mbnl1 Mbnl2 Rbfox1 Rbfox2 Rbfox3 Nova1 Nova2 Ptbp1 Ptbp2 Nptn Slc17a7 Camk2a Satb2 Gad1 Gad2 Slc32a1 Slc1a1 Slc16a7 Pick1 Rab11a Rab11b Gria2 Gabra1 Gabra2 Gabrg2'.split()
wanted=set(panel)|{a['G'] for a in dev.values()}
ex=defaultdict(list)
types={}
with gzip.open(cache/'gtf.gz','rt') as f:
    for l in f:
        if '\texon\t' not in l or 'gene_name "' not in l: continue
        gene=l.split('gene_name "')[1].split('"')[0]
        if gene not in wanted:continue
        row=l.split('\t')
        tid=l.split('transcript_id "')[1].split('"')[0]
        types[tid]=l.split('transcript_biotype "')[1].split('"')[0]
        sign=1 if row[6]=='+' else -1
        a,b=sorted((int(row[3])*sign,int(row[4])*sign))
        ex[gene,tid,row[0],sign].append((a,b))

# All three lengths must match exactly in transcription order.
events=defaultdict(list)
for key,a in dev.items():
    m=re.match(r'CA-\d+-(\d+)-(\d+)-(\d+)-(\d+)\[',key)
    if m:
        u,v,w,x=map(int,m.groups())
        events[a['G'],v-u,w-v,x-w].append(key)
inc=defaultdict(set)
skip=defaultdict(set)
coords=defaultdict(set)
bygene=defaultdict(set)
for (gene,tid,chrom,strand),xs in ex.items():
    xs.sort()
    bygene[gene].add(tid)
    for left,right in zip(xs,xs[1:]):
        skip[gene,chrom,strand,left[1],right[0]].add(tid)
    for left,(a,b),right in zip(xs,xs[1:],xs[2:]):
        for key in events.get((gene,a-left[1]-1,b-a+1,right[0]-b-1),[]):
            coords[key].add((gene,chrom,strand,left[1],right[0]))
            inc[key].add(tid)
matched={}
for key,places in coords.items():
    if len(places)!=1: continue
    loc=next(iter(places))
    if skip[loc] and not inc[key]&skip[loc]:
        matched[key]=(inc[key],skip[loc])
print('reference',len(dev),'resolved pairs',len(matched))
nk=next(k for k in matched if dev[k]['G']=='Nptn')
assert 'ENSMUST00000177292' in matched[nk][0] and 'ENSMUST00000176557' in matched[nk][1]
print(nk,targets[nk])
write('paths','gene event module model_MBNL_RBFOX_NOVA_PTBP in_ids skip_ids',
      ((dev[k]['G'],k,dev[k]['H'],targets.get(k,'NA'),','.join(sorted(i)),','.join(sorted(j))) for k,(i,j) in sorted(matched.items())))
summ,detail,markers,libs,ratios=[],[],[],[],[]
scores,focus,lengths=[],[],[]
def geom(x):return np.exp(np.mean(np.log(x),axis=0))
def fold(x,k):return geom(x[k])/geom(x[~k])
def change(v,k):return v[k].mean()-v[~k].mean()
def lrange(v,k):
    vals=[change(np.delete(v,i),np.delete(k,i)) for i in range(len(k))]
    return min(vals),max(vals)

for study,models in [('158682',[('S_CTX','CRTX_S_Ctrl_','CRTX_S_KO_')]),
                     ('158681',[('S_HIP','S_Ctrl_','S_KO_'),('N_HIP','N_Ctrl_','N_KO_'),('KO_HIP','WT_','KO_')])]:
    with gzip.open(next(cache.glob('GSE'+study+'*TPM_Table.txt.gz')),'rt') as f:
        rd=csv.reader(f,delimiter='\t')
        ids=next(rd)[3:]
        mat={r[0].split('.')[0]:np.array(r[3:],float) for r in rd if r[0].split('.')[0] in types}
    for model,c,g in models:
        take=[i for i,t in enumerate(ids) if t.startswith((c,g))]
        loss=np.array([ids[i].startswith(g) for i in take])
        def tot(ts,mode='all'):
            return sum((mat[t][take] for t in sorted(ts) if t in mat and
                       (mode=='all' or types[t]=='protein_coding')),np.zeros(len(take)))
        pm={gene:tot(bygene[gene]) for gene in panel}
        e=geom([pm[i] for i in ['Slc17a7','Camk2a','Satb2']])
        i=geom([pm[i] for i in ['Gad1','Gad2','Slc32a1']])
        for name,v in {**pm,'E_index':e,'I_index':i,'E_I':e/i}.items():
            if np.all(v>0):
                markers.append([model,name,fold(v,loss),fold(v/e,loss),fold(v/i,loss),fold(v/pm['Nptn'],loss)])
        for label,tids in [('281',['ENSMUST00000085651']),('277',['ENSMUST00000176557'])]:
            x=tot(['ENSMUST00000177292'])
            y=tot(tids)
            if np.all(y>0):
                ratios.append([model,label,fold(y,loss),fold(x/y,loss),*np.exp(lrange(np.log(x/y),loss))])
        for mode in ('all','coding'):
            data=[]
            for key,(a,b) in sorted(matched.items()):
                x,y=tot(a,mode),tot(b,mode)
                if (x+y).min()<1 or not x.any() or not y.any():continue
                q=x/(x+y)
                row=dev[key]
                if key==nk:
                    for m,t in enumerate(take):
                        libs.append([model,mode,ids[t],x[m],y[m],q[m],e[m],i[m]])
                try: ref=float(row['O'])-float(row['N'])
                except (KeyError,ValueError):continue
                if not np.isfinite(ref):continue
                delta=change(q,loss)
                detail.append([model,mode,row['G'],row['H'],key,ref,q[~loss].mean(),q[loss].mean(),delta,(x+y).min()])
                if row["G"] in ("Gabrg2","Nptn","Nfasc","Gria2"):
                    focus.append([model,mode,row["G"],key,ref,delta,*lrange(q,loss),x[~loss].mean(),x[loss].mean(),y[~loss].mean(),y[loss].mean()])
                if mode=='coding':
                    def lens(ts):
                        return [sum(r-l+1 for l,r in ex[gene,t,chrom,sgn])
                                for gene,chrom,sgn,_,_ in coords[key]
                                for t in sorted(ts) if t in mat and types[t]=='protein_coding']
                    la,lb=lens(a),lens(b)
                    if len(la)==len(lb)==1:
                        lengths.append([model,row['G'],key,la[0],lb[0],la[0]/lb[0],ref,delta,(x+y).min()])
                data.append((key,row['H'],row['G'],ref,delta,(x+y).min(),q))
            _,_,_,_,obs,_,nq=next(d for d in data if d[0]==nk)
            for label,check in [
              ('M1',lambda h,r,t:h=='M1'),('M1_5TPM',lambda h,r,t:h=='M1' and t>=5),
              ('rise20',lambda h,r,t:r>=0.2),('fall20',lambda h,r,t:r<=-0.2),
              ('M1_rise20',lambda h,r,t:h=='M1' and r>=0.2),
              ('M1_rise20_5TPM',lambda h,r,t:h=='M1' and r>=0.2 and t>=5)]:
                groups=defaultdict(list)
                for key,h,gene,r,d,t,q in data:
                    if key!=nk and check(h,r,t):groups[gene].append(q)
                if not groups:continue
                per=np.array([np.median(v,axis=0) for v in groups.values()])
                dd=np.array([change(v,loss) for v in per])
                summ.append([model,mode,label,len(dd),int((dd<0).sum()),np.median(dd),
                             int((dd<=obs).sum()),obs,*lrange(nq,loss),
                             change(np.median(per,axis=0),loss)])
            # Exclude both leads when comparing maturation and regulator patterns.
            # For RBP families the 0.1 column retains small changes only.
            for j,label in enumerate(['P7_P15','Mbnl','Rbfox','Nova','Ptbp']):
                for minimum in ([.10,.20,.25] if j==0 else [0.,.10]):
                    grp=defaultdict(list)
                    for key,h,gene,r,d,t,q in data:
                        if gene in ('Nptn','Gabrg2'):continue
                        if j==0:
                            if abs(r)<minimum: continue
                            sign=np.sign(r)
                        else:
                            if minimum and abs(r)>=minimum: continue
                            sign={'+':1,'-':-1}.get(targets.get(key,'....')[j-1])
                            if not sign:continue
                        grp[gene].append(q*sign)
                    if len(grp)<3:continue
                    profile=np.array([np.median(v,axis=0) for v in grp.values()])
                    def stat(k):
                        return np.median(profile[:,k].mean(axis=1)-profile[:,~k].mean(axis=1))
                    observed=stat(loss)
                    changes=profile[:,loss].mean(axis=1)-profile[:,~loss].mean(axis=1)
                    perm=[stat(np.isin(np.arange(len(loss)),ix)) for ix in
                          itertools.combinations(range(len(loss)),int(loss.sum()))]
                    om=[]
                    for a in range(len(loss)):
                        sub=profile[:,np.arange(len(loss))!=a]
                        k=np.delete(loss,a)
                        om.append(np.median(sub[:,k].mean(axis=1)-sub[:,~k].mean(axis=1)))
                    scores.append([model,mode,label,minimum,len(grp),int((changes<0).sum()),observed,
                                   min(om),max(om),sum(abs(v)>=abs(observed)-1.e-10 for v in perm),len(perm)])
write('lengths','model gene event in_length skip_length ratio ref_P15_minus_P7 delta min_pair_tpm',lengths)
res=[]
for m in ('S_CTX','S_HIP','N_HIP','KO_HIP'):
    for label,test in [('shorter',lambda x:x<=.8),('near',lambda x:.8<x<1.25),('longer',lambda x:x>=1.25)]:
        for floor in (1,5):
            gr=defaultdict(list)
            for mod,g,key,la,lb,ratio,ref,d,t in lengths:
                if mod==m and g not in ('Nptn','Gabrg2') and test(ratio) and t>=floor:gr[g].append(d)
            if gr:
                ds=np.array([np.median(v) for v in gr.values()])
                res.append([m,label,floor,len(ds),sum(ds<0),np.median(ds),sum(ds<=-.065)])
write('bias','model bin min_TPM genes negative median at_most_minus_065',res)
write('scores','model mode direction threshold genes negative median omit_min omit_max abs_tail allocations',scores)
write('focus','model mode gene event ref_P15_minus_P7 delta omit_min omit_max mean_in_ctrl mean_in_loss mean_skip_ctrl mean_skip_loss',focus)
write('modules','model mode panel other_genes negative median_change as_low_as_Nptn Nptn_change Nptn_omit_min Nptn_omit_max change_of_library_medians',summ)
write('screen','model mode gene module event ref_P15_minus_P7 ctrl_mean loss_mean change min_pair_tpm',detail)
write('markers','model gene fold vs_E vs_I vs_Nptn',markers)
write('samples','model mode library in_tpm skip_tpm assigned_fraction E_index I_index',libs)
write('short','model short_aa short_fold long_to_short_fold omit_min omit_max',ratios)

# Transfer check on gene totals only. Same coding references and sex balancing as cycle 95.
import preservation as p
xs=[]
for model,x,genes,k,s in p.inputs(cache):
    for ref,denom in [('syn','SYN1 SNAP25 SYT1 MAP2'),('exc','SLC17A7 CAMK2A SATB2'),('inh','GAD1 GAD2 SLC32A1')]:
        if not all(g in genes for g in denom.split()):continue
        d=geom(x[[genes.index(g) for g in denom.split()]])
        if np.any(d<=0):continue
        for gene in (g.upper() for g in panel):
            if gene in genes and x[genes.index(gene)].min()>0:
                xs.append([model,ref,gene,*p.effect(np.log2(x[genes.index(gene)]/d),k,s)[:3]])
write('transfer','model ref gene fold omit_min omit_max',xs)

# Within-gene identifiability of ideal 75-nt forward cDNA windows.
# An anchor of at least 10 nt is required on each side for a junction.
cdna={}
with gzip.open(cache/'Mus_musculus.GRCm38.cdna.all.fa.gz','rt') as f:
    for l in f:
        if l.startswith('>'):
            tid=l[1:].split('.')[0]
            selected=tid in bygene['Nptn']|bygene['Gabrg2']
        elif selected:
            cdna[tid]=cdna.get(tid,'')+l.strip()
ident=[]
for key,(a,b) in matched.items():
    gene=dev[key]['G']
    if gene not in ('Nptn','Gabrg2'):continue
    _,ch,sgn,left,right=next(iter(coords[key]))
    for side,group,opposite in [('in',a,b),('skip',b,a)]:
        for t in sorted(group):
            if types[t]!='protein_coding':continue
            xs=ex[gene,t,ch,sgn]
            dna=cdna[t]
            assert len(dna)==sum(v-u+1 for u,v in xs)
            j1=sum(v-u+1 for u,v in xs if v<=left)
            j2=sum(v-u+1 for u,v in xs if v<right)
            others=[cdna[u] for u in bygene[gene] if u!=t and u in cdna]
            windows=range(len(dna)-74)
            anchors=[i for i in windows if any(i+10<=j<=i+65 for j in (j1,j2))]
            def unique(indices,pool):
                return sum(not any(dna[i:i+75] in seq for seq in pool) for i in indices)
            ident.append([gene,side,t,len(dna),j2-j1,len(windows),len(anchors),
                          unique(anchors,[cdna[u] for u in opposite if u in cdna]),
                          unique(anchors,others),unique(windows,others),len(others)])
write('windows','gene side transcript length exon_nt windows anchored distinct_from_opposite unique_anchors unique_windows other_cdnas',sorted(ident))
