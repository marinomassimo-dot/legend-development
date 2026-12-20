"""Aggregate negative-mode MS1 quality checks for public MetaboLights MTBLS12344.

Read only the 58 mzXML files under FILES/DERIVED_FILES/Negative. Report no
individual intensities or sample labels. A mass match is a putative feature.
"""
from base64 import b64decode
from bisect import bisect_right
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import csv
import math
import sys
import xml.etree.ElementTree as ET
import numpy as np

# Neutral monoisotopic CHNOP formula, remove a proton for [M-H]-.
ATOMS = (12., 1.00782503223, 14.00307400443, 15.99491461957, 30.97376199842)
FORMULAS = {'FMN': (17, 21, 4, 9, 1), 'FAD': (27, 33, 9, 15, 2), 'ADP': (10, 15, 5, 10, 2)}
TARGETS = np.array([sum(v * w for v, w in zip(row, ATOMS)) - 1.007276466621
                    for row in FORMULAS.values()])
CENTER = [589, 589, 721]
PPM = (3, 5, 10)
WIDTH = 20


def parse(path):
    hits = defaultdict(list)
    for _, scan in ET.iterparse(path):
        if scan.tag.rsplit('}', 1)[-1] != 'scan':
            continue
        if scan.get('msLevel') != '1':
            scan.clear()
            continue
        assert scan.get('polarity') == '-'
        stamp = scan.attrib['retentionTime']
        assert stamp.startswith('PT') and stamp.endswith('S')
        time = float(stamp[2:-1])
        peaks = scan.find('{*}peaks')
        assert peaks.get('compressionType') == 'none' and peaks.get('byteOrder') == 'network'
        assert peaks.get('precision') == '64' and peaks.get('contentType') == 'm/z-int'
        arr = np.frombuffer(b64decode(peaks.text or ''), dtype='>f8').reshape(-1, 2)
        assert len(arr) == int(scan.attrib['peaksCount'])
        mz = arr[arr[:, 1] > 0, 0].astype(float)
        assert (np.diff(mz) >= 0).all()
        if len(mz):
            pos = np.searchsorted(mz, TARGETS)
            error = np.minimum(abs(mz[np.minimum(pos, len(mz)-1)] - TARGETS),
                               abs(mz[np.maximum(pos-1, 0)] - TARGETS)) / TARGETS * 1e6
            for i, err in enumerate(error):
                if err <= max(PPM):
                    hits[i].append((time, err))
        scan.clear()
    return hits


def support(times):
    # A separate continuous start per file, plus a shared integer start.
    continuous = False
    starts = set()
    for i, t in enumerate(times):
        if bisect_right(times, t + WIDTH) >= i + 3:
            continuous = True
            starts.update(range(math.ceil(times[i+2] - WIDTH), math.floor(t) + 1))
    return continuous, starts


def group(files):
    counts = Counter()
    overlaps = Counter()
    hashes = []
    for path in files:
        kind = 'pooled_QC' if path.stem.startswith('pooled_') else (
            'blank' if path.stem.startswith('matrix_blank_') else 'study')
        counts[kind] += 1
        hashes.append(sha256(path.read_bytes()).digest())
        ions = parse(path)
        for i, name in enumerate(FORMULAS):
            for ppm in PPM:
                key = (kind, name, ppm)
                times = sorted(t for t, err in ions[i] if err <= ppm)
                near = [t for t in times if abs(t - CENTER[i]) <= WIDTH/2]
                distant = [t for t in times if abs(t - CENTER[i]) > WIDTH/2]
                any_hit, starts = support(times)
                for stat, test in [('any_scan', bool(times)), ('near_one', bool(near)),
                                   ('near_three', len(near) >= 3), ('any_three', any_hit),
                                   ('elsewhere_three', support(distant)[0])]:
                    counts[key, stat] += int(test)
                for start in starts:
                    overlaps[key, start] += 1
    assert [counts[x] for x in ('pooled_QC', 'study', 'blank')] == [12, 40, 6]
    digest = sha256(b"".join(sorted(hashes))).hexdigest()
    if digest != "c75cdc875591d73058d666452694fa3f8753ec88319599c7f84627b43755e49d":
        raise ValueError(f"Check MTBLS12344 source files. Input digest {digest}")
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow('group files candidate mz ppm center_s any_scan near_one near_three any_three elsewhere_three max_shared_three'.split())
    for i, name in enumerate(FORMULAS):
        for ppm in PPM:
            for kind in ('pooled_QC', 'study', 'blank'):
                k = kind, name, ppm
                shared = max((value for (key, _), value in overlaps.items() if key == k), default=0)
                data = [counts[k, s] for s in ('any_scan', 'near_one', 'near_three', 'any_three', 'elsewhere_three')]
                assert data[2] <= shared <= data[3] <= data[0] <= counts[kind]
                out.writerow([kind, counts[kind], name, f'{TARGETS[i]:.6f}', ppm, CENTER[i]] + data + [shared])


if __name__ == '__main__':
    group(sorted(Path(sys.argv[1]).glob('*.mzXML')))
