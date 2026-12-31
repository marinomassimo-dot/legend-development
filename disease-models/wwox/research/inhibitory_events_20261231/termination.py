"""Endpoint audit and alternate untranslated start use in normal public mouse material."""
from long_forms import *
import json,csv
def main(d,ref,folder):
    dna=json.loads(ref.read_text())['dna'].upper()
    assert hashlib.sha256(dna.encode()).hexdigest()=='7f7f9b23c2c64eb6fdab7f9fa0cb283dbad25652c39c0946c76163ce23dc881e'
    def rich(stop):
        r=dna[stop-37045000:stop-37045000+20]
        assert len(r)==20
        return 'AAAAAA'in r or r.count('A')>=12
    def pas(stop):
        t=dna[stop-37045000-40:stop-37045000-5]
        return any(word in t for word in ('AATAAA','ATTAAA'))
    ends=collections.Counter();paths=code()
    for label in labels:
        p=d/(label+'_Gabbr1.bed.gz')
        for q in read(gzip.open(p,'rb').read()):
            if not test(q,paths['J']):continue
            u,v=q[-1]
            first=1 if (37046289,37046695)in path(q) else 2 if 37046289<q[0][0]<=37046695 else 0
            ends[label,v//10*10,int(abs(v-37049467)<=50),int(u==37048421),first,int(rich(v)),int(any(rich(v+t)for t in range(-5,6))),int(pas(v))]+=1
    save('GB_ends.tsv','label ten_base_bin near contiguous first rich strict upstream_signal count',[[*key,n]for key,n in sorted(ends.items())])
    arr=[]
    for tag in [*labels,'pool']:
        for subset in ('all','near','far'):
            for exclusive in ('none','rich','strict','strict_signal'):
                hits=collections.Counter()
                for (s,bin_,near,contig,start,richness,strict,signal),n in ends.items():
                    if tag not in [s,'pool'] or not contig:continue
                    if subset!='all'and (subset=='near')!=bool(near):continue
                    if exclusive=='rich' and richness or exclusive.startswith('strict')and strict or exclusive.endswith('signal') and not signal:continue
                    hits[start]+=n
                arr.append([tag,subset,exclusive,*[hits[j]for j in (1,2,0)],sum(hits.values())])
    save('GB_screen.tsv','label window filter splice_upstream starts_inside other total',arr)
    comp=[]
    for acc in ('GSE158681','GSE158682'):
        with gzip.open(next(folder.glob(acc+'*gz')),'rt')as f:
            tb=csv.DictReader(f,delimiter='\t')
            names=tb.fieldnames[3:]
            obs={r['Name']:r for r in tb if r['Name'] in ['ENSMUST00000174456.7','ENSMUST00000172789.1']}
        for s in names:
            u,v=[float(obs[k][s])for k in ('ENSMUST00000174456.7','ENSMUST00000172789.1')]
            comp.append([acc,s,u,v,u/(u+v)])
    save('GB_UTR.tsv','accession sample upstream_TPM internal_TPM upstream_fraction',comp)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
