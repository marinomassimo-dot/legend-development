"""Fetch the public processed inputs. Optional --ena reads the eight-run sample, ~2.64 GB."""
import sys,hashlib,tarfile,html,urllib.request,shutil,re,csv,json
from pathlib import Path
src=Path(sys.argv[1]); src.mkdir(parents=True,exist_ok=True)
def get(f,url,expected=None,algo='sha256'):
    path=src/f
    if not path.exists():
        tmp=path.with_suffix(path.suffix+'.tmp')
        with urllib.request.urlopen(url,timeout=180) as r,tmp.open('wb') as w:shutil.copyfileobj(r,w)
        tmp.rename(path)
    if expected:
        with path.open('rb') as r:
            if hashlib.file_digest(r,algo).hexdigest()!=expected:raise ValueError(f'Check version of {path}')
    return path
geo='https://ftp.ncbi.nlm.nih.gov/geo/series/GSE353nnn/GSE353843/suppl/'
tar=get('GSE353843_RAW.tar',geo+'GSE353843_RAW.tar','8b9fa4fdcde2f7bef6f2b0b12fadcccd5a73e8c4069e600752692ed88b6101f4')
with tarfile.open(tar) as arc:
    for m in arc:
        if m.isfile() and re.fullmatch('GSM1018369[1-4]_U2OS_[A-Za-z0-9_]+[.]bigWig',m.name):
            with arc.extractfile(m) as r,(src/m.name).open('wb') as w:shutil.copyfileobj(r,w)
get('chain.gz','https://hgdownload.soe.ucsc.edu/goldenPath/hg19/liftOver/hg19ToHg38.over.chain.gz','3830230bea2d5850e61b088edb25ec667eeb08df555a53ec3ac25c2a3542302d')
get('RefSeq','https://api.genome.ucsc.edu/getData/track?genome=hg38;track=ncbiRefSeq;chrom=chr16;start=78000000;end=79700000')
get('cyto','https://api.genome.ucsc.edu/getData/sequence?genome=hg38;chrom=chr16;start=78099653;end=79212667')
get('ENA','https://www.ebi.ac.uk/ena/portal/api/filereport?accession=ERP181270&result=read_run&fields=all&format=tsv')
name='gkag1379_supplemental_files.zip'
if not (src/name).exists():
    doc=urllib.request.urlopen('https://oup.silverchair-cdn.com/article-minimal/9283242',timeout=50).read().decode()
    url=html.unescape(re.search(r'https://[\w.-]+\.silverchair-cdn\.com/oup/[^"<> ]+gkag1379_supplemental_files\.zip[^"<> ]*',doc)[0])
else:url=None
get(name,url,'d12a89c3d81c8e6b5402f45e14145032c35d98404561bcf478c34f24374e32cf')
if '--ena' in sys.argv:
    for r in csv.DictReader(open(Path(__file__).with_name('ena_subset.tsv')),delimiter='\t'):
        if not r['file'].startswith('ftp.sra.ebi.ac.uk/vol1/run/'):raise ValueError('ENA path')
        get(r['run']+'_'+Path(r['file']).name,'https://'+r['file'],r['md5'],'md5')
