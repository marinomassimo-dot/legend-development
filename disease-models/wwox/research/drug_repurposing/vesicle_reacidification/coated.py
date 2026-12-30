"""Public pooled MS of mouse brain vesicle fractions, not WWOX. Test sensitivity to normalization."""
from miniatures import get
from common import *
import sys
def run(path):
    wanted=('Cltc Ap2m1 Syp Vamp2 Sv2a Dnajc6 Synj1 Hspa8 Slc32a1 Slc17a7 Atp6v0a1 Atp6v0c Atp6v0d1 '
            'Atp6v1a Atp6v1b2 Atp6v1c1 Atp6v1d Atp6v1e1 Atp6v1f Atp6v1g1 Atp6v1g2 Atp6v1h').split()
    records=[];val={};ix={}
    for i,r in get(path,'MS-pooled',10000):
        g=r.get('A'+str(i),'')
        if not set(g.split(';'))&set(wanted):continue
        assert g in wanted and g not in val
        val[g]=np.array([float(r[k+str(i)]) for k in 'CDEF'])
        ix[g]=i
    assert i==103
    for g in wanted:
        records.append([g,ix.get(g,'unlisted'),*val.get(g,[np.nan]*4)])
    save('ms_panel.tsv','gene sheet_row intensity_CCV intensity_SV iBAQ_CCV iBAQ_SV',records)
    val['SV3']=sum(val[t] for t in ['Syp','Vamp2','Sv2a'])
    val['V0']=sum(val[t] for t in wanted if t.startswith('Atp6v0'))
    val['V1']=sum(val[t] for t in wanted if t.startswith('Atp6v1'))
    a=[]
    for g in val:
        for ref in ['SV3','Syp','Vamp2','Sv2a','V1','Atp6v1a','Atp6v1b2']:
            for method,pos in [('intensity',0),('iBAQ',2)]:
                x,y=val[g][pos:pos+2];u,v=val[ref][pos:pos+2]
                if not min(x,y,u,v)>0:continue
                a.append([g,ref,method,x/y,u/v,(x/y)/(u/v)])
    save('ms_relative.tsv','feature ref method coated_over_uncoated ref_ratio relative',a)
    save('ms_digest.tsv','name sha256',[[path.name,digest(path)]])
if __name__=='__main__':run(Path(sys.argv[1])/'elife-32569-supp1.xlsx')
