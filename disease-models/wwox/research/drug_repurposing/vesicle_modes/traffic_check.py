"""Combine earlier families with cargo and trafficking genes, retaining exact original checks."""
from traffic import *
from extend import extra
import contextlib,tempfile,random_check,specificity
network=dict(retromer='Vps26a Vps26b Vps29 Vps35',retriever='Vps35l Vps26c Vps29',ampare='Gria1 Gria2 Gria3 Gria4',gabaar='Gabra1 Gabrb2 Gabrg2',lysosomes='Lamp1 Lamp2 Ctsd',endolys='Vps18 Vps39 Rab7',clathrin='Synj1 Hspa8 Dnajc6',cyth='Arf6 Cyth2')
network.pop('clathrin')
def run(p,prev,mix,d):
    traffic=[k for k in wanted if k not in prepare.features and any((v/(k+'.bin')).exists()for v in (p,prev,mix))]
    new=extra+traffic
    prior=Path.cwd()
    with tempfile.TemporaryDirectory(dir=d)as hold,contextlib.chdir(hold):
        assert len(new)==len(set(new))
        cut=len(prepare.features);prepare.features.extend(new)
        prepare.encode(p,prev,mix,Path(hold))
        paired.measures[cut:cut]=new
        paired.measures[-5:-5]=list(network)
        paired.panels.update(network)
        pool=paired.Collection(Path(hold)/'mix.npz')
        paired.paired(pool)
        for f,i in [('paired.tsv',8),('paired_means.tsv',2)]:
            h,*r=Path(f).read_text().splitlines()
            for group,prefix in [(extra,'tldc_'),(traffic,'traffic_')]:
                assert [h]+[s for s in r if s.split('\t')[i]in group]==(prior/(prefix+f)).read_text().splitlines()
            (prior/('network_'+f)).write_text('\n'.join([h]+[s for s in r if s.split('\t')[i]in network])+'\n')
        random_check.names.extend([k for k in new+list(network) if k!='Tldc2'])
        random_check.ratios.extend([('Tbc1d24','Meak7'),('Oxct1','Bdh1'),('Oxct1','Slc16a7'),('Bsg','Emb'),('Mtor','Rptor'),('Oxr1','Ncoa7'),('Tmem175','Mcoln1'),('Oxr1','retromer'),('retromer','retriever'),('ampare','gabaar'),('Vps26b','Vps26a'),('endolys','lysosomes'),('Arf6','Cyth2')]+[(a,'ves') for a in new+list(network) if a!='Tldc2'])
        random_check.main(Path(hold),50000)
        for x in ('conditional.tsv','conditional_qc.tsv'):
            Path(x).replace(prior/('network_'+x))
        for site in ('PV','I','nonPV','SST'):
            specificity.main(pool,[(site,v)for v in ['guide','depth','state','coarse','strict','quality']])
            f='background_'+site+'.tsv'
            h,*r=Path(f).read_text().splitlines()
            assert [h]+[s for s in r if s.split('\t')[7] not in new+list(network)]==(prior/f).read_text().splitlines()
            (prior/('network_'+f)).write_text('\n'.join([h]+[s for s in r if s.split('\t')[7]in traffic+list(network)])+'\n')
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
