"""Public GSE267989 expression export. Reconcile 32 profiles with 27 series records first."""
from tools_vt import *
import numpy as np,gzip
from collections import defaultdict, Counter
from itertools import combinations
sets={
 'retromer':'Vps26a Vps26b Vps29 Vps35','SV':'Syp Sv2a Vamp2 Syn1','V1':'Atp6v1h Atp6v1a Atp6v1d Atp6v1f','V0':'Atp6v0a1 Atp6v0c',
 'RAVE':'Dmxl2 Rogdi Wdr7','coat':'Synj1 Dnajc6 Hspa8','TLDc':'Tbc1d24 Oxr1 Ncoa7 Meak7','GABA':'Gad1 Gad2 Slc32a1','GLU':'Slc17a6 Slc17a7',
 'AMPA':'Gria1 Gria2 Gria3 Gria4','GABA_AR':'Gabra1 Gabrb2 Gabrg2','endolys':'Vps18 Vps39 Rab7','lysosome':'Lamp1 Lamp2 Ctsd','astro':'Gfap Aif1',
 'energy':'Ckb Ckmt1 Aldoa Pkm Pgk1 Hk1','IEG':'Arc Egr1 Fos Npas4','PV':'Pvalb Kcnc1 Kcnc2 Syt2','HSP':'Hspa1a Hspa1b Ddit3 Atf4'}
def inp(p):
    fs=[p/('GSE267989_'+s)for s in ('expressiondata.tsv.gz','series_matrix.txt.gz')]
    with gzip.open(fs[1],'rt')as f:
        tbl=list(csv.reader(f,delimiter='\t'))
        get=lambda v:next(r[1:]for r in tbl if r and r[0]==v)
        gs=dict(zip(get('!Sample_title'),get('!Sample_geo_accession'),strict=True))
    assert len(gs)==27
    data=defaultdict(dict);skips=Counter();files={}
    with gzip.open(fs[0],'rt')as f:
        read=csv.reader(f,delimiter=' '); assert next(read)==['mice','set','sample_id','file','fpkm','symbol']
        for ix,(rid,animal,label,code,file,v,g)in enumerate(read,1):
            t=animal+' '+label
            assert int(rid)==ix
            if t not in files:files[t]=(code,file)
            assert files[t]==(code,file)
            if g in data[t]:skips[g]+=1
            data[t][g]=float(v) if v!='NA'else np.nan
    assert len(data)==32 and set(gs)<=data.keys()
    labels=list(data);gn=sorted(set.intersection(*(set(r)for r in data.values()))-set(skips))
    x=np.array([[data[t][g]for t in labels]for g in gn])
    return fs,labels,gn,x,gs,files,skips
def pairs(labels,gs):
    for drug in ('R55','R33','veh.'):
        for method in ('matched','published_samples','file_pairs','all_labeled'):
            m=[t.split()[0]for t in labels if t.endswith(' '+drug+' inj.')]
            if method in ('matched','published_samples'):m=[u for u in m if u+' '+drug+' inj.' in gs]
            side=lambda u,s:u+' '+drug+' '+s+'.'
            if method in ('matched','file_pairs'):m=[u for u in m if side(u,'con')in (gs if method=='matched'else labels)]
            yield (drug,method),([labels.index(side(u,'inj'))for u in m],[labels.index(side(u,'con'))for u in m if side(u,'con')in labels])
def calc(labels,gs,data):
    mats=dict(pairs(labels,gs))
    for drug,ref in [('R55','veh.'),('R33','veh.'),('R55','R33')]:
        for spec in ['matched','file_pairs','published_samples','all_labeled']:
            a,u=mats[drug,spec];b,v=mats[ref,spec]
            for cond,ids in [('inj',a+b),('control_side',u+v),('within',a+b)]:
                if spec in ('published_samples','all_labeled') and cond!='inj':continue
                n,m=len(a),len(b)
                z=data[:,ids]
                if cond=='within':z=z-data[:,u+v]
                yield (drug,ref,spec,cond,n,m),z
def run(p):
    fs,labels,gn,x,gs,files,skips=inp(p)
    write('drug_sources','file sha256',[(f.name,sha(f))for f in fs])
    write('drug_units','group sample gsm file_id positive nonfinite',[(t,files[t][0],gs.get(t),files[t][1].split('_R1')[0],sum(v>0),sum(~np.isfinite(v)))for t,v in zip(labels,x.T)])
    write('drug_excluded','gene repeats',sorted(skips.items()))
    parts={k:q.split()for k,q in sets.items()}
    for k in sorted(set(' '.join(sets.values()).split()+'Wwox Sorl1 Gphn Rab35 Arf6 Cyth2 Nptx2 Slc6a1'.split())):parts[k]=[k]
    names=[];values=[];qc=[]
    for k,l in parts.items():
        absent=[g for g in l if g.lower() not in gn]
        if absent:
            qc.append([k,'absent_or_duplicate',','.join(absent)])
            continue
        v=x[[gn.index(g.lower())for g in l]]
        u=v.sum(0)
        if not np.all(np.isfinite(u)&(u>0)):
            qc.append([k,'nonpositive_or_missing',','.join(t for j,t in enumerate(labels)if not u[j]>0)])
            continue
        names.append(k);values.append(np.log2(u))
    for k,l in [('GABA','GLU'),('AMPA','GABA_AR'),('V1','V0'),('TLDc','SV'),('retromer','SV')]:
        if k not in names or l not in names:continue
        names.append(k+'/'+l);values.append(values[names.index(k)]-values[names.index(l)])
    write('drug_qc','name reason affected',qc)
    out=[]
    for key,z in calc(labels,gs,np.stack(values)):
        n,m=key[-2:]
        def effect(k):return z[:,k].mean(1)-z[:,~k].mean(1)
        ix=np.arange(n+m);pa=np.stack([effect(np.isin(ix,sub))for sub in combinations(ix,n)])
        oo=np.stack([z[:,(ix<n)&(ix!=j)].mean(1)-z[:,(ix>=n)&(ix!=j)].mean(1)for j in ix])
        for k,r,w in zip(names,pa.T,oo.T):out.append([*key,k,*2**np.array([r[0],w.min(),w.max()]),sum(abs(r)>=abs(r[0])-1.e-10),len(r)])
    write('drug_effect','treatment ref sample_set contrast n_t n_r readout fold omit_min omit_max abs_ge allocations',out)
if __name__=='__main__':run(Path(sys.argv[1]))
