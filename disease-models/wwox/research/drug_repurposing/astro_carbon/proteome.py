"""Orthogonal public reference checks. Matched isolation, not WWOX or enzyme activity."""
from pathlib import Path
import zlib,struct,io,csv,hashlib,sys,openpyxl,re,zipfile
import numpy as np
from collections import defaultdict
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'gsh_entry'))
import entry as e
e.P=P
inputs=[]
targets=set("""Acsm1 Acsm2 Acsm3 Acsm4 Acsm5 Slc1a4 Slc1a5 Acsf2 Etfa Etfb Etfdh Acadsb Slc7a6 Slc7a5 Slc7a10 Slc3a2 Srr Phgdh Psat1 Mpc1 Mpc2 Pcx Pcca Pccb Mcee Mmut Mmaa Mmab Mmachc Acss3 Acadm Acads Echs1 Acaa2 Hadh Slc13a5 Slc13a3
Slc25a11 Slc25a10 Slc25a1 Mdh2 Glul Gpt Gpt2 Glud1 Got2 Atp1a2 Atp1a1 Slc38a3 Slc38a5 Slc1a2 Slc1a3 Cpt1a Aldh1l1
Vdac1 Vdac2 Tomm20 Tomm22 Cs Aco2 Sdha Uqcrc2 Ndufs1 Cox4i1 Syp Snap25 Gad1 Mobp Mbp Plp1 Calb1 Slc25a4 Slc25a5 Slc25a31 Slc25a24 Slc25a3 Atp5a1 Atp5b""".split())
def norm(g):return {'Mut':'Mmut','Pc':'Pcx'}.get(g,g)
def source(p):
    inputs.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
    return p
def extract(base,suffix,name):
    f=base/('PXD010781.'+suffix)
    with zipfile.ZipFile(base/'PXD010781.footer') as meta:
        entry=meta.getinfo(name)
    a=source(f).read_bytes()
    assert a[:4]==b'PK\x03\x04'
    n,w=struct.unpack_from('<HH',a,26)
    assert a[30:30+n].decode()==name
    data=zlib.decompress(a[30+n+w:],-15)
    assert len(data)==entry.file_size and zlib.crc32(data)==entry.CRC
    return csv.DictReader(io.StringIO(data.decode()),delimiter='\t')
def mito(base):
    source(base/'PXD010781.footer')
    design=[r['Experiment'] for r in extract(base,'design','experimentalDesignTemplate.txt')]
    key=defaultdict(list)
    for name in design:
        region,mouse,tag,*_=name.split('_')
        key[region,mouse,tag].append(name)
    assert len(design)==30 and len(key)==24
    proteins={}
    for r in extract(base,'group','proteinGroups.txt'):
        if any(r[k]=='+' for k in ('Only identified by site','Reverse','Potential contaminant')):continue
        genes=set(map(norm,r['Gene names'].split(';')))
        if len(genes)!=1 or not genes&targets:continue
        g=next(iter(genes))
        if g in proteins:raise ValueError('ambiguous group '+g)
        proteins[g]=r
    sample=[]
    for region in ('Cer','Cor'):
        ids=sorted({m for b,m,t in key if b==region})
        assert len(ids)==6
        for g,r in sorted(proteins.items()):
            for i,mouse in enumerate(ids,1):
                cell=[]
                for tag in ('GFP','TOM'):
                    cols=key[region,mouse,tag]
                    valid=[float(r['LFQ intensity '+c]) for c in cols if float(r['LFQ intensity '+c])>0]
                    lfq=np.exp2(np.mean(np.log2(valid))) if valid else 0
                    ms=sum(int(r['MS/MS count '+c]) for c in cols)
                    u=max(int(r['Unique peptides '+c]) for c in cols)
                    cell.append([lfq,ms,u])
                (a,ms1,u1),(b,ms2,u2)=cell
                ratio=a/b if min(a,b)>0 else np.nan
                sample.append([region,g,r['Majority protein IDs'].split(';')[0],i,len(key[region,mouse,'GFP']),ms1,ms2,u1,u2,ratio])
    summary=[]
    for reg in ('Cer','Cor'):
        ids=range(1,7)
        raw={(r[1],r[3]):r[9] for r in sample if r[0]==reg}
        controls=['Vdac1','Vdac2','Cs','Aco2','Sdha','Uqcrc2','Ndufs1','Cox4i1']
        denominators=np.array([np.nanmedian([raw[g,i] for g in controls if g in proteins]) for i in ids])
        for g in sorted(proteins):
            sub=[r for r in sample if r[0]==reg and r[1]==g]
            ratios=np.array([r[9] for r in sub])
            pair=np.isfinite(ratios)
            direct=pair&np.array([min(r[5:7])>0 and min(r[7:9])>=2 for r in sub])
            def med(v):return round(float(np.median(v)),6) if len(v) else 'NA'
            leave=[np.median(np.delete(ratios[pair],i)) for i in range(pair.sum())] if pair.sum()>=2 else []
            summary.append([reg,g,len(sub),sum(r[5]>0 for r in sub),sum(r[6]>0 for r in sub),
                int(pair.sum()),int(direct.sum()),int((ratios>1).sum()),med(ratios[pair]),med(ratios[direct]),
                med((ratios/denominators)[pair]),round(min(leave),5) if leave else 'NA',round(max(leave),5) if leave else 'NA'])
    for row in sample:row[9]=round(row[9],7) if np.isfinite(row[9]) else 'NA'
    e.save('mito_pairs','region gene group pair runs_per_arm MS_GFP MS_TOM unique_GFP unique_TOM GFP_over_TOM',sample)
    e.save('mito','region gene n GFP_MS TOM_MS finite direct higher median direct_median relative_median omit_min omit_max',summary)
def turbo(base):
    book=openpyxl.load_workbook(source(base/'41467_2022_30623_MOESM4_ESM.xlsx'),read_only=True,data_only=True)
    rd=book['SuppData19'].values
    info=[next(rd) for _ in range(5)]
    assert 'Aldh1l1' in info[3][41] and 'Camk2a' in info[3][19] and 'Aldh1l1' in info[3][67]
    lines=[];regional=[]
    for i,r in enumerate(rd,6):
        g=norm(str(r[1]))
        if g not in targets:continue
        # The published combined regional test uses one contrast per protein.
        lines.append([g,i,r[0],r[4],r[6],*[round(v,8) if isinstance(v,(int,float)) else 'NA' for v in [r[67],r[70],r[71],r[74]]]])
        for region in sorted(set(info[4][7:63])):
            arms=[[float(r[j]) for j in range(a,b) if info[4][j]==region and isinstance(r[j],(int,float))]
                for a,b in [(7,19),(19,41),(41,63)]]
            if not all(arms):continue
            base,neu,ast=arms
            regional.append([g,i,region,*map(len,arms),round(np.mean(ast)-np.mean(base),5),
                             round(np.mean(ast)-np.mean(neu),5),round(min(ast)-max(neu),5)])
    e.save('tagged_regional','gene row region columns_base columns_neuron columns_glia glia_minus_base glia_minus_neuron worst_separation',regional)
    e.save('tagged','gene row group unique MS_total glia_over_control_log2 glia_BH neuron_over_glia_log2 comparison_BH',lines)
if __name__=='__main__':
    base=Path(sys.argv[1])
    mito(base)
    turbo(base)
    e.save('proteome_inputs','file sha256',inputs)
