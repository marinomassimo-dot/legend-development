"""Existing public six-run aggregation, reference-compatible junctions only."""
from ordinals import save,rows,st
from partners import coding
from pathlib import Path
import sys
def run(folder,iso):
    ann=coding(iso/'Homo_sapiens.GRCh38.113.gtf.gz','ADK')
    bases=['74151343','74176886']
    keys=['ADK:10:'+k+':74200764:+'for k in bases]
    v=[];y=[]
    for i,k in enumerate(bases):
        for t,r in ann.items():
            if k+',74200764-'in r['coding_path']:y.append([keys[i],t,r['cds_nt']])
    save('kinase_human_models.tsv','join transcript cds_nt',y)
    ref=list(rows(Path(__file__).resolve().parents[1]/'evoked_recovery_20261229/junction_genes.tsv'))
    for i,label in enumerate(['exact','Q20'],1):
        m,=[r for r in ref if r['gene']=='ADK'and r['panel']=='accepted'and r['quality']==label]
        vals=[]
        for r in rows('iso_libraries.tsv'):
            d={z[0]:int(z[i]) for z in (line.split() for line in (folder/(r['run']+'.accepted.counts')).read_text().splitlines())}
            assert int(m[r['alias']])==d['ADK']
            p,q=[next(d[t]for t in d if t.startswith(k)) for k in keys]
            vals.append((p,q));v.append([label,r['alias'],d['ADK'],p,q])
        def calc(j):
            a=[s/l if l else None for k,(l,s)in enumerate(vals)if k!=j and k<2]
            b=[s/l if l else None for k,(l,s)in enumerate(vals)if k!=j and k>=2]
            if None in a+b:return 'NA'
            return st.geometric_mean(b)/st.geometric_mean(a)
        for k,r in enumerate(v[-6:]):r.extend([calc(-1),calc(k)])
    save('kinase_human.tsv','quality library total L_join S_join S_L_fold omitting_this',v)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
