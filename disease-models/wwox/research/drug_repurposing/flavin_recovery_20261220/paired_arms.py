"""Descriptive within-figure comparisons from two RTD motor neuron papers.

Reads the original public Fig. 6 JPEG and the second paper's unmodified PDF.
Bar positions from the published axes. No inference from image pixels.
"""
import csv
from hashlib import sha256
from pathlib import Path
from statistics import median
import sys
import pymupdf as pdf


def load_figure(folder, filename, digest):
    source = folder / filename
    if sha256(source.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Check version of {filename}')
    if source.suffix == '.pdf':
        with pdf.open(source) as document:
            ids = [row[0] for row in document[5].get_images() if row[2:4] == (2498,3412)]
            assert len(ids) == 1
            return pdf.Pixmap(document, ids[0])
    return pdf.Pixmap(str(source))


def bars(image, centers, zero, ceiling, scale, offsets, thresholds):
    """First near-white row above the colored bar at several off-center positions."""
    results = []
    for center in centers:
        edges = []
        for off in offsets:
            for t in thresholds:
                for y in range(int(zero)-6, int(ceiling), -1):
                    rgb = image.pixel(center+off,y)
                    if max(rgb)-min(rgb)<=45 and min(rgb)>t:
                        edges.append(y+1)
                        break
        assert len(edges) == len(offsets)*len(thresholds)
        assert max(edges)-min(edges) <= 7
        results.append((zero-median(edges))*scale/(zero-ceiling))
    return results


def row(study, outcome, line, agent, ctrl, baseline, b2, other, pair, pixel):
    # The two nulls answer different questions. On the second scale each
    # component removes its own fraction of the remaining baseline gap.
    add = pair-b2-other+baseline
    remaining = (ctrl-b2)*(ctrl-other)/(ctrl-baseline)
    gap = pair - (ctrl - remaining)
    out = [ctrl,baseline,b2,other,pair,pair-b2,pair-other,pair-max(b2,other),
           add,gap,add-4*pixel,add+4*pixel]
    print(study,outcome,line,agent,*(f'{v:.4f}' for v in out),sep='\t')


def report(folder):
    print('pmid','measure','line','partner','control','untreated','B2','partner_alone','pair',
          'vs_B2','vs_partner','vs_better_single','additive_residual','gap_residual',
          'additive_pixel_min','additive_pixel_max',sep='\t')
    nice = load_figure(folder,'dmm-14-046391-g6.jpg',
                       '30194a5d6ce9f7fbe3c52e2885a02e6d5b442c345b543805d6e37fc912ac7f0f')
    assert (nice.width,nice.height) == (718,1110)
    # Use the earlier LEGEND values for C. Verify correspondence to this source image.
    old = Path(__file__).parent.parent / 'continuous_compounds/riboflavin/neurites.tsv'
    assert sha256(old.read_bytes()).hexdigest() == "b01eea85a3c7f8c58b5c951975c83102800d5df0a3de04092d207bb25fea7c88"
    with old.open() as stream:
        prior = list(csv.DictReader(stream,delimiter='\t'))
    lengths = [float(x['approx_um']) for x in prior]
    fresh = bars(nice,[int(x['bar_center_x']) for x in prior],969.5,794.5,200,[-5,-4,4,5],[210])
    assert max(abs(a-b) for a,b in zip(lengths,fresh)) < 1.2
    relative = bars(nice,[459,488,517,547,576,605,633,662,691],968,794,1.5,[-7,-6,6,7],[200,210])
    for variable,v,pixel in [('neurite_um',lengths,200/175),('TUBB3_ACTB_relative',relative,1.5/174)]:
        for i,k in enumerate([1,5],1):
            row(33468503,variable,i,'NACA',v[0],*v[k:k+4],pixel)
    marioli = load_figure(folder,'PMC7582490.1.pdf',
                          'ad07de2cba1ed7cdfded95197007ec78ba6c63f819aca04504d70a5bec814002')
    for i,zero in enumerate((2174.5,3032.5),1):
        v = bars(marioli,[round(259+52.7*j) for j in range(11)],zero,zero-397,150,
                 [-11,-9,-7,7,9,11],[175,195,220])
        for partner,j in zip(('ascorbate','CoQ10','idebenone','EPI-743'),(3,5,7,9)):
            row(33036493,'neurite_um',i,partner,v[0],v[1],v[2],v[j],v[j+1],150/397)


if __name__ == '__main__':
    report(Path(sys.argv[1]))
