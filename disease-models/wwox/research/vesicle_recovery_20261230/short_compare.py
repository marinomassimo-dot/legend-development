"""Aggregate short-event contrasts. Exclude target from all backgrounds."""
from read_analysis import ids,load
from pathlib import Path
from compare_guides import writer
import numpy as np,sys,csv,math,itertools,gzip,collections,re
H={x['event']:x for x in csv.DictReader(open('homology.tsv'),delimiter='\t')}
def mouse(d,release):
    tx=collections.defaultdict(list)
    meta={}
    genes={e.split(':')[0] for e in H}
    annotation=(d/'reference_ensembl_r92' if release=='92' else d)/f'Mus_musculus.GRCm38.{release}.gtf.gz'
    for l in gzip.open(annotation,'rt'):
        if '\texon\t' not in l or 'transcript_biotype "protein_coding"' not in l:continue
        g=re.search(r'gene_name "([^"]+)',l)
        if not g or g[1].upper() not in genes:continue
        t=re.search('transcript_id "([^"]+)',l)[1]+'.'+re.search('transcript_version "([^"]+)',l)[1]
        u=l.split('\t')
        tx[t].append((int(u[3]),int(u[4])))
        meta[t]=(u[0],g[1].upper())
    for g in ['GSE158681','GSE158682']:
        data={row['Name']:row for row in csv.DictReader(gzip.open(next(d.glob(g+'*TPM*gz')),'rt'),delimiter='\t') if row['Name'] in tx}
        good=[k for k in data if int(data[k]['Length'])==sum(y-x+1 for x,y in tx[k])]
        for group in (['S','N','global'] if g=='GSE158681' else ['CRTX_S']):
            pick=[k for k in next(iter(data.values())) if k.startswith(group+'_') or (group=='global' and k.startswith(('WT_','KO_')))]
            records={}
            for e,h in H.items():
                if h['reciprocal']!='1':continue
                a,b=int(h['start1']),int(h['end1'])
                included=[]
                skipped=[]
                for t in good:
                    if meta[t]!=(h['chrom'],e.split(':')[0]):continue
                    ex=sorted(tx[t])
                    if (a,b) in ex:included.append(t)
                    elif any(x[1]<a and y[0]>b for x,y in zip(ex,ex[1:])):skipped.append(t)
                if included and skipped:
                    records[e]=np.array([[sum(float(data[k][s]) for k in mask) for s in pick] for mask in [included,skipped]])
            yield g+'_'+group,pick,records

def metric(z,k):
    total=z.sum(0)
    inc=z[0]/total
    return inc[k].mean()-inc[~k].mean()
def run(source,pick,A,floors):
    k=np.array(['KO' in t for t in pick])
    X=next(e for e in A if e.startswith('ATP6V0A1:') and ':N' not in e)
    for e,z in sorted(A.items()):
        log([source,e,' '.join(pick),','.join(map(str,z[0])),','.join(map(str,z[1]))])
    for floor in floors:
        pool={}
        for e,z in A.items():
            n=z.sum(0)
            if min(n)<floor:continue
            inc=z[0]/n
            delta=metric(z,k)
            omit=[metric(np.delete(z,i,axis=1),np.delete(k,i)) for i in range(len(k))] if min(k.sum(),(~k).sum())>1 else [np.nan]
            pool[e]=[inc[~k].mean(),inc[k].mean(),delta,math.exp(np.mean(np.log(n)))]
            if floor==floors[0]:
                out([source,e,H.get(e,{}).get('s2_from_mm9','-'),*np.round([min(n),*pool[e],min(omit),max(omit)],6)])
        if X not in pool:
            w([source,floor,'insufficient_target',len(pool),'NA','NA','NA','NA','NA','NA','NA'])
            continue
        wt,ko,delta,den=pool[X]
        ctrl=[e for e in pool if not e.startswith('ATP6V0A1:')]
        one={}
        for e in sorted(ctrl,key=lambda e:(-pool[e][3],e)):one.setdefault(e.split(':')[0],e)
        for tag,V in [('all',ctrl),('one_per_gene',list(one.values())),('mm9_lift',[e for e in ctrl if H[e]['s2_from_mm9']!='-']),('near',[e for e in ctrl if abs(pool[e][0]-wt)<=.15 and .5<=pool[e][3]/den<=2]),('depth',[e for e in ctrl if .5<=pool[e][3]/den<=2])]:
            effects=np.array([pool[e][2] for e in V])
            med=round(np.median(effects)*100,4) if V else 'NA'
            w([source,floor,tag,len(V),round(100*wt,4),round(100*ko,4),round(100*delta,4),med,sum(effects<0),sum(effects<=delta),','.join(e.split(':')[0] for e in V) if len(V)<26 else '-'])
            if tag in ('near','mm9_lift'):
                for e in V:match([source,floor,tag,e,*np.round(pool[e],5)])

if __name__=='__main__':
    d=Path(sys.argv[1])
    prefix=sys.argv[2]
    w=writer(prefix+'_summary','source floor reference others target_ctrl_pct target_ko_pct target_pp median_pp lower as_low genes')
    log=writer(prefix+'_counts','source event arm include skip')
    out=writer(prefix+'_site','source event external minimum WT KO diff mean_depth omit_low omit_high')
    match=writer(prefix+'_match','source floor reference event WT KO diff mean_depth')
    if prefix in ('mm','mm92'):
        for s,L,A in mouse(d,'92' if prefix=='mm92' else '100'):run(s,L,A,[1,.25,5])
    elif prefix=='hs':
        m=[]
        Z=load(d/'ves','short',m)
        sums=Path('short_reads.sha256')
        if sums.exists():assert ''.join(m)==sums.read_text()
        else:sums.write_text(''.join(m))
        for j,q in enumerate(['all','Q20']):
            A={s[:-3]:np.array([Z[s][j],Z[s[:-3]+':out'][j]]) for s in Z if s.endswith(':in')}
            assert len(A)==346
            run(q,['WT1','WT2','KO1','KO2','KO3','KO4'],A,[30,15,50])
