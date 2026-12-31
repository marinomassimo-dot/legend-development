"""Reproduce the broad annotation check without inferring identity from the two targets."""
from ages372 import *
def split(cache,out):
    splits=[]
    for study in ('GSE104323','GSE95315'):
        x,z,strain,age,label,batch=read(cache,study)
        def detect(s):return sum(x[k]>0 for k in s.split())
        hu=detect('Pdgfrb Rgs5 Anpep Vtn Mcam')
        ec=detect('Cldn5 Pecam1 Esam')
        ol=detect('Olig1 Olig2 Sox10 Pdgfra')
        ne=detect('Gad1 Gad2 Slc17a7 Slc32a1 Syt1')
        primary=(hu>=2)&(ec<2)&(ol<2)&(ne<2)
        for tag in ('Endothelial','Pericytes','OPC','all'):
            part=label==tag if tag!='all'else z>0
            if not any(part):continue
            for tm in ['all',*sorted(set(age[part]))]:
                for sel,use in [('full',part),('primary',part&primary),('mural_high',part&(hu>=3)),('ec_high',part&(ec>=2)),('joint',part&(ec>=2)&(hu>=2)),('ec_low_mural',part&(ec>=2)&(hu<2)),('unresolved',part&(ec<2)&(hu<2))]:
                    use=use&(age==tm) if tm!='all' else use
                    if not any(use):continue
                    k,a,t,c=[x[g][use] for g in TARGET[:4]]
                    splits.append([study,tag,tm,sel,use.sum(),int(z[use].sum()),*[int(j.sum())for j in (k,a,t,c)],sum((k>0)&(a>0)),round(k.sum()/a.sum(),6) if a.sum() else 'NA'])
    save(out/'resolve372.tsv','study label age set n total Kcnj8 Abcc9 Atp13a5 Cspg4 both ratio',splits)
if __name__=='__main__':split(*map(Path,sys.argv[1:]))
