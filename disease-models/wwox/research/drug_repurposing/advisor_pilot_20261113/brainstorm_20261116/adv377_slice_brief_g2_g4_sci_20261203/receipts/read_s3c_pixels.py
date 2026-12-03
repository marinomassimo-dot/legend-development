"""Graph read of Breton 2021 Supplementary Fig. S3 (PMID 34634460, image3.tiff) by pixel analysis.

Stdlib only. The dumps were made with ImageMagick from image3.tiff (1431 x 801 px):
  panel C: convert 'image3.tiff[0]' -crop 520x340+880+390 +repage -depth 8 txt:-   (crop 520 x 340)
  panel B: convert 'image3.tiff[0]' -crop 520x330+880+10  +repage -depth 8 txt:-   (crop 520 x 330)
Run: python3 -I read_s3c_pixels.py DUMP W H PANEL     (PANEL is B or C)

Calibration found by pixel analysis (crop coordinates):
  panel C: y ticks 2.0, 1.5, 1.0, 0.5 at rows 20, 80.5, 140.5, 201.5 -> value = 1.0 - (y - 140.5) / 121
           x: 40, 50, 100 microamperes at columns 233, 272, 464
  panel B: y ticks 0.5 ... 0.1 mV at rows 35, 88.5, 142, 195.5, 249 -> value = 0.5 - (y - 35) / 535
           x: 5, 10, 40, 50, 100 microamperes at columns 100, 119, 234, 272, 464
A marker centre is the mean row of the rows in which at least 11 pixels of the marker colour lie within
12 columns of the stimulus column (the filled circle is wider than the error bars and dashed lines).
Marker colours: red = baseline (knockout), dark gray (70 to 130) = d-APV, light gray (175 to 215) = washout,
black = wild type. Expected reading error about 0.03 normalised (about 0.015 mV on panel B).
"""
import re
import sys

dump, W, H, panel = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
px = {}
for line in open(dump):
    m = re.match(r'(\d+),(\d+): \((\d+),(\d+),(\d+)', line)
    if m:
        px[(int(m.group(1)), int(m.group(2)))] = (int(m.group(3)), int(m.group(4)), int(m.group(5)))

colours = {
    'red': lambda p: p[0] > 200 and p[1] < 80 and p[2] < 80,
    'dgray': lambda p: abs(p[0] - p[1]) < 12 and abs(p[1] - p[2]) < 12 and 70 <= p[0] <= 130,
    'lgray': lambda p: abs(p[0] - p[1]) < 8 and abs(p[1] - p[2]) < 8 and 175 <= p[0] <= 215,
}
if panel == 'C':
    val = lambda y: 1.0 - (y - 140.5) / 121.0
    cols = {40: 233, 50: 272, 100: 464}
    series = ['red', 'dgray', 'lgray']
    ymax = 248
else:
    val = lambda y: 0.5 - (y - 35) / 535.0
    cols = {5: 100, 10: 119, 40: 234, 50: 272, 100: 464}
    series = ['red']
    ymax = 262


def clusters(rows):
    out, cur = [], [rows[0]]
    for y in rows[1:]:
        if y - cur[-1] <= 1:
            cur.append(y)
        else:
            out.append(cur)
            cur = [y]
    out.append(cur)
    return out


for name in series:
    for uA, xc in cols.items():
        rows = [y for y in range(0, ymax) if sum(1 for x in range(xc - 12, xc + 13) if colours[name](px[(x, y)])) >= 11]
        if not rows:
            print(name, uA, 'uA: no marker rows')
            continue
        big = max(clusters(rows), key=len)
        print('%s %3d uA: marker rows %d to %d, value %.3f' % (name, uA, big[0], big[-1], val(sum(big) / len(big))))
