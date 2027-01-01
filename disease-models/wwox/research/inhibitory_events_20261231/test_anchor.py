"""Known-string quality, strand and boundary controls. No biological data are created."""
import subprocess,gzip
from link41 import rc
def verify_panel(d):
    source=d/'accepted.tsv'
    tags=dict(x.split() for x in source.read_text().splitlines())
    records=[]
    for n,t in tags.items():
        for i in [0,45,20,20]:
            k=len(records)%4
            word=[t,rc(t),t,'N'+t[1:]][k]
            seq='N'*i+word+'N'*(45-i)
            qual='I'*86
            if k==2:qual=qual[:i+20]+'!'+qual[i+21:]
            records.append('@test\n'+seq+'\n+\n'+qual+'\n')
    p=subprocess.run([d/'scan','scan',source,'/dev/stdin'],input=gzip.compress(''.join(records).encode()),capture_output=True,check=True)
    data=p.stdout.decode().splitlines()
    assert len(data)==len(tags)+1 and int(data[0].split()[1])==len(records)
    for x in data[1:]:assert x.split()[1:]==['3','2','2'],x
    print(len(tags),'targets verified',len(records),'strand, mismatch, quality, first/last positions')


if __name__ == "__main__":
    from scanner_fixture import run_check
    run_check("link41.cpp", verify_panel)
