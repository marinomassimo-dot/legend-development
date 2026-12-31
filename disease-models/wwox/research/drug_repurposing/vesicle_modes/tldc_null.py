"""Stress-test all regulatory follow-ups together in the matched mouse data. No power from zeros."""
from extend import *
import prepare,paired,specificity,random_check
import tempfile,os
def run(p,prev,mix,d,mode):
    prior=Path.cwd()
    with tempfile.TemporaryDirectory(dir=d)as hold:
        os.chdir(hold)
        cut=len(prepare.features);prepare.features.extend(extra)
        prepare.encode(p,prev,mix,Path(hold))
        paired.measures[cut:cut]=extra
        for file in ('mix_sources','paired'):
            known=prior/(file+'.tsv')
            add=prior/('tldc_'+file+'.tsv')
            name=Path(file+'.tsv')
            rows=[known.read_text().splitlines(),add.read_text().splitlines()[1:]]
            if file=='mix_sources':assert [*rows[0],*rows[1]]==name.read_text().splitlines()
            else:name.write_text('\n'.join([*rows[0],*rows[1]])+'\n')
        if mode=='null':
            random_check.names.extend([k for k in extra if k!='Tldc2'])
            random_check.ratios.extend([('Tbc1d24','Meak7'),('Oxct1','Bdh1'),('Oxct1','Slc16a7'),('Bsg','Emb'),('Mtor','Rptor'),('Oxr1','Ncoa7'),('Tmem175','Mcoln1')]+[(a,'ves') for a in extra if a!='Tldc2'])
            random_check.main(Path(hold),50000)
            for x in ('conditional.tsv','conditional_qc.tsv'):
                Path(x).replace(prior/('expanded_'+x))
        if mode=='other':
            pool=paired.Collection(Path(hold)/'mix.npz')
            for site in ('PV','I','nonPV','SST'):
                specificity.main(pool,[(site,v)for v in ['guide','depth','state','coarse','strict','quality']])
                f='background_'+site+'.tsv'
                h,*entries=Path(f).read_text().splitlines()
                assert [h]+[r for r in entries if r.split('\t')[7] not in extra]==(prior/f).read_text().splitlines()
                (prior/('expanded_'+f)).write_text('\n'.join([h]+[r for r in entries if r.split('\t')[7] in extra])+'\n')
if __name__=='__main__':run(*map(Path,sys.argv[1:5]),sys.argv[5])
