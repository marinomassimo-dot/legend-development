rows = {
    'MBP+ myelinated fibres %': (27.5, 16.2, 23.3),
    'myelinated axons per FOV': (531.7, 422.1, 570.8),
    'g-ratio': (0.851, 0.882, 0.854),
    'NG2+ cells/mm2': (29.8, 72.5, 49.4),
    'social interaction s': (71.7, 49.1, 72.7),
}
for k, (c, v, t) in rows.items():
    print(k, 'deficit', round(abs(c - v), 3), 'restored', round(abs(t - v), 3),
          'frac %.1f%%' % (100 * abs(t - v) / abs(c - v)))
print('axons g-ratio total', 183 + 154 + 159)
print('behaviour mice total', 25 + 21 + 19)
