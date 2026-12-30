"""Feed ENA gzip to the same reader through a pipe. Publish only verified complete counts."""
from tools_vt import *
import subprocess as sp,re
def run(root,table,targets):
 keys=sha(root/'valid.txt')
 runs={r['run_accession']:r for r in tsv(table)}
 for acc in targets:
    r=runs[acc]
    assert re.fullmatch('SRR1245354[0-5]',acc)
    assert r['library_layout']=='SINGLE'
    host=r['fastq_ftp']
    assert host.startswith('ftp.sra.ebi.ac.uk/vol1/fastq/') and host.endswith('/'+acc+'.fastq.gz')
    size=int(r['fastq_bytes']);md5=r['fastq_md5']
    label=[acc,r['read_count'],r['base_count'],size,md5,keys]
    tmp=root/(acc+'.part')
    hit=root/(acc+'.hits')
    ok=root/(acc+'.ok')
    if ok.exists():
        assert ok.read_text().strip()==' '.join(map(str,label+[sha(hit)]))
        continue
    if (root/(acc+'.tmp.gz')).exists():break
    print('start',acc,flush=True)
    with tmp.open('w')as dst,sp.Popen([str(root/'count'),str(root/'valid.txt'),'reads','/dev/stdin'],stdin=sp.PIPE,stdout=dst,stderr=sp.PIPE)as prog:
        # Bounded pieces, one in flight while one is being counted. Retry only failed public byte ranges.
        def get(pos):
            end=min(size,pos+32*1024*1024)-1
            for _ in range(9):
                step=sp.run(['curl','-fsSL','--connect-timeout','20','--max-time','210',
                             '--range',str(pos)+'-'+str(end),'https://'+host],stdout=sp.PIPE)
                if step.returncode==0 and len(step.stdout)==end-pos+1:return step.stdout
            raise RuntimeError(('range failed',acc,pos,end))
        import concurrent.futures as cf
        h=hashlib.md5();n=0
        with cf.ThreadPoolExecutor(max_workers=1) as fetch:
            chunk=fetch.submit(get,0)
            while n<size:
                b=chunk.result()
                n+=len(b)
                if n<size:chunk=fetch.submit(get,n)
                h.update(b);prog.stdin.write(b)
                print(acc,n,flush=True)
        prog.stdin.close()
        diag=prog.stderr.read().decode()
        assert prog.wait()==0 and size==n and h.hexdigest()==md5
        assert diag.split()[:4]==['reads',r['read_count'],'bases',r['base_count']]
    if ok.exists():
        assert sha(tmp)==sha(hit);tmp.unlink()
    elif not (root/(acc+'.tmp.gz')).exists():
        tmp.replace(hit)
        (root/(acc+'.diag')).write_text(diag)
        ok.write_text(' '.join(map(str,label+[sha(hit)]))+'\n')
    print(acc,diag,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2],sys.argv[3:])
