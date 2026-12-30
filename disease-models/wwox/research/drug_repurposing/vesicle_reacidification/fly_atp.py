"""Reconstruct plotted *pools*, not individual observations, in Lucas-Clarke 2026 S5B."""
import sys,io,zipfile,subprocess
from common import *
def points(p):
    z=zipfile.ZipFile(p)
    raw=zipfile.ZipFile(io.BytesIO(z.read('Supplementary_material.docx'))).read('word/media/image5.tiff')
    im=np.frombuffer(subprocess.run(['convert','tiff:-','-alpha','off','-depth','8','rgb:-'],input=raw,stdout=subprocess.PIPE,check=True).stdout,dtype=np.uint8).reshape((890,1379,3))[:,449:882,:]
    # Original pixels. Approximate marker centers. Check neighborhood against expected ink.
    groups=[[(138,130),(138,247),(131,263),(146,261)],[(204,217),(204,230),(204,266),(204,292)],[(307,239),(322,233),(315,256),(315,272)],[(381,63),(381,225),(373,239),(388,238)]]
    for j,g in enumerate(groups):
        for x,y in g:
            tile=im[y-3:y+4,x-3:x+4,:].astype(float)
            assert ((tile[:,:,1]<196)&((tile[:,:,0]-tile[:,:,1]>30)==bool(j%2))).sum()>=23
    return np.array(groups)[:,:,1].astype(float)
def effects(a):
    pooled=np.sum((a-a.mean(1)[:,None])**2)/12
    b,c,d,e=a.mean(1)
    return (c-b+e-d)**2/pooled,(c-b-e+d)**2/pooled
def fieller(a,b,mult):
    # Approximate conservative t bound using df=3. b is tested relative to a.
    root=np.roots([a.mean()**2-mult**2*a.var(ddof=1)/4,-2*a.mean()*b.mean(),b.mean()**2-mult**2*b.var(ddof=1)/4])
    if a.mean()**2<=mult**2*a.var(ddof=1)/4 or not np.isreal(root).all():return np.nan,np.nan
    return sorted(root)
if __name__=='__main__':
    s=Path(sys.argv[1])
    y=points(s)
    a=(357.5-y)*2.5/331.5
    main,inter=effects(a)
    print(main,inter)
    assert abs(main-.3376)<.04 and abs(inter-2.206)<.08
    save('s5_calibration.tsv','figure sha256 main_F reported_main_F interaction_F reported_interaction_F',[['S5B',digest(s),main,.3376,inter,2.206]])
    rows=[]
    for title,i in [('LacZ',0),('Abeta',2)]:
        b,c=a[i:i+2]
        f=c.mean()/b.mean()
        omit=[np.delete(c,j).mean()/b.mean() for j in range(4)]+[c.mean()/np.delete(b,j).mean() for j in range(4)]
        low=(c.mean()-2*2.5/331.5)/(b.mean()+2*2.5/331.5)
        high=(c.mean()+2*2.5/331.5)/(b.mean()-2*2.5/331.5)
        rows.append([title,4,4,b.mean(),c.mean(),f,low,high,min(omit),max(omit),*fieller(b,c,2.35336),*fieller(b,c,3.18245)])
    save('s5_approx.tsv','context n_reference_pools n_KD_pools reference KD fold pixel_low pixel_high omit_low omit_high conservative90_low conservative90_high conservative95_low conservative95_high',rows)
