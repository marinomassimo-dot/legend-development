#!/usr/bin/env python3
"""ADV-672: extract PDF-embedded figures (and 200-dpi renders of the pages that hold them) for documents whose existing extraction is absent or defective.
EXTRACTION ONLY: no image is opened, viewed, captioned or OCR'd; dimensions come from `pdfimages -list`, sizes from the directory entry.
Output goes under <root>/files/figures/PMID<id>/adv672_extract/ (never the repository), with a per-document manifest; a combined metadata manifest is written to <manifest>.
Usage: python3 -I ADV-672_extract.py <repo-root-with-files/> <manifest.tsv> PMID25612104 PMID30361190 ..."""
import os, re, sys, glob, hashlib, subprocess, shutil, csv
ROOT, MAN = sys.argv[1], sys.argv[2]; IDS = sys.argv[3:]
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
rows = []
for d in IDS:
    pm = d[4:]
    pdfs = sorted(glob.glob(f'{ROOT}/files/fulltext/**/*{d}*.pdf', recursive=True) + glob.glob(f'{ROOT}/files/supplement/**/*{d}*/**/*.pdf', recursive=True) + glob.glob(f'{ROOT}/files/supplement/*{d}*.pdf'))
    pdfs = [p for i, p in enumerate(pdfs) if p not in pdfs[:i]]
    out = f'{ROOT}/files/figures/{d}/adv672_extract'; os.makedirs(out, exist_ok=True)
    for pdf in pdfs:
        rel = os.path.relpath(pdf, ROOT); tag = hashlib.md5(rel.encode()).hexdigest()[:6]
        lst = subprocess.run(['pdfimages', '-list', pdf], capture_output=True).stdout.decode('utf8', 'ignore').splitlines()[2:]
        keep = {}; pages = set()
        for l in lst:
            c = l.split()
            if len(c) > 4 and c[2] == 'image' and int(c[3]) >= 200 and int(c[4]) >= 200: keep[(int(c[0]), int(c[1]))] = (int(c[3]), int(c[4])); pages.add(int(c[0]))
        tmp = os.path.join(out, f'_tmp_{tag}'); os.makedirs(tmp, exist_ok=True)
        subprocess.run(['pdfimages', '-png', '-p', pdf, os.path.join(tmp, 'x')], capture_output=True)
        for f in sorted(os.listdir(tmp)):
            m = re.match(r'x-(\d+)-(\d+)\.png$', f)
            if not m: continue
            pg, num = int(m.group(1)), int(m.group(2))
            if (pg, num) in keep:
                dst = os.path.join(out, f'embedded_{tag}_p{pg:03d}_obj{num:03d}.png'); shutil.move(os.path.join(tmp, f), dst)
                rows.append((d, rel, 'pdfimages-embedded', f'page {pg} object {num}', os.path.relpath(dst, ROOT), os.path.getsize(dst), '%dx%d' % keep[(pg, num)], sha(dst)))
        shutil.rmtree(tmp)
        for pg in sorted(pages):
            pre = os.path.join(out, f'page_{tag}_p{pg:03d}_200dpi')
            subprocess.run(['pdftoppm', '-r', '200', '-png', '-f', str(pg), '-l', str(pg), '-singlefile', pdf, pre], capture_output=True)
            if os.path.exists(pre + '.png'):
                rows.append((d, rel, 'pdftoppm-page-render-200dpi', f'page {pg}', os.path.relpath(pre + '.png', ROOT), os.path.getsize(pre + '.png'), '', sha(pre + '.png')))
        if not keep: rows.append((d, rel, 'NONE: no embedded image >= 200x200 px (scanned or text-only PDF)', '', '', 0, '', ''))
    with open(os.path.join(out, 'manifest.tsv'), 'w') as o:
        o.write('doc\tsource_pdf\troute\tobject\tfile\tbytes\tpixels\tsha256_16\n')
        for r in rows:
            if r[0] == d: o.write('\t'.join(map(str, r)) + '\n')
with open(MAN, 'w') as o:
    o.write('doc\tsource_pdf\troute\tobject\tfile\tbytes\tpixels\tsha256_16\n')
    for r in rows: o.write('\t'.join(map(str, r)) + '\n')
print(len(rows), 'manifest rows;', sum(1 for r in rows if r[2] == 'pdfimages-embedded'), 'embedded objects;', sum(1 for r in rows if r[2].startswith('pdftoppm')), 'page renders')
