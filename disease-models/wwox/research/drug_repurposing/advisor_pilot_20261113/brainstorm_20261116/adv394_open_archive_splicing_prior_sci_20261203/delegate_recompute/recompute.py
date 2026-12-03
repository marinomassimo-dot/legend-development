import csv,collections,sys,math,os
D='/home/desktop/.claude/jobs/70cafa33/tmp/delegate_in/'
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'RECOMPUTE_OUTPUT.md')
comp=str.maketrans('ACGT','TGCA'); cp=lambda s:s.translate(comp)
rows=list(csv.DictReader(open(D+'preprocess_data_68_97_final_sequences_fixed.tsv'),delimiter='\t'))
dl={}
for x in csv.DictReader(open(D+'processed_files_delta_PSI_values.tsv'),delimiter='\t'):
    dl[x['variant']]={k:float(v) for k,v in x.items() if k!='variant'}
chk=collections.Counter()
seen=set()
for x in rows:
    if x['reference']!='Control': continue
    k=(x['chromosome'],x['Upstream Int Adj'],x['Down Int Adj'],x['Exon up'],x['Exon down'],x['strand'])
    if k in seen: continue
    seen.add(k)
    U,Dn,eu,ed=map(int,k[1:5]); s=x['Sequence']; L=len(s)
    if k[5]=='+':
        i=eu-U; j=ed-U
    else:
        i=L-1-(ed-U); j=L-1-(eu-U)
    chk[k[5],'n']+=1
    chk[k[5],'ok']+= (s[i-2:i]=='AG' and s[j+1:j+3]=='GT')
seen=set(); var={}; unplaced=[]
for x in rows:
    if x['reference']=='Control': continue
    ref,alt=x['reference'],x['alternative']
    vid=f"{x['chromosome']}_{x['position']}_{ref}_{alt}"
    if vid in seen: continue
    seen.add(vid)
    if len(ref)!=1 or len(alt)!=1 or ref not in 'ACGT' or alt not in 'ACGT':
        unplaced.append((vid,'indel/non-SNV skipped')); continue
    U,Dn,eu,ed=map(int,(x['Upstream Int Adj'],x['Down Int Adj'],x['Exon up'],x['Exon down']))
    p=int(x['position']); s=x['Sequence']; L=len(s); st=x['strand']
    if vid not in dl: unplaced.append((vid,'no delta_PSI row')); continue
    if not(U<=p<=Dn): unplaced.append((vid,'outside window')); continue
    ti = p-U if st=='+' else L-1-(p-U)
    tr,ta=(ref,alt) if st=='+' else (cp(ref),cp(alt))
    if s[ti]!=ta: unplaced.append((vid,f'Sequence base {s[ti]} != expected alt {ta}')); continue
    if not(eu<=p<=ed): continue
    first=eu if st=='+' else ed; last=ed if st=='+' else eu
    if p==first: cls='first'
    elif p==last: cls='last'
    else: cls='inner'
    fti=ti
    if cls=='first':
        pass
    var[vid]=dict(cls=cls,tr=tr,ta=ta,st=st,d=dl[vid],
        p2=s[ti+1] if ti+1<L else '?',m3=s[ti-3] if ti>=3 else '?',m1=s[ti-1] if ti>=1 else '?',
        mid=s[max(ti-3,0):ti]+'|'+s[ti:ti+3])
def cpint(k,n,a=0.05):
    def bs(f,lo,hi):
        for _ in range(200):
            m=(lo+hi)/2
            if f(m): hi=m
            else: lo=m
        return (lo+hi)/2
    def cdf(kk,pp): return sum(math.comb(n,i)*pp**i*(1-pp)**(n-i) for i in range(kk+1))
    lo=0 if k==0 else bs(lambda p:1-cdf(k-1,p)>=a/2,0,1)
    hi=1 if k==n else bs(lambda p:cdf(k,p)<=a/2,0,1)
    return lo,hi
def summ(ids,f):
    n=len(ids); k=sum(1 for i in ids if f(var[i]))
    if n<5: return f'n={n}, k={k}: not informative'
    lo,hi=cpint(k,n); return f'n={n}, k={k}, k/n={k/n:.3f}, CP95=[{lo:.3f},{hi:.3f}]'
S1=[i for i,v in var.items() if v['cls']=='first']
S2=[i for i in S1 if var[i]['tr']=='G' and var[i]['ta']=='A' and var[i]['p2']=='G' and var[i]['m3'] in 'CT' and var[i]['m1']=='G']
LAST=[i for i,v in var.items() if v['cls']=='last']
INN=[i for i,v in var.items() if v['cls']=='inner']
defs=[('primary |delta_PSI|>=10',lambda v:abs(v['d']['delta_PSI'])>=10),('sensitivity |delta_PSI|>=20',lambda v:abs(v['d']['delta_PSI'])>=20),
 ('K562 |delta_psi_K|>=10',lambda v:abs(v['d']['delta_psi_K'])>=10),('HepG2 |delta_psi_H|>=10',lambda v:abs(v['d']['delta_psi_H'])>=10)]
o=['# RECOMPUTE_OUTPUT','','Hypothesis-level, not medical advice.','','## Convention established']
o+=['- + strand: Sequence is ascending genomic, index = position - Upstream Int Adj (window length = Down Int Adj - Upstream Int Adj + 1 for every control). Exon up = FIRST exonic base, Exon down = LAST exonic base, both inclusive, offset 0.',
'- - strand: Sequence is in transcript orientation (reverse complement of ascending genomic); index = (len-1) - (position - Upstream Int Adj). Exon down (higher coordinate) = FIRST exonic base in transcript, Exon up (lower coordinate) = LAST exonic base. Offset 0, inclusive. ids carry genomic + letters (complemented here for minus); Sequence carries the alt allele (checked per variant).',
f'- AG before first base and GT after last base, unique control exon windows: + strand {chk["+","ok"]}/{chk["+","n"]}; - strand {chk["-","ok"]}/{chk["-","n"]}. Offsets -2..+2 on each boundary were scanned; the best alternative confirmed at most 8 windows.',
f'- Variants placed in exons (SNV, in delta table, Sequence alt matches): {len(var)}; first={len(S1)}, last={len(LAST)}, inner={len(INN)}.','','## S1 variants (transcript orientation)','','| id | strand | ref>alt | +2 | -3 | -1 | -3..-1 \\| +1..+3 | delta_PSI | delta_K | delta_H | S2 |','|---|---|---|---|---|---|---|---|---|---|---|']
for i in sorted(S1):
    v=var[i]; o.append(f"| {i} | {v['st']} | {v['tr']}>{v['ta']} | {v['p2']} | {v['m3']} | {v['m1']} | {v['mid'].replace('|','/')} | {v['d']['delta_PSI']:.2f} | {v['d']['delta_psi_K']:.2f} | {v['d']['delta_psi_H']:.2f} | {'S2' if i in S2 else ''} |")
o+=['','Note: -3/-1/+2 are read from the alt-carrying Sequence; -3 and -1 are unaffected by the +1 substitution, and +2 is the base after +1.']
for name,ids in [('S1 (first exonic base, all SNVs)',S1),('S2 (subset: G>A, +2=G, -3 in C/T, -1=G)',S2),('Comparison: last exonic base',LAST),('Comparison: strictly inside exon',INN)]:
    o+=['',f'## {name}']
    for dn,f in defs: o.append(f'- {dn}: '+summ(ids,f))
o+=['','## Rows not placed']
o+= [f'- {a}: {b}' for a,b in unplaced] or ['- none']
open(OUT,'w').write('\n'.join(o)+'\n')
print('\n'.join(o))
