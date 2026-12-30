"""Exploratory V0B and Dnm2 tests. See extension.md. Replay after coat.py."""
from compare_guides import genes,np,Path,score,writer,load,metrics,sv,pump,retrieve
import sys,hashlib
import inputs,redistribute
from paired import source_means
d=Path(sys.argv[1])
extra='Sh3gl1 Sh3gl3 Dnajc6 Gak Hspa8 Itsn1 Syt2 Syt7 Ston2 Amph Dnm3 Dnm2 Clta Cltb Snap91 Atp6v0b Atp6v0d1 Atp6v1e1 Atp6v1h Atp6v0a2'.split()
genes.extend(extra)
inputs.o.targets[:]=genes
data=load(d)
hashes=Path(__file__).with_name('extension.sha256')
got=''.join(hashlib.sha256((d/(g+'.bin')).read_bytes()).hexdigest()+'  '+g+'.bin\n' for g in extra)
if hashes.exists():assert got==hashes.read_text()
else:hashes.write_text(got)
w=writer('guides_v0','region bands wt feature weight mice litters raw_W W N S ratio over_N over_S omit_low omit_high')
for region in ['CTX_PV','CTX_GABA','HIP_GABA','CTX_Glut','HIP_Glut']:
    for b in [3,5,10]:
        sub=data[-1][region]
        x=source_means(data,sub,b,genes)
        raw,_=source_means(data,sub,b,genes,True)
        lit=np.array([v[0] for v in x.values()])
        size=np.array([v[1] for v in x.values()])
        mat=np.stack([v[2] for v in x.values()])
        for mode,wt in [('litter',1/np.bincount(lit)[lit]),('size',size)]:
            v=np.stack([np.average(mat,axis=0,weights=wt*(lit!=j)) for j in [-1,*np.unique(lit)]])
            a=metrics(v)
            with np.errstate(divide='ignore',invalid='ignore'):
                a['V0']=(a['Atp6v0a1']*a['Atp6v0b']*a['Atp6v0d1'])**(1/3)
                a['V0minusB']=(a['Atp6v0a1']*a['Atp6v0d1'])**0.5
                a['V1']=(a['Atp6v1a']*a['Atp6v1b2']*a['Atp6v1h'])**(1/3)
                for num in ['V0','V0minusB','Atp6v0b','Atp6v0a1','Dnm2']:
                    for den in ['V1','Atp6v1a','vesicle','Dnm1']:a[num+'/'+den]=a[num]/a[den]
            for g,r in a.items():
                if not np.all(np.isfinite(r)) or np.any(r[:,1:].mean(-1)<=0) or np.any(r[0,1:]<=0):continue
                s=score(r)
                w([region,b,mode,g,round(size.sum()),len(size),len(np.unique(lit)),raw[0,genes.index(g)] if g in genes else '-',*np.round([*r[0],s[0],*list(r[0,0]/r[0,1:]),s[1:].min(),s[1:].max()],6)])
# Minima include the 10 core features and 20 extension features.
redistribute.obs=writer('extended_detection','region weight mice litters feature relative detect_ratio positive_ratio W_detection N_detection S_detection W_sum N_sum S_sum W_cells N_cells S_cells')
redistribute.perm=writer('extended_reassignment','region draws weight feature ratio le ge any30_le q025 median q975')
# Expand the family for selection sensitivity without changing earlier output.
redistribute.pump=pump+extra
rank=writer('rank_check','gene mode calibration_draws threshold held_at_or_below any30_at_or_below any30_below')
redistribute.contrasts(data,'CTX_PV',rank)
