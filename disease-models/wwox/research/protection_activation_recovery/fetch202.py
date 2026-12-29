"""Fetch only the published figure for auditing chart coordinates.
The optional workbook is accessible through the manuscript link when the hosting
site offers the numerical file. No workbook data enter the calculations.
"""
import hashlib,sys,requests
from pathlib import Path
url='https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d354/10276203/27ba55a79119/nihms-1904657-f0006.jpg'
sheet='https://pmc.ncbi.nlm.nih.gov/articles/instance/10276203/bin/NIHMS1904657-supplement-Data_File_s1.xlsx'
sha='c25c62d680a640f3f9ab6a0f569c26e14d77d494dcf3fbc46075060550501708'
def fig(d):
    p=d/'figure6_202.jpg'
    if not p.exists():
        r=requests.get(url,timeout=35)
        r.raise_for_status()
        assert hashlib.sha256(r.content).hexdigest()==sha
        p.write_bytes(r.content)
    assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
if __name__=='__main__':fig(Path(sys.argv[1]))
