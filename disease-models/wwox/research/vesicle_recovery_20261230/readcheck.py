"""Public hESC organoid data, targeted exact junction replay across 6 ENA runs.
Usage: python3 -B readcheck.py SCRATCH (requires Ensembl 113 files in SCRATCH).
The helper never removes pre-existing reads. Use a fresh cache for limited space."""
import sys,subprocess,csv,hashlib,shutil,datetime,time,os
from pathlib import Path
src=Path(__file__).resolve().parents[1]/'evoked_recovery_20261229'
sys.path.insert(0,str(src))
import targets
core='DNM1 DNM2 DNM3 SYNJ1 SH3GL2 CLTC AP2M1 AP2A1 AP2A2 STON2 FCHO1 FCHO2 SYN1 SYN2 SYN3 SYT1 SYT2 SYT7 SYP SV2A VAMP2 SNAP25 STXBP1 RAB3A UNC13A UNC13B RIMS1 DNM1L AMPH BIN1 PACSIN1 DNAJC6 GAK EPN1 ITSN1 PICALM'.split()
pump='ATP6V1A ATP6V1B1 ATP6V1B2 ATP6V1C1 ATP6V1C2 ATP6V1D ATP6V1E1 ATP6V1F ATP6V1G1 ATP6V1G2 ATP6V1H ATP6V0A1 ATP6V0A2 ATP6V0B ATP6V0C ATP6V0D1 ATP6V0E1 ATP6AP1 ATP6AP2 VMA21 TMEM199 CCDC115 DMXL2 WDR7 RAB3GAP1 RABCONNECTIN3A ATP6V1G3'.split()
control='ACTB HPRT1 TBP GUSB RPLP0 PPIA SLC32A1 GAD1 GAD2 SLC6A1 SLC17A7 SLC17A6 SLC17A8 SLC6A11 GLUL GLS SLC38A1 SLC38A2 SLC1A1 SLC1A2 SLC1A3 SLC12A5 SLC12A2 ABAT ALDH5A1 GABRB2 GABRG2 DCX MAP2 RBFOX3 NMNAT2 CKB CKMT1A NAMPT SARM1 ATP1A3 KCNMA1 KCNQ2 KCNQ3 KCNQ5 NPTN PVALB SST'.split()
targets.genes=set(core+pump+control)-{'RABCONNECTIN3A'}
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
def prepare(d):
    subprocess.run(['sha256sum','-c',src/'ensembl.sha256'],cwd=d,check=True)
    subprocess.run(['g++','-O3','-std=c++17',src/'scan.cpp','-lz','-o',d/'scan'],check=True)
    targets.main(d,d)
    with open(d/'accepted.tsv','w') as stream:
        subprocess.run([d/'scan','filter',d/'tags.tsv',d/'Homo_sapiens.GRCh38.cdna.all.fa.gz',d/'Homo_sapiens.GRCh38.ncrna.fa.gz',d/'Homo_sapiens.GRCh38.dna.primary_assembly.fa.gz'],check=True,stdout=stream)
    for label,flag in [('cds',(':1:0',':1:1')),('strict',(':1:1',))]:
        (d/(label+'.tsv')).write_text(''.join(i+'\n' for i in (d/'accepted.tsv').read_text().splitlines() if i.split()[0].endswith(flag)))
def run(d,names=("accepted","cds","strict"),scanner="scan"):
    for line in sorted(csv.DictReader(open(src/'PRJNA657175.tsv'),delimiter='\t'),key=lambda x:x['run_accession']):
        acc=line['run_accession']
        fq=d/(acc+'.fastq.gz')
        url=line['fastq_ftp']
        assert line['sample_title'].startswith('Cerebral Organoids ') and url.startswith('ftp.sra.ebi.ac.uk/vol1/fastq/') and url.endswith('/'+fq.name)
        assert acc.startswith('SRR1245354') and acc[-1] in '012345'
        fresh=not fq.exists()
        def valid(out):
            return out.is_file() and out.read_text().splitlines()[0].split()[:3]==['TOTAL',line['read_count'],line['base_count']]
        if all(valid(d/(acc+'.'+name+'.counts')) for name in names):continue
        if shutil.disk_usage(d).free<7*2**30+int(line['fastq_bytes']):raise OSError('low space')
        print(now(),acc,'begin',flush=True)
        if fresh or fq.stat().st_size<int(line['fastq_bytes']):
            for t in range(10):
                before=fq.stat().st_size if fq.exists() else 0
                proc=subprocess.run(['curl','-fsS','--connect-timeout','30','--speed-time','180',
                    '--speed-limit','4096','--retry','3','-C','-','-o',str(fq),'https://'+url])
                if not proc.returncode:break
                if proc.returncode not in (18,28,56) or (fq.stat().st_size if fq.exists() else 0)<=before:
                    proc.check_returncode()
                print(now(),acc,'resuming partial transfer',fq.stat().st_size,flush=True)
            else:proc.check_returncode()
        assert fq.stat().st_size==int(line['fastq_bytes'])
        with open(fq,'rb') as f:assert hashlib.file_digest(f,'md5').hexdigest()==line['fastq_md5']
        print(now(),acc,'verified',flush=True)
        for label in names:
            out=d/(acc+'.'+label+'.counts')
            if valid(out):continue
            t=out.with_suffix('.partial')
            with open(t,'w') as stream:subprocess.run([d/scanner,'scan',d/(label+'.tsv'),fq],stdout=stream,check=True)
            assert valid(t)
            t.replace(out)
            print(now(),acc,label,'done',flush=True)
        if fresh:fq.unlink()
if __name__=='__main__':
    d=Path(sys.argv[1]).resolve()
    if not (d/'ready.flag').exists():
        prepare(d)
        (d/'ready.flag').write_text(now())
    run(d)
