"""Look for paired annotations lacking even one shared local peptide. A flag, not proof of misannotation."""
from tools_vt import *
import numpy as np,json
from collections import defaultdict
from itertools import combinations
def run(cache):
    pairs=[];hits=[];limits=[]
    for sp in ('human','mouse'):
        raw=json.loads((cache/(sp+'_paths.json')).read_text())
        paths=defaultdict(list)
        for t,b in raw.items():
            p=b.get('pep','')
            if b['complete'] and p and p.startswith('M') and '*' not in p and '?' not in p:
                paths[b['g']].append(t)
        for gene,tr in paths.items():
            def aa(t):return raw[t]['pep']
            def km(t):return {aa(t)[j:j+12] for j in range(len(aa(t))-11)}
            for t,u in combinations(sorted(tr),2):
                if min(len(aa(t)),len(aa(u)))<120:continue
                if km(t).isdisjoint(km(u)):pairs.append([sp,gene,t,len(aa(t)),u,len(aa(u))])
        # Counts of 25-base markers at each edge, and their occurrence in all local transcript models.
        ids=load('cassettes.tsv','species entry exit skip')
        a=next(row for row in ids.values() if row['species']==sp and row['gene']=='TBC1D24' and int(row['bases'])==18)
        for label in ('entry','exit','skip'):
            mark=a[label]
            words=set()
            for t,r in raw.items():
                if r['g']!='TBC1D24':continue
                offset=0
                for (i,j),(k,l) in zip(r['exon'],r['exon'][1:]):
                    offset+=j-i+1
                    h,v=(j,k) if r['strand']=='+' else (i,l)
                    if mark.endswith(':'+str(h)+':'+str(v)):
                        words.update(r['seq'][offset-n:offset+25-n]for n in range(8,18))
            assert len(words)==10
            for t,r in raw.items():
                if r['g']!='TBC1D24':continue
                m=sum(k in r['seq'] for k in words)
                if m:hits.append([sp,label,t,r['biotype'],m,int(r['complete']),len(r['pep'])])
    for s in tsv('cassette_effects.tsv'):
        if s['gene']!='TBC1D24':continue
        d=float(s['shift']);site=s['site']
        a=next(r for r in tsv('netrin.tsv')if r['site']==site and r['component']=='long')
        b=next(r for r in tsv('netrin.tsv')if r['site']==site and r['component']=='coding_pair')
        delta=float(a['ko_TPM'])-float(a['ctrl_TPM'])
        limits.append([site,d,d/2,delta,delta/(float(b['ctrl_TPM'])+float(b['ko_TPM']))])
    write('annotation_flags','species gene first residues second other_residues',pairs)
    write('local_markers','species edge transcript type markers complete residues',hits)
    write('assignment_margin','site long_share_shift per_arm_shift long_diff_TPM per_arm_transfer_fraction',limits)
if __name__=='__main__':run(Path(sys.argv[1]))
