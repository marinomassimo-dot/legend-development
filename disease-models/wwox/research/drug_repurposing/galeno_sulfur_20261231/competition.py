"""Public Clulow et al. supplementary tables only. Requires openpyxl and pdftotext.
Arguments S001.pdf S002.xlsx S003.xlsx output_dir. Reads numerical fields and labels.
"""
import csv
from collections import defaultdict
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import openpyxl

pdf, b1, b2, out = map(Path, sys.argv[1:])
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in (pdf,b1,b2)] == [
    'e8fb57ea1b015b4564d98d6e4b714a5b858b2aae134ef665442b1f58387ee009',
    'c3dc9d951e94ec200bbc2b71a2c1ebf24c1208fbe3854e30d38e6b7a0c01a52d',
    '7b9c54adb4c89a40142972466c43ebd1a93fd8b8e16899f1fc281facd5d553b6']
out.mkdir(exist_ok=True,parents=True)
families = {'creatine':'CKB CKM CKMT1A CKMT1B CKMT2 SLC6A8 GATM GAMT',
            'sulfur':'GCLC GCLM GSS GSR GPX1 GPX4 SLC7A11 SLC1A1',
            'reference':'KEAP1 GAPDH', 'posthoc':'CKMT1 CARS CARS1 CARS2 VDAC1'}
txt = subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True)
s3, s4 = re.split(r'(?m)^2\.4 +Supporting Table S4\.',txt)[-2:]
s3 = re.split(r'(?m)^2\.3 +Supporting Table S3\.',s3)[-1]
s4 = s4[:re.search(r'(?m)^411 +ZW10 .*$',s4).end()]
with (out/'targets.tsv').open('w',newline='') as f:
    w = csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('line family symbol label_sequences label_gene_unambig selected_table number confidence conserved log2QS_5 log2QS_25 log2QS_100'.split())
    for name,p,section,s,expected in [('MCF7',b1,s3,3,289),('MDA-MB-231',b2,s4,4,411)]:
        sheet = openpyxl.load_workbook(p,read_only=True,data_only=True).active
        rows = sheet.iter_rows(min_row=11,values_only=True)
        header = next(rows)
        assert [header[j] for j in (0,13,53,54)]==['Sequence','Gene Names','Reverse','Contaminant']
        labels = defaultdict(set)
        single = defaultdict(set)
        unknown = set()
        for row in rows:
            if row[53] or row[54] or not row[13]:
                continue
            if not isinstance(row[13],str):
                unknown.add(str(row[13]))
                continue
            names = set(row[13].split(';'))
            for gene in names:
                labels[gene].add(row[0])
                if len(names)==1:
                    single[gene].add(row[0])
        print(name, 'non-string gene labels', len(unknown), sorted(unknown)[:3])
        calls = [r for r in section.splitlines() if re.search(r'\b(High|Medium) +[YN] +',r)]
        assert [int(r.split()[0]) for r in calls] == list(range(1,expected+1))
        print(name,'published table',expected,'parsed classification rows',len(calls))
        for family,genes in families.items():
            for gene in genes.split():
                matched = [r for r in section.splitlines() if re.search(r'(?<![A-Za-z0-9_])'+gene+r'(?![A-Za-z0-9_])',r)]
                entries = []
                for r in matched:
                    x = r.split()
                    assert x[0].isdigit() and gene in x[1].split(';') and x[-5] in ('High','Medium'),r
                    entries.append([x[0],*x[-5:]])
                if not entries:
                    entries = [['NA','not_listed','NA','NA','NA','NA']]
                for row in entries:
                    w.writerow([name,family,gene,len(labels[gene]),len(single[gene]),'S'+str(s),*row])
