"""Public GSE156243 fastqs. Process one ENA file at a time in scratch, keep only counts and integrity log."""
from tools_vt import *
import subprocess,shutil,re
def run(root,table):
    log=[]
    for rec in tsv(table):
        acc=rec['run_accession']
        assert re.fullmatch('SRR1245354[0-5]',acc)
        assert rec['library_layout']=='SINGLE'
        host=rec['fastq_ftp']
        assert host.startswith('ftp.sra.ebi.ac.uk/vol1/fastq/') and host.endswith('/'+acc+'.fastq.gz')
        size=int(rec['fastq_bytes']);md5=rec['fastq_md5']
        label=[acc,rec['read_count'],rec['base_count'],size,md5,sha(root/'valid.txt')]
        fasta=root/(acc+'.tmp.gz')
        hit=root/(acc+'.hits')
        ok=root/(acc+'.ok')
        if not (ok.is_file()and hit.is_file() and ok.read_text().strip()==' '.join(map(str,label+[sha(hit)]))):
            for attempt in range(18):
                length=fasta.stat().st_size if fasta.exists() else 0
                if length>=size:break
                if shutil.disk_usage(root).free < size-length+3500000000:raise OSError('Insufficient scratch headroom')
                err=subprocess.run(['curl','-fSLs','--retry','2','--connect-timeout','20','--max-time','2100','--speed-time','120','--speed-limit','32768','-C','-','https://'+host,'-o',str(fasta)]).returncode
                if err not in (0,18,28,52,55,56,92):raise RuntimeError(('download failed',acc,err))
                if err and attempt==17 and (not fasta.exists() or fasta.stat().st_size<=length):raise RuntimeError(('no progress',acc,err))
            assert fasta.stat().st_size==size
            with fasta.open('rb') as f:assert hashlib.file_digest(f,'md5').hexdigest()==md5
            with hit.open('w')as out:
                ans=subprocess.run([str(root/'count'),str(root/'valid.txt'),'reads',str(fasta)],stdout=out,stderr=subprocess.PIPE,check=True)
            words=ans.stderr.decode().split()
            assert words[:4]==['reads',rec['read_count'],'bases',rec['base_count']]
            ok.write_text(' '.join(map(str,label+[sha(hit)]))+'\n')
            (root/(acc+'.diag')).write_text(ans.stderr.decode())
            fasta.unlink()
        mixed=(root/(acc+'.diag')).read_text().split()[-1]
        print(acc,label[1],mixed,flush=True)
        log.append(label+[sha(hit),mixed])
    write('archived_counts','run reads bases bytes archive_md5 keys_sha256 hits_sha256 ambiguous',log)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
