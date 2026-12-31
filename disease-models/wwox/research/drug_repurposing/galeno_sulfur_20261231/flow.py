"""Numerical extraction from the public Danek et al. Figure 8A only.
Usage: python flow.py fncel-16-855161-g008.jpg output_dir
Requires Pillow. No image output or reconstructed individual records.
"""
import csv
import hashlib
from pathlib import Path
from statistics import median, mean
import sys
from PIL import Image

path, out = map(Path, sys.argv[1:])
assert hashlib.sha256(path.read_bytes()).hexdigest() == '9b4175906366d00506eddc83c7e3fdb4633a0c5be055effc69c900f5cb885708'
im = Image.open(path)
assert im.mode == 'RGB'
out.mkdir(parents=True, exist_ok=True)
# Time ticks (0, 100, 200 s) at x=79,366,653.
# 80, 100, 130% at y=368,234,34. Plot ROI excludes axes, text and legend.
cols = range(79,654)
def time(x):
    return (x-79)*200/574


def curves(dark, chroma, blue):
    points = [{}, {}]
    for x in cols:
        cand = [[], []]
        for y in range(90, 325):
            r,g,b = im.getpixel((x,y))
            if max(r,g,b) < dark and max(r,g,b)-min(r,g,b) < chroma:
                cand[0].append(y)
            if b-max(r,g) >= blue and max(r,g) < 198:
                cand[1].append(y)
        for k, rows in enumerate(cand):
            # Reject vertical stimulus guides and separated ambiguous candidates.
            if rows and max(rows)-min(rows) <= 23:
                points[k][x] = median(rows)
    return points


def fill(p, maxgap):
    estimates = dict(p)
    for x, y in zip(list(p), list(p)[1:]):
        if 1 < y-x <= maxgap+1:
            for z in range(x+1,y):
                estimates[z] = p[x]+(p[y]-p[x])*(z-x)/(y-x)
    return estimates


def output(name, header, rows):
    with (out / (name+'.tsv')).open('w', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(header.split())
        for row in rows:
            assert len(row) == len(header.split())
            w.writerow([round(x, 5) if isinstance(x, float) else x for x in row])


def summary(xs):
    return [mean(xs),mean(abs(x-100) for x in xs)]


def blocks():
    yield from [(x,x+20) for x in range(0,200,20)]
    yield from [(0,100),(20,100),(100,200),(110,200),(120,200),(130,200),(0,200)]


coverage, results = [], []
for mode, dark, spread, threshold in [('base',137,49,60),('tight',99,32,90),('loose',164,62,38)]:
    traces = curves(dark,spread,threshold)
    for kind, p in zip(['SFN','control'],traces):
        gaps = [(y-x-1,x,y) for x,y in zip(list(p),list(p)[1:])]
        gap, left, right = max(gaps)
        coverage.append([mode,kind,dark,spread,threshold,len(cols),len(p),min(p),max(p),
                         gap,time(left),time(right),gap*200/574])
    for gap in (0, 6, 12):
        s,c = [fill(p,gap) for p in traces]
        for lo,hi in blocks():
            eligible = [x for x in cols if lo <= time(x) < hi]
            shared = [x for x in eligible if x in s and x in c]
            # One column per horizontal pixel. No inferential test on points.
            def stats(p):
                return summary([100+(234-y)/6.68 for y in (p[x] for x in shared)])
            a,ad = stats(s)
            b,bd = stats(c)
            results.append([mode,gap,lo,hi,len(eligible),len(shared),len(shared)/len(eligible),
                            a,b,a-b,ad,bd,ad-bd])
output('visibility','mode group dark spread blue columns present first last gap_px left_s right_s gap_s',coverage)
output('flow','mode interp_px start_s end_s eligible paired shared mean_SFN mean_C diff abs_SFN abs_C diff_abs',results)
# Measurement check only: small group counts and complete rank separation.
# Two tails, no ties, exchangeable experimental units.
from math import comb
output('resolution','total n1 n2 two_tail_extreme',[[total,k,total-k,2/comb(total,k)]
       for total in range(4,11) for k in range(2,total//2+1)])
