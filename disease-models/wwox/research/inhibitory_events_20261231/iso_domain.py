"""Translation concordance with the curated 1A/1C difference. No peptide export."""
import sys,json,hashlib,itertools
from pathlib import Path
from link41 import seqs
from ordinals import save
from choices import rows
def check(iso,u):
    ann=json.loads(u.read_text())
    assert ann['primaryAccession']=='Q9UBS5'
    feat,=[f for f in ann['features']if f.get('featureId')=='VSP_002038']
    sd,=[f for f in ann['features']if f.get('description')=='Sushi 2' and f['type']=='Domain']
    for f in (feat,sd):
        assert (f['location']['start']['value'],f['location']['end']['value'])==(98,159)
    v=ann['sequence']['value']
    variants={'A':v,'C':v[:97]+v[159:]}
    g={r['transcript'].split('.')[0]:int(r['cds_nt'])for r in rows('GB_paths.tsv')if r['ref']=='GRCh38.113'and r['cds_nt']in('2883','2697')}
    code=dict(zip((''.join(x)for x in itertools.product('TCAG',repeat=3)),'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))
    results=[]
    for t,s in seqs(iso/'Homo_sapiens.GRCh38.cdna.all.fa.gz'):
        if t not in g:continue
        model='A' if g[t]==2883 else 'C'
        ref=variants[model]
        def frame(i):return ''.join(code.get(s[j:j+3],'?')for j in range(i,len(s)-2,3))
        fit=[(sum(a!=b for a,b in zip(w[j:j+len(ref)],ref)),i+3*j)for i in range(3)for w in [frame(i)]for j in range(len(w)-len(ref))if w[j]=='M'and w[j+len(ref)]=='*']
        diff,start=min(fit) if fit else ('NA','NA')
        results.append([t,model,len(ref),diff,start,ann['entryAudit']['entryVersion'],hashlib.sha256(v.encode()).hexdigest()])
    assert len(results)==len(g)==4
    save('iso_domain.tsv','transcript class length mismatches start0 entry_version reference_protein_sha256',sorted(results))
if __name__=='__main__':check(*map(Path,sys.argv[1:]))
