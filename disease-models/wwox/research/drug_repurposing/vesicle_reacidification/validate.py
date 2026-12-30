"""Deterministic software control. No patient sequence, no biological sample, no estimated TPM."""
from iso import *
import subprocess
sites={'Nplus':(42470218,42477639),'Nminus':(42470218,42477660),'prior_skip':(42468107,42477660),
       'prior_in':(42468107,42470090),'N_down':(42477742,42478463),'C_up':(42501304,42507520),
       'Cleft':(42507627,42508572),'Cright':(42508589,42513861),'Cskip':(42507627,42513861),
       'CotherL':(42507627,42510059),'CotherR':(42510183,42513861),'C_down':(42513978,42514289)}
def feature(item):return 'ATP6V0A1:17:%d:%d'%sites[item]
def run(p):
    tx={t:b for t,b in json.loads((p/'human.json').read_text()).items() if b['g']=='ATP6V0A1' and b['seq']}
    key={row[2]:row[0] for row in map(str.split,(p/'keys.txt').open()) if row[2].startswith('ATP6V0A1:17:')}
    path={r['junction']:set(r['paths'].split(',')) for r in csv.DictReader(open('junction_reference.tsv'),delimiter='\t')}
    for k in sites:
        j=feature(k);x=key[j]
        assert {t for t,b in tx.items() if x in b['seq']}==path[j]
        assert all(b['seq'].count(x)<=1 for b in tx.values())
    directory=p/'software-test';directory.mkdir(exist_ok=True)
    (directory/'subset.txt').write_text(''.join(f'{key[feature(k)]} ATP6V0A1 {feature(k)}\n' for k in sites))
    target=[];stats=[]
    for t,b in tx.items():
        if not b.get('complete'):continue
        target.append((t,b['seq']))
    # Examine an unrepresented path by combining the annotated N extension with C inclusion.
    base=tx['ENST00000343619.8']['seq'];ext=tx['ENST00000264649.10']['seq']
    j1=key[feature('Nminus')];j2=key[feature('Nplus')]
    pos=base.index(j1)+12;u=ext.index(j2)+12
    both=base[:pos]+ext[u:u+21]+base[pos:]
    assert j2 in both and key[feature('Cleft')] in both
    target.append(('virtual_extended_with_C',both))
    for t,seq in target:
        windows=[seq[i:i+86] for i in range(len(seq)-85)]
        for direction in ['sense','reverse']:
            fn=directory/'test.fq.gz'
            with gzip.open(fn,'wt') as f:
                for i,x in enumerate(windows):
                    if direction=='reverse':x=x.translate(str.maketrans('ACGT','TGCA'))[::-1]
                    f.write('@%d\n%s\n+\n%s\n'%(i,x,'I'*86))
            c=subprocess.run([p/'count',directory/'subset.txt','reads',fn],capture_output=True,check=True)
            out={r['feature']:r for r in csv.DictReader(c.stdout.decode().splitlines(),delimiter='\t')}
            for k in sites:
                j=feature(k);is_present=key[j] in seq
                expected=int(is_present)*62
                row=out[j]
                assert int(row['reads'])==int(row['Q20'])==int(row['starts'])==expected,(j,t,row)
                assert int(row['forward'])==expected*(direction=='sense')
                stats.append([t,direction,k,is_present,expected,row['reads'],row['Q20'],row['starts']])
        assert not any(any(key[feature(k)] in w for k in ['Nminus','Nplus']) and any(key[feature(k)] in w for k in ['Cleft','Cskip']) for w in windows)
    save('calibration.tsv','path orientation site present expected found Q20 offsets',stats)
    save('key_manifest.tsv','file n sha256',[[f,sum(1 for _ in open(p/f)),digest(p/f)] for f in ('candidates.txt','keys.txt')])
if __name__=='__main__':run(Path(sys.argv[1]))
