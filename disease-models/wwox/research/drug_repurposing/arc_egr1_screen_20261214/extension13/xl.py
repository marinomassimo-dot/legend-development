"""Read selected cells from public GEO xlsx files with the Python standard library."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile


def extract(accession, i=1):
    path, = Path.cwd().glob(accession + '*.xlsx')
    ns = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    with zipfile.ZipFile(path) as book:
        strings = []
        if 'xl/sharedStrings.xml' in book.namelist():
            strings = [''.join(x.itertext()) for x in ET.fromstring(book.read('xl/sharedStrings.xml'))]
        with book.open(f'xl/worksheets/sheet{i}.xml') as sheet:
            for _, row in ET.iterparse(sheet):
                if row.tag != ns + 'row':
                    continue
                line = {}
                for cell in row.iter(ns + 'c'):
                    kind = cell.get('t')
                    key = re.sub(r'\d', '', cell.get('r'))
                    v = cell.findtext(ns + 'v')
                    if kind == 's':
                        v = strings[int(v)]
                    elif kind == 'inlineStr':
                        v = ''.join(cell.itertext())
                    line[key] = v
                yield line
                row.clear()
