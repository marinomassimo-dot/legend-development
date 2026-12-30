"""Measure reference microexon-compatible coding paths. No read-level PSI inference in P17."""
from iso import *
from mixture import read
from neighborhood import coding,table
def match(root,ref):
    coding_tx=coding(root)
    rows=[];support=defaultdict(list)
    # BED microexon boundaries. Keep both splice-site coordinates constant for the skipped path.
    for i,r in enumerate(ref):
        sj=r['total_SJs']
        if ',' in sj:continue
        u=r['ME'].rsplit('_',3);chrom=u[0][3:];strand=u[1];b=int(u[2]);e=int(u[3])
        if not sj.startswith('chr'+chrom+':'):continue
        left,right=map(int,sj.split(':')[1].split(strand))
        if not left<b<e<right:continue
        support[chrom,strand,left].append((i,b,e,right))
    path=root/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'
    paths=defaultdict(list);info={}
    key=re.compile('transcript_id "([^"]+)"');ver=re.compile('transcript_version "([^"]+)"')
    with gzip.open(path,'rt')as f:
        for l in f:
            if '\texon\t' not in l or 'transcript_biotype "protein_coding"' not in l:continue
            u=l.split('\t');t=key.search(u[8])[1]+'.'+ver.search(u[8])[1]
            if t not in coding_tx:continue
            info[t]=u[0],u[6]
            paths[t].append((int(u[3])-1,int(u[4])))
    events=defaultdict(lambda:[[],[]])
    for t,p in paths.items():
        p.sort()
        for j,(_,left) in enumerate(p[:-1]):
            for i,b,e,right in support.get((*info[t],left),[]):
                if p[j+1][0]==right:events[i][0].append(t)
                if j+2<len(p) and p[j+1]==(b,e) and p[j+2][0]==right:events[i][1].append(t)
    ready=[]
    for i,r in enumerate(ref):
        neg,pos=events[i]
        gs={coding_tx[t]for t in neg+pos}
        reason=('multiple_flanks' if ','in r['total_SJs'] else
                'neither_path' if not gs else 'multiple_genes' if len(gs)>1 else
                'no_direct_skip' if not neg else 'no_exact_insert' if not pos else 'usable')
        rows.append([r['ME'],r['ME_cluster.name'],r['F.change_dir'],reason,','.join(sorted(gs)),','.join(sorted(pos)),','.join(sorted(neg)) or 'NA'])
        if reason=='usable':ready.append((r,next(iter(gs)),sorted(pos),sorted(neg)))
    save('micro_mapping.tsv','event cluster F_direction status gene positive negative',rows)
    return ready,coding_tx
def run(root,cache):
    s1=cache/'13059_2020_2246_MOESM2_ESM.tsv';s6=cache/'13059_2020_2246_MOESM6_ESM.tsv'
    ref=read(s1)
    assert ref[203]['ME']=='chr11_+_101049458_101049476'
    assert ref[203]['micro_exon_seq_found']=='CCTACCGAGGACGAAGTG'
    save('micro_inputs.tsv','file sha256',[(f.name,digest(f)) for f in [s1,s6]])
    out=[]
    for r in read(s6):
        if r['Gene'].split('.')[0]=='ENSMUSG00000019302' and r['Node'] in ['34','35','36']:
            out.append([r[k]for k in 'Node Coord Type Psi_A.mean Psi_B.mean DeltaPsi.mean N.detected.reps is.diff'.split()])
    save('micro_visual.tsv','node coord type GABA glut delta resamples called',out)
    pairs,tx=match(root,ref)
    res=[];checks=[];conds=[]
    for acc,groups in [('GSE158681',['Syn_H','Nestin_H','global_H']),('GSE158682',['Syn_C'])]:
        m,names=table(root,acc,tx)
        for site in groups:
            samples=[r['sample'] for r in read('a1_tpm.tsv') if r['group']==site and r['category']=='total']
            c=[names.index(n) for n in samples if 'Ctrl' in n or n.startswith('WT')]
            k=[names.index(n) for n in samples if 'KO' in n]
            data=[]
            for r,g,pos,neg in pairs:
                if set(pos+neg)-m[g].keys():
                    conds.append([site,r['ME'],'missing_TPM']);continue
                a,b=[sum(m[g][t][1] for t in s) for s in [pos,neg]]
                if min((a+b)[c+k])<=0:
                    conds.append([site,r['ME'],'undefined_share']);continue
                q=np.divide(a,a+b,where=(a+b)>0,out=np.full_like(a,np.nan))
                f,h,_,_,_,lo,hi=omit(q,(c,k))
                avg=(a+b)[c].mean();mn=min((a+b)[c+k])
                conds.append([site,r['ME'],'measurable'])
                data.append((g,r['ME'],r['ME_cluster.name'],r['F.change_dir'],avg,mn,f,h,h-f,lo,hi))
            res.extend([[site,*v]for v in data])
            target,=[v for v in data if v[1]==ref[203]['ME']]
            for name,test in [('N1',lambda v:v[2]=='N1'),('forebrain_up',lambda v:v[3]=='1'),
                              ('other',lambda v:v[3]!='1' and v[2]!='N1'),('all',lambda v:True)]:
                for floor in [0,5]:
                    use=[v for v in data if v[0]!='Atp6v0a1' and v[5]>=floor and test(v)]
                    if not use:continue
                    for mode in ('all','local'):
                        def dist(v):
                            return np.hypot((v[6]-target[6])/.1,np.log2(v[4]/target[4]) if mode=='local' else 0.)
                        rows={}
                        for v in sorted(use,key=dist):rows.setdefault(v[0],v)
                        a=list(rows.values())[:20 if mode=='local' else None]
                        x=np.array([v[8] for v in a])
                        checks.append([site,name,floor,mode,len(a),target[8],np.median(x),sum(x<0),sum(x<=target[8]),
                          np.median([v[6]for v in a]),np.median([v[4]for v in a]),max(map(dist,a))])
    save('micro_status.tsv','site event status',conds)
    save('micro_sites.tsv','site gene event cluster F_direction ctrl_TPM min_TPM ctrl loss delta drop_min drop_max',res)
    save('micro_controls.tsv','site cluster min_TPM match genes target median negative lower_equal med_share med_TPM max_dist',checks)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
