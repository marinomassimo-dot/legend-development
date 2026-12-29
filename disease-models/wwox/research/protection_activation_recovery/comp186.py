"""Phenotype strata sensitivity. Usage: python3 comp186.py CACHE OUT SCRATCH.
Read public cohort selected for match185. No markers chosen by sign of kinase change.
"""
from match185 import *
import itertools
def features(cache,tag,cat):
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def field(name):
        return np.frombuffer(gzip.decompress((cache/(name+'.gz')).read_bytes()),fields[name]['arrType'].lower())
    names=lambda k:[s for s,n in fields[k]['valCounts']]
    sub=names('predicted_subclass')
    pv=sub.index('052 Pvalb Gaba')
    sst,=[i for i,l in enumerate(sub) if l.startswith('053 ')]
    keep=((field('region_level2')==names('region_level2').index('Isocortex')) &
          (field('neuron_type')==names('neuron_type').index('GABA')) &
          np.isin(field('predicted_subclass'),[pv,sst]) & (field('num_guides')==1))
    assert np.array_equal(tag,field('gene_target')[keep])
    assert np.array_equal(cat,field('predicted_subclass')[keep]==pv)
    a={}
    for l in (HERE/'pool186.sha256').read_text().splitlines():
        sha,name=l.split()
        blob=(cache/name).read_bytes()
        assert hashlib.sha256(blob).hexdigest()==sha
        b=zlib.decompress(blob)
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==name[:-4]
        a[name[:-4]]=np.frombuffer(b,dtype='<f4',offset=pos)[keep]>0
    return a,field('num_genes')[keep]
def readset(cache):
    names,tag,d,meta,gu,cat,v=read(cache)
    a,genes=features(cache,tag,cat)
    quality=genes>np.where(cat,np.median(genes[cat&(tag<4)]),np.median(genes[~cat&(tag<4)]))
    choices={'guide':gu>10,'genes':quality,'identity':np.where(cat,a['Pvalb'],a['Sst']),
      'state':a['Dcx']|a['Sox11'],'calcium':a['Calb1'],'peptide':a['Npy'],
      'calb2':a['Calb2'],'mixed':np.where(cat,a['Sst'],a['Pvalb']),'hpse':a['Hpse'],
      'contact':np.where(cat,a['Syt2'],a['Elfn1']),'other':np.where(cat,a['Tac1'],a['Hpse']|a['Cbln4'])}
    return names,tag,d,meta,gu,cat,v,a,choices
def audit(cache,out,tmp):
    names,tag,d,meta,gu,cat,v,a,choices=readset(cache)
    target=names.index('Wwox')
    mice,items=design(target,tag,d,meta,cat,5)
    tab=[]
    for j,(ix,w,s,arm,src) in enumerate(items):
        for g,y in list(a.items())+list(choices.items()):
            val=[w[arm==q]@y[ix][arm==q] for q in range(3)]
            tab.append([['PV','SST'][j],g,sum(y[ix][arm==0]),*val,val[0]-np.mean(val[1:])])
    save(out/'balance186.tsv','class variable positives_w w non safe difference',tab)
if __name__=='__main__':audit(*map(Path,sys.argv[1:]))
