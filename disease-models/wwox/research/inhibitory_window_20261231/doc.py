"""Exploratory Doc2 paralog analysis. Reuse earlier tested classes and GEO inputs."""
import bulk,sys,tempfile
from pathlib import Path
import numpy as np
from bulk import save
def run(data,out):
    bulk.genes.extend(['DOC2A','DOC2B','SLC17A7','CAMK2A'])
    bulk.ref.update(paralog=['DOC2B'],exc=['SLC17A7','CAMK2A'])
    with tempfile.TemporaryDirectory()as d:
        bulk.run(data,Path(d))
        for filename in ['bulk.tsv','library.tsv','tx.tsv']:
            s=(Path(d)/filename).read_text().splitlines()
            if filename!='library.tsv':s=[s[0]]+[l for l in s[1:]if l.split()[1]in ['DOC2A','DOC2B','SYT7']]
            (out/('doc_'+filename)).write_text('\n'.join(s)+'\n')
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
