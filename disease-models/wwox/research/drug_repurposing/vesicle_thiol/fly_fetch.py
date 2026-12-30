"""One read end per library, fixed by filename. Preserve ENA MD5 and byte count. Separate scratch."""
from tools_vt import *
import subprocess,shutil,re,time
def keys(d,letters,end=1):
    assert end in (1,2)
    suffix='_'+str(end)+'.fastq.gz'
    assert letters in ('FG','HI','JK')
    rows=[r for r in tsv(d/('PRJEB87284.tsv' if letters=='JK' else 'PRJEB87283.tsv'))if r['sample_title'][0] in letters]
    assert len(rows)==len(letters)*4
    for r in sorted(rows,key=lambda x:x['sample_title'][1::-1]):
        name=r['sample_title'].split('_')[0]
        acc=r['run_accession']
        assert re.fullmatch('ERR14758[45][0-9][0-9]',acc) and r['library_layout']=='PAIRED'
        url,n,md5=[next(x for x,u in zip(r[k].split(';'),r['fastq_ftp'].split(';'))if u.endswith(suffix)) for k in ('fastq_ftp','fastq_bytes','fastq_md5')]
        assert url.startswith('ftp.sra.ebi.ac.uk/vol1/fastq/')and url.endswith('/'+acc+'/'+acc+suffix)
        yield name,acc,url,int(n),md5,int(r['read_count'])

def fetch(d,s,letters,end=1):
    s.mkdir(exist_ok=True)
    for name,acc,url,n,md5,pairs in keys(d,letters,end):
        if (s/(name+'.ok')).is_file():continue
        p=s/(name+'.tmp.gz')
        if not (s/(name+'.fastq.gz')).exists():
            for i in range(16):
                done=p.stat().st_size if p.exists()else 0
                if done==n:break
                if shutil.disk_usage(s).free<n-done+3300000000:raise OSError('insufficient scratch headroom')
                command=['curl','-fsSL','--max-time','660','--connect-timeout','20','--speed-time','60','--speed-limit','40960','-C','-','https://'+url,'-o',str(p)]
                ret=subprocess.run(command).returncode
                if ret not in (0,18,28,52,55,56,92):raise RuntimeError((name,ret))
            assert p.stat().st_size==n
            with p.open('rb') as f:assert hashlib.file_digest(f,'md5').hexdigest()==md5
            p.rename(s/(name+'.fastq.gz'))
        print(time.strftime('%H:%M:%S',time.gmtime()),name,n,flush=True)
if __name__=='__main__':fetch(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3])
