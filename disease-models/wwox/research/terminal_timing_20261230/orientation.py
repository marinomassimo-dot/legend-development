"""Public paired-end check on selected libraries. No pooling of mates or groups of extremes."""
from pathlib import Path
from statistics import mean
import sys,hashlib
from links import read,save
from mates import selection
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def load_other(folder,d):
    assert digest(folder/'combined.tsv')==Path(__file__).with_name('second.sha256').read_text().split()[0]
    tags={x.split()[0] for x in (folder/'combined.tsv').read_text().splitlines()}
    data=[];meta=[]
    for m in read(d/'mapping.tsv'):
        if m['gsm'] not in selection(d):continue
        for order,z in enumerate(('first','second'),1):
            srr=m[z]
            p=folder/(srr+'.r2.counts')
            a=[x.split()for x in p.read_text().splitlines()]
            k,n,b,mixed=a[0]
            assert k=='TOTAL' and n==m['reads'+str(order)] and int(b)==101*int(n)
            dat={k:(int(r),int(h),int(t))for k,r,h,t in a[1:]if ':'in k}
            assert set(dat)==tags and len(dat)==sum(':' in x[0]for x in a[1:])
            assert all(0<=h<=r<=int(n) and 0<=t<=r for r,h,t in dat.values())
            key=[m['gsm'],m['label'],m['sex_label'],order,srr]
            meta.append([*key,n,b,mixed,digest(p)])
            for t in read(d/'panel.tsv'):
                data.append([*key,t['gene'],t['role'],*dat[t['label']]])
    assert len(meta)==4
    h='gsm label sex run_order srr '
    save(d/'other_qc.tsv',h+'reads bases conflict hash_counts',meta)
    save(d/'other_mate.tsv',h+'gene role n high plus',data)
def estimate(d,first_only=False):
    first=read(d/'observed.tsv')
    sel=selection(d)
    genes=sorted(set(t['gene']for t in first))
    groups={m['gsm']:m['label'] for m in read(d/'mapping.tsv')}
    splits={(r['gsm'],r['gene'],r['quality']):r for r in read(d/'split.tsv')}
    by=[];shifts=[];directions=[]
    for mate,records in [('R1',first)]+([]if first_only else [('R2',read(d/'other_mate.tsv'))]):
        ix={(t['gsm'],t['run_order'],t['gene'],t['role']):t for t in records}
        assert len(ix)==len(records)
        ids=sorted(set(r['gsm']for r in records))
        assert ids==sorted(groups if mate=='R1'else sel)
        for g in genes:
            ks=['enter','skip']+{'Atp2b2':['short_entry'],'Atp6v0a1':['alt_enter']}.get(g,[])
            ref=[t for t in records if t['gene']==g and t['role']in ks]
            n=sum(int(t['n'])for t in ref)
            plus=sum(int(t['plus'])for t in ref)
            directions.append([mate,g,n,plus,plus/n])
            for q in ['n','high','dominant']:
                def count(t):
                    if q=='dominant':
                        return int(t['plus']) if mate=='R2' else int(t['n'])-int(t['plus'])
                    return int(t[q])
                measures={}
                for u in ids:
                    v=[];shares=[]
                    for z in ('1','2'):
                        vals=[count(ix[u,z,g,r])for r in ks]
                        a,b=vals[0],sum(vals[1:])
                        if mate=='R1' and q!='dominant':
                            c=splits[u,g,q]
                            assert (a,b)==(int(c['inc_'+z]),int(c['alt_'+z]))
                        v.extend([a,b])
                        shares.append(100*a/(a+b))
                    measures[u]=shares
                    if u in sel:
                        by.append([mate,g,q,u,groups[u],*v,*shares,shares[1]-shares[0]])
                if mate=='R2':continue
                for flag in ['all','omit_F4']:
                    keep=[u for u in ids if flag=='all'or u!='GSM6636878']
                    def dif(j):
                        def avg(label):return mean(measures[u][j] for u in keep if groups[u]==label)
                        return avg('P47T')-avg('WT')
                    shifts.append([g,q,flag,len(keep),dif(0),dif(1),dif(1)-dif(0)])
    save(d/'orientation.tsv','gene quality labels n first_pp second_pp shift_pp',shifts)
    save(d/'strands.tsv','mate gene sites plus fraction',directions)
    save(d/'selected.tsv','mate gene quality gsm group inc_1 alt_1 inc_2 alt_2 first_pp second_pp diff_pp',by)
if __name__=='__main__':
    folder,d=map(Path,sys.argv[1:3])
    if len(sys.argv)>3 and sys.argv[3]=='first':estimate(d,True)
    else:
        load_other(folder,d)
        estimate(d)
