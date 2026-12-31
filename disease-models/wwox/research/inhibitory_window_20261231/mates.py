"""Reconcile aggregate end-specific read counts for two acquisitions. No pooling of mates."""
import csv,sys,hashlib
from pathlib import Path
from statistics import mean
from collections import defaultdict
from bulk import save
here=Path(__file__).parent
old=here.parent/'terminal_timing_20261230'
def read(p):
    with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
def harvest(folder,out,tag):
    r2=tag in ('r2','ctxr2')
    assert tag in ('r2','ctx','ctxr2')
    file=folder/'combined.tsv'
    assert hashlib.sha256(file.read_bytes()).hexdigest()==(old/'second.sha256').read_text().split()[0]
    known={r['srr']:r['hash_counts']for r in read(old/'other_qc.tsv')} if tag=='r2' else {}
    tags={x.split()[0]for x in file.read_text().splitlines()}
    sites=read(old/'panel.tsv')
    keyfile=old/'mapping.tsv' if tag=='r2' else here/'ctxmap.tsv'
    groups=read(keyfile)
    assert len(groups)==len({r['gsm']for r in groups})==10
    meta=[];data=[];shared=[]
    for n in (1,2):
        for v in groups:
            run=v['first'if n==1 else 'second']
            f=folder/(run+('.r2.counts'if r2 else '.counts'))
            digest=hashlib.sha256(f.read_bytes()).hexdigest()
            if run in known:assert digest==known[run]
            a=[l.split() for l in f.read_text().splitlines()]
            k,reads,bases,mixed=a[0]
            assert k=='TOTAL' and int(bases)==101*int(reads) and reads==v['reads'+str(n)]
            m={k:tuple(int(x)if x!='NA'else None for x in (count,high,plus))for k,count,high,plus in a[1:]}
            assert len(m)==len(a)-1 and {t for t in m if ':'in t}==tags
            assert all(0<=q<=t<=int(reads)and (z is None or 0<=z<=t)for t,q,z in m.values())
            key=[v['gsm'],v['label'],v['sex_label'],n,run]
            qc=[j for x in ('WT','P47T')for j in m['Wwox:QC47:'+x][:2]]
            meta.append([*key,reads,bases,mixed,*qc,digest])
            for t in sites:
                assert t['passed']==t['designed']
                data.append([*key,t['gene'],t['role'],*m[t['label']]])
            for length in (55,58):
                data.append([*key,'Atp2b2','exit'+str(length),*m['Atp2b2:6:113748848:'+str(113751691-length)+':-']])
            for g in sorted(set(k.split(':')[0] for k in tags)-{'Wwox','Atp2b2'}):
                shared.append([*key,g,sum(k.startswith(g+':') for k in tags),*m.get(g,(0,0,None))[:2]])
    assert len({r[4]for r in meta})==20
    header='gsm label sex run_order srr '
    save(out/(tag+'qc.tsv'),header+'reads bases conflict WT WT_high mutant mutant_high hash_counts',meta)
    save(out/(tag+'sites.tsv'),header+'gene role n high plus',data)
    save(out/(tag+'genes.tsv'),header+'gene sites n high',shared)
def test(meta,obs,out,tag):
    m={r['srr']:r for r in read(meta)}
    a=defaultdict(dict)
    for r in read(obs):
        a[r['srr'],r['gene']][r['role']]=r
    gs=sorted({g for s,g in a})
    result=[];obsrows=[]
    for q in ['n','high']:
        for g in gs:
            subsets={'all':[], 'flag_out':['F4'], 'outside':['M2','M6'],'both_out':['M2','M6','F4']}
            for sub,remove in subsets.items():
                samples={}
                for s,v in m.items():
                    r={k:int(t[q]) for k,t in a[s,g].items()}
                    E=r['enter'];B=r['skip']+r.get('alt_enter',0)+r.get('short_entry',0)
                    L=r['leave']
                    R=r['alt_leave']if g=='Snap25' else r['skip']+r.get('alt_leave',0)
                    b=1 if not tag.startswith('ctx')else 11 # offset 1 for 6874, 11 for 6884
                    j=int(v['gsm'][-2:])-73-b
                    label=['M3','M2','M1','F5','F4','M7','M6','F9','F8','F10'][j]
                    assert label[0]==v['sex'] and (v['label']=='WT')==(j<5)
                    if label in remove:continue
                    rpm=int(v['reads'])/1e6
                    x=[100*E/(E+B),100*L/(L+R),E/rpm,B/rpm,L/rpm,R/rpm,E+B,L+R]
                    samples[j,int(v['run_order'])]=x
                    if sub=='all':obsrows.append([q,g,v['gsm'],v['label'],s,E,B,L,R,*[round(u,5)for u in x[:2]]])
                ids=sorted({j for j,i in samples})
                for k,measure in enumerate(['entry','exit','E_rpm','B_rpm','L_rpm','R_rpm','entry_depth','exit_depth']):
                    value=lambda j,i:samples[j,i][k]
                    for i in [1,2,0]:
                        vals={j:(value(j,i) if i else value(j,2)-value(j,1))for j in ids}
                        def delta(skip=None,sex=None):
                            x=[[vals[j]for j in ids if (j>=5)==mut and j!=skip and (sex is None or (j in (0,1,2,5,6))==sex)]for mut in [False,True]]
                            return mean(x[1])-mean(x[0]) if all(x) else None
                        om=[delta(j) for j in ids]
                        z=[mean(vals[j]for j in ids if j<5),mean(vals[j]for j in ids if j>=5),delta(),min(om),max(om),delta(sex=True),delta(sex=False)]
                        result.append([q,g,sub,measure,i,len(ids),*[round(y,6)if y is not None else '-'for y in z]])
    save(out/(tag+'delta.tsv'),'quality gene subset metric order n WT P47T gap omit_low omit_high male_gap female_gap',result)
    save(out/(tag+'pairs.tsv'),'quality gene gsm group srr E B L R entry exit',obsrows)
if __name__=='__main__':
    folder,out,tag=Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3]
    harvest(folder,out,tag)
    test(out/(tag+'qc.tsv'),out/(tag+'sites.tsv'),out,tag)
    if tag=='r2':test(old/'qc.tsv',old/'observed.tsv',out,'r1')
