"""Public mouse normalized results in the published supplement to PMID 33914858.
WORKBOOK_FOLDER OUT. Same inputs and worksheet as normalized.py in N33."""
from immune388 import *
import immune388 as mod
main='SLC6A1 SLC6A11 SLC6A13 GAD1 GAD2 SLC32A1 GPHN ATP1A3 ATP1A2 NPTN SLC12A5 SLC12A2 GLUL SLC1A2 GABBR1 GABBR2 ALDH5A1 ABAT MAP2'.split()
refs={'bouton':'SYP STX1A VAMP2 SYN1','astro':'ALDH1L1 AQP4 SOX9 GFAP','inh':'GAD1 GAD2 SLC32A1'}
mod.interest=main
panels.clear()
panels.update(refs)
allgenes=set(main+" ".join(refs.values()).split())
import zipfile,xml.etree.ElementTree as ET,hashlib
def run(root,out):
    log=[]
    for n in (12,13):
        p=next(root.rglob('*File0%d.xlsx'%n))
        assert hashlib.sha256(p.read_bytes()).hexdigest()=={12:'fde8917f99c16b9353b5226e9b595fefdfd7236f8fe05c0555b70bdc528c8d0e',13:'aa56cc63d4b2888bbf47443fd4a313fb6f4f88392fb5fab57940832f8695e0d6'}[n]
        with zipfile.ZipFile(p)as f:
            txt=[''.join(z.itertext())for z in ET.fromstring(f.read('xl/sharedStrings.xml'))]
            found={};loc={}
            for e,r in ET.iterparse(f.open('xl/worksheets/sheet1.xml')):
                if not r.tag.endswith('}row'):continue
                fields={re.sub(r'\d','',c.get('r')):str(c.findtext('{*}v')) if c.get('t')!='s'else txt[int(c.findtext('{*}v'))]for c in r}
                if r.get('r')=='1':
                    header={i:z for i,z in fields.items()if 'nrmlcount'in z.lower()}
                    print(n,next(iter(header.values())),flush=True)
                g=fields.get('B','').upper()
                if g in allgenes:
                    assert g not in found
                    found[g]=np.array([float(fields[i])for i in header]);loc[g]=r.get('r')
                r.clear()
        for name,pre,region in ([('hip_S','S-','hippo'),('cortex_S','S-','cortex')]if n==12 else[('hip_global','','hippo'),('hip_N','N-','hippo'),('hip_S','S-','hippo')]):
            k,c=[[i for i,z in enumerate(header.values())if z.upper().startswith(tuple(pre+t for t in tags))and region in z.lower()]for tags in [('KO',),('WT','CTRL','CRTL')]]
            assert min(len(k),len(c))>=2
            print(name,len(k),len(c),sorted(allgenes-set(found)),flush=True)
            data={g:z[k+c]for g,z in found.items()}
            for row in analyze(name,'normalized',data,np.arange(len(k+c))>=len(k)):
                log.append([n,loc[row[2]],*row])
    dump(out/'supp392.tsv','file row source scale gene denom controls losses ctrl_mean loss_mean ctrl_min ctrl_max loss_min loss_max fold valid_omissions low high',log)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
