"""Public NeMO. GTF BED INFO OUT. The two streams can differ. Never impute cell names from other alignments."""
from chains386 import *
from lineage import compact
def coords(z):
    a=[]
    for row in z.strip('%;').split(';%;'):
        w=row.split('_')
        if len(w)!=4:continue
        if w[0]!='chr8'or w[3]!='-':continue
        a.append((int(w[1])-1,int(w[2])))
    return sorted(a)
def go(gtf,c,w,out):
    b=annotation(gtf)['ENSMUST00000177517']
    lx,rx=b[2][1],b[4][0]
    def path(seq):
        j=junctions(seq)
        if (lx,rx)in j:return 'skip'
        if (lx,71633438)in j and (71633495,rx)in j:return 'include'
        return 'other'
    rows=[];audit=[];counts=[];lens=[]
    known={row[0]:row[1:3]+[row[4]] for row in [s.split('\t') for s in (Path(__file__).resolve().parents[1]/'terminal_timing_20261230/allinfo.tsv').read_text().splitlines()[1:]]}
    assert set(known)==set(bw.files[:7])
    for label in bw.files[:7]:
        h=w/(label+'.audit')
        if not h.exists():continue
        info=h.read_text().strip().split()
        raw=gzip.open(w/(label+'.tsv.gz'),'rb').read()
        assert info[0]==label and hashlib.sha256(raw).hexdigest()==info[-1]
        assert known[label]==info[1:3]+[info[4]]
        assert int(info[3])==len(raw.splitlines())
        bed={name:path(blocks)for blocks,name in reads(c,label,'Unc13a',[])}
        units=defaultdict(set);metadata={};hist=Counter()
        for line in raw.decode().splitlines():
            read,name,types,barcode,umi,z,tss,pa,exons=line.split('\t')
            if name.split('.')[0][-5:]!='34799':continue
            age,m,region,prop,typ,sub=types.split('::')
            assert label==age+'_SC_'+m+'_HIPP'and region=='Hippocampus'
            assert metadata.setdefault(barcode,typ)==typ
            seq=coords(exons)
            if not seq:continue
            tag=path(seq)
            j=coords(z)
            hist['all']+=1
            if j!=junctions(seq):hist['unequal']+=1
            if read in bed:hist['linked']+=1
            if bed.get(read)==tag:hist['agreement']+=1
            if seq[0][0]<rx:hist['reach']+=1
            if tag=='other':continue
            hist[tag]+=1
            if bed.get(read)==tag:hist[tag+"_linked"]+=1
            if abs(seq[0][0]-71630562)<=10:hist[tag+"_end"]+=1
            if pa!='NoPolyA':hist[tag+'_pa']+=1
            if tss!='NoTSS':hist[tag+'_tss']+=1
            if len(barcode)!=16 or len(umi)!=12 or set(barcode+umi)-set('ACGT'):
                hist['bad']+=1;continue
            units[barcode,umi].add(tag)
        for tag in ('include','skip'):
            a=defaultdict(set)
            for (bc,u),paths in units.items():
                if paths=={tag}:a[bc].add(u)
            n=sum(len(v)for v in a.values())
            counts.append([label,tag,sum(z==tag for z in bed.values()),hist[tag],hist[tag+'_pa'],hist[tag+'_tss'],n,sum(compact(v)for v in a.values()),len(a),hist[tag+'_linked'],hist[tag+'_end']])
            for t in sorted(set(metadata.values())):
                sel=[v for bc,v in a.items()if metadata[bc]==t]
                rows.append([label,tag,t,sum(len(v)for v in sel),len(sel)])
        audit.append([*info,*[hist[k]for k in ('all','unequal','linked','agreement','reach','bad')],sum(len(v)>1 for v in units.values())])
    if len(audit)<7 and 'partial'not in sys.argv:raise ValueError('incomplete')
    dump(out/'bars387.tsv','sample path BED info polyA TSS exact compact cells shared_mode near_end',counts)
    dump(out/'label387.tsv','sample path class exact cells',rows)
    dump(out/'input387.tsv','sample member_bytes all_rows focus_rows gz_sha256 text_sha256 assigned unequal shared concordant reaches bad ambiguous',audit)
if __name__=='__main__':go(*map(Path,sys.argv[1:5]))
