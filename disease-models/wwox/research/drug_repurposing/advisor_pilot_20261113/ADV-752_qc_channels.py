#!/usr/bin/env python3
"""ADV-752: do acetylspermidine-mass channels behave as reported in the held MTBLS12344 positive-mode
raw files (mzXML, converted centroid scans)? Reads only local files; no fetch. Measures, changes nothing.
Run: python3 ADV-752_qc_channels.py [DIR_WITH_mzXML]   (default: the held l_leucine_loop_20261126/positive)"""
import re,base64,zlib,sys,glob,os,numpy as np
DIR=sys.argv[1] if len(sys.argv)>1 else '/home/desktop/legend-development/files/deepening_downloads/l_leucine_loop_20261126/positive/'
def scans(path):
    s=open(path,'rb').read().decode('latin-1'); out=[]
    for m in re.finditer(r'<scan (.*?)>\s*(?:<precursorMz.*?</precursorMz>\s*)?<peaks (.*?)>(.*?)</peaks>',s,re.S):
        a,pa,b=m.groups(); g=lambda k,t:re.search(k+r'="([^"]*)"',t).group(1)
        rt=float(g('retentionTime',a).strip('PTS')); raw=base64.b64decode(b.strip())
        if 'zlib' in pa: raw=zlib.decompress(raw)
        dt='>f4' if g('precision',pa)=='32' else '>f8'
        arr=np.frombuffer(raw,dtype=dt).reshape(-1,2) if len(raw) else np.zeros((0,2))
        out.append((rt,arr[:,0].astype(float),arr[:,1].astype(float)))
    return out
H=1.007276; AC=187.168462   # N-acetylspermidine C9H21N3O monoisotopic; N1- and N8- isomers share the mass
CH=[('AcSpd [M+H]+',AC+H),('AcSpd [M+Na]+',AC+22.989218),('AcSpd [M+2H]2+',(AC+2*H)/2),('AcSpd [M+H-NH3]+',AC+H-17.026549),
    ('REF Lys',147.1128),('REF betaine',118.0863),('REF Leu',132.1019),('REF Met',150.0584),('REF TMAB',146.1176)]
files=sorted(glob.glob(DIR+'*.mzXML'))
grp=lambda n:'pool' if n.startswith('pooled') else 'blank' if n.startswith('matrix') else 'KDExp'
data={}
for f in files:
    n=os.path.basename(f)[:-6]; sc=scans(f); rt=np.array([x[0] for x in sc]); E={}
    for ppm in (5,10):
        for k,m in CH:
            t=m*ppm*1e-6
            E[(k,ppm)]=np.array([x[2][(x[1]>=m-t)&(x[1]<=m+t)].max() if ((x[1]>=m-t)&(x[1]<=m+t)).any() else 0.0 for x in sc])
    data[n]=(rt,E)
pools=[n for n in data if grp(n)=='pool']; blanks=[n for n in data if grp(n)=='blank']; samp=[n for n in data if grp(n)=='KDExp']
print('SAMPLE GROUPS IN THE HELD RAW FOLDER (positive mode only):',{g:sum(grp(n)==g for n in data) for g in ('blank','pool','KDExp')},
      '| MAF header groups: Matrix_Blank 6, Pool 12, KDExp 20, OEExp 20, FRAG 2 (OEExp and FRAG raw files not held)')
def runlen(v,i):
    a=i
    while a>0 and v[a-1]>0: a-=1
    b=i
    while b<len(v)-1 and v[b+1]>0: b+=1
    return b-a+1
def adequate(k,ppm,tol,minscans,snr):
    ap={}
    for n in pools:
        rt,E=data[n]; v=E[(k,ppm)]; i=int(v.argmax()); ap[n]=(rt[i],v[i],runlen(v,i) if v[i]>0 else 0)
    best=(-1,None,None)
    for c in np.arange(60,1500,1.0):
        ok=[]
        for n in pools:
            r,h,L=ap[n]
            if abs(r-c)>tol or L<minscans: continue
            bl=0.0
            for b in blanks:
                rtb,Eb=data[b]; w=(rtb>=c-tol)&(rtb<=c+tol); bl=max(bl,Eb[(k,ppm)][w].max() if w.any() else 0)
            if h>=snr*max(bl,1.0): ok.append(n)
        if len(ok)>best[0]: best=(len(ok),c,ok)
    return best,ap
print('\nCRITERION (named): a pooled QC is ADEQUATE for a channel when, within +-TOL s of one common retention time, (1) its extracted-ion apex lies there, (2) the apex belongs to a run of >=MINSCANS consecutive scans with signal, and (3) apex >= SNR x the highest blank signal inside the same window. The common time is chosen to give the channel its BEST possible count ("at best"). Positive control: five standard-matched metabolites of the MAF (REF rows) must score 12/12 or the criterion is too strict.')
for ppm in (5,10):
  for tol in (5,15,30):
    for minscans,snr in ((5,3),(3,3),(1,1)):
        if (minscans,snr)!=(5,3) and not (ppm==5 and tol==15): continue
        print(f'\n--- ppm={ppm} tol=+-{tol}s minscans>={minscans} apex>={snr}x blank ---')
        for k,_ in CH:
            (n,c,ok),_ap=adequate(k,ppm,tol,minscans,snr)
            print(f'  {k:18s} adequate pooled QCs at best: {n:2d}/12' + (f'  (common RT {c:.0f}s)' if n>0 else ''))
print('\n--- per-pool apex of AcSpd [M+H]+ (5 ppm): RT s, apex intensity, run length (scans with signal around the apex), blank max in file ---')
bmax=max(data[b][1][('AcSpd [M+H]+',5)].max() for b in blanks)
for n in pools:
    rt,E=data[n]; v=E[('AcSpd [M+H]+',5)]; i=int(v.argmax()); print(f'  {n:12s} {rt[i]:7.1f}  {v[i]:.2e}  run={runlen(v,i)}  nonzero scans in file={(v>0).sum()}')
print(f'  highest blank apex (any time, 6 blanks): {bmax:.2e}')
print('\n--- KDExp sample files (20) for the same primary channel: apex RT spread, scans with signal (no group comparison made) ---')
a=[(data[n][0][int(data[n][1][("AcSpd [M+H]+",5)].argmax())]) for n in samp]; print('  apex RT min/median/max',round(min(a),1),round(float(np.median(a)),1),round(max(a),1))
print('  files where the channel has any signal:',sum((data[n][1][('AcSpd [M+H]+',5)]>0).any() for n in samp),'of',len(samp))
print('\n--- mass accuracy of the references in pools (ppm of apex scan, 10-ppm extraction) ---')
for k,m in CH[4:]:
    errs=[]
    for n in pools:
        sc=scans(DIR+n+'.mzXML'); rt,E=data[n]; i=int(E[(k,10)].argmax()); mm,ii=sc[i][1],sc[i][2]; j=np.argmin(abs(mm-m)); errs.append((mm[j]-m)/m*1e6)
    print(f'  {k:12s} median {np.median(errs):+.1f} ppm, range {min(errs):+.1f} to {max(errs):+.1f}')

print('\n--- APEX POSITION ONLY (no shape, no blank condition): pooled QCs whose apex lies within +-TOL s of the best common time, AcSpd [M+H]+ and the reference Lys, 5 ppm ---')
for k in ('AcSpd [M+H]+','REF Lys'):
    ap=[data[n][0][int(data[n][1][(k,5)].argmax())] for n in pools]
    for tol in (5,15,30,45,60):
        best=max((sum(abs(a-c)<=tol for a in ap),c) for c in np.arange(60,1500,1.0))
        print(f'  {k:14s} tol=+-{tol:2d}s : {best[0]:2d}/12 (common RT {best[1]:.0f}s)')
