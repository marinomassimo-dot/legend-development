"""Reconcile re-used single-end runs, a new genome-screened panel and old diagnostic sites."""
from pathlib import Path
import collections,sys,hashlib
from choices import rows,out
from ordinals import save
from isopanel import panel
keys='C1 C2 K1 K2 K3 K4'.split()
def table(d):
    m=sorted(rows(out.parent/'evoked_recovery_20261229'/'PRJNA657175.tsv'),key=lambda x:x['run_accession'])
    words=collections.Counter(t.split()[0] for t in (d/'accepted.tsv').read_text().splitlines())
    genes={a.split(':')[0] for a in words}
    by={};libs=[]
    assert len(m)==6 and genes<=set(panel)
    for i,r in enumerate(m):
        a=r['run_accession']
        assert a=='SRR1245354'+str(i) and ('KO/WWOX' in r['sample_title'])==(i>=2)
        assert r['library_layout']=='SINGLE'
        p=d/(a+'.accepted.counts')
        ls=p.read_text().splitlines()
        total,rc,bc,conflict=ls[0].split()
        assert total=='TOTAL' and rc==r['read_count'] and bc==r['base_count']
        libs.append([keys[i],a,int(rc),int(bc),int(conflict),hashlib.sha256(p.read_bytes()).hexdigest()])
        data={}
        for line in ls[1:]:
            label,x,y,z=line.split()
            assert label not in data and 0<=int(y)<=int(x)
            data[label]=(int(x),int(y),z if z=='NA' else int(z))
        assert set(words)<=set(data) and set(data)<=set(words)|genes
        for site in sorted(set(words)|genes):
            for j,name in enumerate(('exact','Q20','forward_word')):
                if site in genes and j==2:continue
                by.setdefault((site,name),[]).append(data.get(site,(0,0,'NA'))[j])
    save('iso_libraries.tsv','alias run reads bases mixed sha256_counts',libs)
    save('iso_sites.tsv','site kind words quality '+' '.join(keys),
         ([s,('union' if s in genes else 'window' if s.count(':')==1 else 'junction'),words[s] or 'NA',q,*v] for (s,q),v in by.items()))
    save('iso_eligibility.tsv','gene joins windows union_permitted',([g,sum(k.startswith(g+':') and k.count(':')>1 for k in words),sum(k.startswith(g+':') and k.count(':')==1 for k in words),int(g in genes and g!='ADORA1')] for g in panel))
    tests={'ADORA1_long':('ADORA1:1:203129182:203165261','ADORA1:1:203129182:203165056'),
           'SNAP25_distal_entry':('SNAP25:20:10284772:10293161','SNAP25:20:10284772:10292882'),
           'SNAP25_distal_exit':('SNAP25:20:10293278:10296925','SNAP25:20:10292999:10296925')}
    for r in rows('choices.tsv'):
        for prefix,site in zip(('selected','alternative'),tests[r['contrast']]):
            v,=[v for (s,q),v in by.items()if s.startswith(site+':')and q==r['quality']]
            assert v==[int(r[prefix+'_'+k]) for k in keys]
if __name__=='__main__':table(Path(sys.argv[1]))
