"""Optional technical repeat on the same public hESC organoid libraries. No new biological sample."""
import argparse
import csv
import gzip
import hashlib
from io import StringIO
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
import urllib.request
import numpy as np
from getraw import download
from pv_transfer import save

D=Path(__file__).parent
REFS=[
 ('ref99.gz','cdna','43c6278e4f4037ab3e1dbd8f68bd12f1ba34cebd08442a5da6901e8b9e6f7d0c'),
 ('nc99.gz','ncrna','e0c5a8ba1d55c356b643d6681914a3770348f1d2f0cff7c4028fc5cb391ec24d')]


def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def reference(path):
    for filename,tag,checksum in REFS:
        dst=path/filename
        if not dst.exists():
            u=f'https://ftp.ensembl.org/pub/release-99/fasta/homo_sapiens/{tag}/Homo_sapiens.GRCh38.{tag}.fa.gz'
            if tag=='cdna': u=u.replace('.cdna.fa.gz','.cdna.all.fa.gz')
            with urllib.request.urlopen(u,timeout=240) as r:
                body=r.read()
            if hashlib.sha256(body).hexdigest()!=checksum:
                raise ValueError(f'Check release {filename}')
            dst.write_bytes(body)
        if sha(dst)!=checksum: raise ValueError(filename)
    meta=path/'ori.series.gz'
    if not meta.exists():
        url='https://ftp.ncbi.nlm.nih.gov/geo/series/GSE156nnn/GSE156243/matrix/GSE156243_series_matrix.txt.gz'
        with urllib.request.urlopen(url,timeout=120) as r:
            meta.write_bytes(r.read())
    with gzip.open(meta,'rt')as f:
        rows=list(csv.reader(f,delimiter='\t'))
    titles,=[row[1:] for row in rows if row and row[0]=='!Sample_title']
    runs,=[row[1:] for row in rows if row and row[0]=='!Sample_relation' and row[1].startswith('SRA:')]
    labels={r.split('=')[-1]:t for r,t in zip(runs,titles)}
    assert len(labels)==6 and len(titles)==6 and len(runs)==6
    with (D/'ena.tsv').open() as f:
        lines=sorted(csv.DictReader(f,delimiter='\t'),key=lambda r:r['run_accession'])
    assert len(lines)==6 and len(set(a['run_accession']for a in lines))==6
    assert set(labels)=={a['experiment_accession']for a in lines}
    for r in lines:
        label=labels[r['experiment_accession']]
        assert re.fullmatch('Cerebral Organoids (untreated [12]|KO/WWOX [1234])',label)
        r['arm']='KO' if 'KO/WWOX' in label else 'WT'
    assert [r['arm']for r in lines]==['WT','WT','KO','KO','KO','KO']
    return lines


def check_run(counter,path,entry,out,existing=None):
    dst=path/(entry['run_accession']+'.coverage.tsv')
    if not dst.exists():
        with tempfile.TemporaryDirectory(dir=path) as work:
            fastq=download(entry,Path(work) if existing is None else existing)
            txt=subprocess.check_output([str(counter),str(path/'ref99.gz'),str(path/'nc99.gz'),str(fastq)],text=True)
            rows=list(csv.DictReader(StringIO(txt),delimiter='\t'))
            assert len(rows)==51 and all(r['reads']==entry['read_count'] for r in rows)
            dst.write_text(txt)
    expected={n:h for h,n in (ln.split() for ln in (D/'read_cache.sha256').read_text().splitlines())}
    if sha(dst)!=expected[dst.name]:
        raise ValueError(f'Check reference, count logic or cached file {dst.name}')
    with dst.open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    assert len(rows)==51 and all(r['reads']==entry['read_count'] for r in rows)
    out[entry['run_accession']]={r['gene']:r for r in rows}


def combine(lines,out,folder):
    genes=list(out[lines[0]['run_accession']])
    def column(g,k):
        return np.array([int(out[e['run_accession']][g][k])for e in lines])
    rows=[]
    for g in genes:
        n=column(g,'reads')
        assert len(set(column(g,'unique_windows')))==1
        for rule in ['any31','span51','distinct_first']:
            c=column(g,rule)
            a=c*1e6/n
            ratio=lambda x: x[2:].mean()/x[:2].mean() if x[:2].mean()>0 else np.nan
            jack=[]
            for j in range(len(a)):
                w=np.delete(a[:2],j) if j<2 else a[:2]
                k=np.delete(a[2:],j-2) if j>=2 else a[2:]
                jack.append(k.mean()/w.mean() if w.mean()>0 else np.nan)
            data=[ratio(a),np.min(jack),np.max(jack)]
            rows.append([g,rule,column(g,'unique_windows')[0],c[:2].sum(),c[2:].sum(),c[:2].min(),c[:2].max(),
                         c[2:].min(),c[2:].max(),a[:2].mean(),a[2:].mean(),
                         *[x if np.isfinite(x)else 'NA'for x in data]])
    save(folder/'reads.tsv','gene rule unique_windows wt_count ko_count wt_min wt_max ko_min ko_max wt_per_million ko_per_million ratio omit_min omit_max',rows)
    qc=[]
    for g in genes:
        for i,k in [('WT',slice(0,2)),('KO',slice(2,6))]:
            f=column(g,'covered_windows')[k];j=column(g,'most_frequent_first')[k]
            qc.append([g,i,int(f.min()),int(f.max()),int(j.max())])
    save(folder/'coverage.tsv','gene arm min_covered max_covered highest_start_multiplicity',qc)


def main(path,folder):
    path.mkdir(parents=True,exist_ok=True)
    folder.mkdir(parents=True,exist_ok=True)
    lines=reference(path)
    out={}
    with tempfile.TemporaryDirectory(dir=path) as work:
        binary=Path(work)/'counter'
        subprocess.run(['c++','-std=c++17','-O3',str(D/'expression_check.cpp'),'-lz','-o',str(binary)],check=True)
        for i in [0,2,1,3,4,5]:
            check_run(binary,path,lines[i],out)
            print('Checked',lines[i]['run_accession'],flush=True)
    combine(lines,out,folder)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    main(args.cache.resolve(),args.output)
