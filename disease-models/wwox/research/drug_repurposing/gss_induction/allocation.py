"""Recompute Gss model boundaries. Inputs are public, untreated TPM estimates."""
from pathlib import Path
import csv, sys, gzip, re, statistics, hashlib
from collections import defaultdict
out = Path(__file__).resolve().parent
def table(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter='\t'))
def save(file,header,rows):
    with (out/file).open('w') as f:
        w=csv.writer(f, delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
gtf=Path(sys.argv[1])/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'
ex=defaultdict(list)
with gzip.open(gtf,'rt') as f:
    for l in f:
        if '\texon\t' not in l or 'gene_name "Gss";' not in l: continue
        a=dict(re.findall(r'(\w+) "([^"]+)"',l))
        c=l.split('\t')
        assert c[6]=='-'
        ex[a['transcript_name']].append(tuple(map(int,c[3:5])))
long,short='Gss-201','Gss-203'
event=sorted(ex[long],reverse=True)[1]
with_exon=[x for x in sorted(ex) if event in ex[x]]
assert len(ex)==9 and with_exon==[long,'Gss-206','Gss-207','Gss-209']
def read(p):
    rows=table(p)
    assert set(ex)==set(rows[0])-{'GSE','group','sample','arm'}
    return rows
src=out.parent/'neuronal_gss/product_samples.tsv'
rows=read(src)
save('bridge_inputs.tsv','input sha256',[(p.name,hashlib.sha256(p.read_bytes()).hexdigest()) for p in (src,gtf)])
res=[]; omissions=[]
for group in dict.fromkeys(r['group'] for r in rows):
    rr=[r for r in rows if r['group']==group]
    for omit in [None]+rr:
        sets=[[r for r in rr if r!=omit and r['arm']==a] for a in ('control','loss')]
        def means(cols):
            return [statistics.mean(sum(float(r[x]) for x in cols) for r in s) for s in sets]
        a,b=means([long])
        c,d=means([long,short])
        e,f=means(with_exon)
        g,h=means(sorted(ex))
        assert min(a,c,d,e,g)>0
        # Contributions from abundance and allocation. No interpolation of zero calls.
        q=(b/a)/(d/c)
        assert abs(q*d/c-b/a)<1e-10
        omissions.append([group, omit['sample'] if omit else 'none',b/a,d/c,q,f/e,h/g])
        if omit is not None:continue
        res.append([group,*map(len,sets),a,b,c,d,a/c,b/d,b/a,d/c,q,f/e,h/g,
                    (a/b if b else 'undefined'),a/d, max(0,(a-b)/(d-b)) if d>b else 'undefined'])
save('recovery.tsv','contrast n_ctrl n_loss long_ctrl long_loss pair_ctrl pair_loss share_ctrl share_loss long_ratio pair_ratio long_after_pair_reset exon_pool_ratio all_ratio fold_long_needed share_needed_no_induction fraction_short_to_move_no_induction',res)
save('omissions.tsv','contrast omitted long_ratio pair_ratio long_after_pair_reset exon_pool_ratio all_ratio',omissions)
save('exon.tsv','label start_1based end_1based includes_exon',[[k,*event,int(k in with_exon)] for k in sorted(ex)])
for g in (r[0] for r in res):
    print(g,[(round(min(x[i] for x in omissions if x[0]==g),4),round(max(x[i] for x in omissions if x[0]==g),4)) for i in [2,3,4,5]])
# Alternative mechanism: only the added transcripts have the control's long share.
sensitivity=[]
for group,omit,*_ in omissions:
    data=[r for r in rows if r['group']==group and r['sample']!=omit]
    def mean(arm,cols):
        return statistics.mean(sum(float(r[x]) for x in cols) for r in data if r['arm']==arm)
    a,b=[mean(arm,[long]) for arm in ['control','loss']]
    c,d=[mean(arm,[long,short]) for arm in ['control','loss']]
    assert c>d
    sensitivity.append([group,omit,(b+(c-d)*a/c)/a,(a-b)/(c-d), (b+(c-d))/a])
save('addition.tsv','contrast omitted normalized_long_if_new_share_control required_share_in_increment normalized_if_all_new_long',sensitivity)
