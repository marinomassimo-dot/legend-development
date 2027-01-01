// All map positions and groups are navigation aids. Only edges in the source graph carry relations.
const navigatorMap = (() => {
  const canvas = el('nv-svg'),
    side = el('nv-context'),
    results = el('nv-results');
  const palette = ['#18786c', '#ac6035', '#7463a1', '#3c76a0', '#947121', '#ad536b', '#586860'];
  const families = [
    [
      'Compounds and interventions',
      [
        'compound',
        'compound comparison',
        'private ranked compound',
        'private working rank',
        'intervento',
        'intervention card',
      ],
    ],
    [
      'Models and mechanisms',
      ['working_model', 'meccanismo', 'experimental context', 'osservazione WWOX', 'evidence chain'],
    ],
    [
      'Claims',
      ['drug assertions', 'disease assertions', 'claim_registry', 'relation candidate', 'curator annotation'],
    ],
    [
      'Studies and passages',
      [
        'classified finding',
        'source locator',
        'paper evidence',
        'paper_registry',
        'bibliographic reference',
        'evidenza',
        'literature_tracking_log',
        'full_text_queue',
      ],
    ],
    [
      'Questions and research',
      [
        'open question',
        'research need',
        'research strand',
        'investigation',
        'research topic',
        'portfolio source',
        'research portfolio',
        'reviewed correction',
        'discovery_ledger',
        'dismissal_ledger',
        'esperimento',
        'bisogno',
        'endpoint comparison',
      ],
    ],
    [
      'Dossiers and documents',
      [
        'compound dossier',
        'dossier section',
        'source document',
        'research section',
        'private dossier reference',
        'research record',
      ],
    ],
    ['Tools and other records', []],
  ];
  const signs = {
    INCREASE: '↑ Increase',
    DECREASE: '↓ Decrease',
    NO_CHANGE: '= Unchanged',
    UNKNOWN: '? Unknown direction',
  };
  const familyIndex = new Map(families.flatMap(([_, kinds], i) => kinds.map((k) => [k, i])));
  const groupNames = { biology: [...domains.map((d) => d[1]), 'Other topics'], kind: families.map((f) => f[0]) };
  const records = new Map(),
    layers = new Map(),
    loopCache = new Map();
  const pageSize = 8;
  let lens = 'biology',
    view = 'atlas',
    current = '',
    group = null,
    bridge = null,
    inspected = null;
  let cycle = null,
    loopList = null,
    slice = 0,
    sidePage = 0,
    filter = 'all',
    trail = [];
  const compareIds = (a, b) => g.nodes[a].label.localeCompare(g.nodes[b].label) || a.localeCompare(b);
  for (const { n, title } of indexed) {
    const tags = domains.map((d, i) => (d[2].test(title) ? i : -1)).filter((i) => i >= 0);
    records.set(n.id, {
      biology: tags.length ? tags : [domains.length],
      kind: [familyIndex.get(n.kind) ?? families.length - 1],
    });
  }
  function layer() {
    if (layers.has(lens)) return layers.get(lens);
    const groups = groupNames[lens].map((name, i) => ({ name, i, ids: [] }));
    for (const n of all) for (const i of records.get(n.id)[lens]) groups[i].ids.push(n.id);
    for (const c of groups) c.ids.sort(compareIds);
    const pairs = new Map();
    for (const e of edges) {
      const source = records.get(e.a),
        target = records.get(e.b);
      if (!source || !target || e.a === e.b) continue;
      const touched = new Set();
      for (const a of source[lens])
        for (const b of target[lens]) {
          if (a === b) continue;
          const key = Math.min(a, b) + '/' + Math.max(a, b);
          if (touched.has(key)) continue;
          touched.add(key);
          if (!pairs.has(key)) pairs.set(key, []);
          pairs.get(key).push(e);
        }
    }
    const result = { groups, pairs };
    layers.set(lens, result);
    return result;
  }
  const clearChoice = () => {
    group = null;
    bridge = null;
    inspected = null;
    cycle = null;
    loopList = null;
    slice = 0;
    sidePage = 0;
  };
  const color = (id) => palette[records.get(id)[lens][0]];
  const effect = (id) => signs[g.nodes[id].details?.direction] || '';
  function mapLabel(n, relativeTo = '') {
    const d = n.details || {};
    if (n.kind === 'private working rank' && d.goal && d.scenario) {
      const goal = { crisi: 'Epilepsy', sviluppo: 'Development' }[d.goal] || d.goal;
      const scenario =
        { base: 'base', meccanismo_preclinico: 'mechanism', accesso_e_fattibilita: 'access' }[d.scenario] ||
        d.scenario;
      return (relativeTo === n.label ? '' : n.label + ' · ') + goal + ' · ' + scenario;
    }
    if (
      ['source document', 'private dossier reference', 'compound dossier'].includes(n.kind) &&
      (n.label.includes('/') || /^(README|DECISIONE)\.md$/i.test(n.label))
    ) {
      const path = (n.path || n.label).split('/');
      const name = path.at(-1) || n.label;
      let stem = /^(README|DECISIONE)\.md$/i.test(name) ? path.at(-2) || name : name;
      stem = stem
        .replace(/\.[a-z0-9]+$/i, '')
        .replace(/_20\d{6}$/, '')
        .replace(/[_-]/g, ' ');
      if (relativeTo && stem.toLowerCase().startsWith(relativeTo.toLowerCase() + ' '))
        stem = stem.slice(relativeTo.length + 1);
      return stem || n.label;
    }
    return n.label;
  }
  function typeLabel(n) {
    if (n.kind === 'private working rank') return 'Rank ' + (n.details.rank || '–');
    return (
      {
        'private ranked compound': 'SCI_CODEX compound',
        'private dossier reference': 'Lab dossier',
        'compound dossier': 'Dossier',
        'source document': 'Document',
        'research strand': 'Research strand',
        'paper evidence': 'Study record',
        'source locator': 'Source passage',
        'experimental context': 'Experimental context',
        'drug assertions': 'Compound claim',
        'disease assertions': 'Disease claim',
        'compound comparison': 'Compound comparison',
      }[n.kind] || displayTerm(n.kind)
    );
  }
  const edgeMark = (e) =>
    ({
      contradicts: '! Contrary evidence',
      qualifies: '≈ Limitation',
      'declared evidence': 'Cited evidence',
      'working evaluation of': 'Evaluation of',
      'catalogued dossier association': 'Associated dossier',
      'dossier evidence': 'Dossier source',
      'located in paper': 'Passage in',
      'same registered name': 'Same registered name',
      'listed under': 'Classified in',
      'PMID mentioned': 'PMID cited',
      'extracted from': 'Extracted from',
      inferenza: 'Inference',
      associazione: 'Association',
      'navigation only': 'Navigation link',
    })[e.r] || displayTerm(e.r);
  const edgeColor = (e) =>
    ({ contradicts: '#a13f40', qualifies: '#915f20', inferenza: '#725a96', associazione: '#387d88' })[e.r] ||
    '#73847a';
  function action(label, handler, box = side) {
    const b = make('button', label);
    b.type = 'button';
    b.onclick = handler;
    box.append(b);
    return b;
  }
  function row(box, label, detail, handler, tint) {
    const b = action('', handler, box);
    b.className = 'nv-row';
    if (tint) {
      const dot = make('span', '');
      dot.className = 'nv-dot';
      dot.style.background = tint;
      b.append(dot);
    }
    b.append(document.createTextNode(label));
    if (detail) b.append(make('small', detail));
    return b;
  }
  function pick(id) {
    const keyboardFocus =
      document.activeElement?.matches(':focus-visible') && el('navigator').contains(document.activeElement);
    el('nv-search').value = '';
    results.replaceChildren();
    show(id);
    if (keyboardFocus) canvas.querySelector('[data-center]')?.focus({ preventScroll: true });
  }
  function control(shape, label, handler) {
    const group = svg('g', { role: 'button', tabindex: 0, 'aria-label': label });
    const title = svg('title');
    title.textContent = label;
    group.append(title, ...shape);
    group.onclick = handler;
    group.onkeydown = (ev) => {
      if (ev.key === 'Enter' || ev.key === ' ') {
        ev.preventDefault();
        handler();
      }
    };
    return group;
  }
  function textAt(x, y, text, cls = 'nv-label') {
    const t = svg('text', { x, y, class: cls, 'text-anchor': 'middle', 'pointer-events': 'none' });
    t.textContent = text;
    return t;
  }
  function short(s, n) {
    return s.length > n ? s.slice(0, n - 1) + '…' : s;
  }
  function pager(box, count, page, set, size = pageSize) {
    if (count <= size) return;
    const band = make('div', '');
    band.className = 'nv-nav';
    box.append(band);
    action('←', () => set(page - 1), band).setAttribute('aria-label', 'Previous page');
    band.lastChild.disabled = page === 0;
    band.append(make('small', page * size + 1 + '–' + Math.min((page + 1) * size, count) + ' / ' + count));
    action('→', () => set(page + 1), band).setAttribute('aria-label', 'Next page');
    band.lastChild.disabled = (page + 1) * size >= count;
  }
  function nodeRow(box, id, detail = '') {
    const n = g.nodes[id];
    return row(
      box,
      mapLabel(n),
      [effect(id), detail || typeLabel(n)].filter(Boolean).join(' · '),
      () => pick(id),
      color(id),
    );
  }
  function edgeDetail(e) {
    side.append(make('h3', edgeMark(e)));
    nodeRow(side, e.a, 'Source node');
    nodeRow(side, e.b, 'Target node');
    side.append(
      make('p', 'Recorded relationship: ' + displayTerm(e.r)),
      make('p', 'Source: ' + (e.basis || 'unspecified')),
    );
    const ref =
      /^(disease-models\/[^#:]+?|framework\/[^#:]+?|ledger\/[^#:]+?)\.(md|jsonl?|tsv|csv|py)(?=[:#]|$)(?:[:#]L?(\d+))?/.exec(
        e.basis,
      );
    if (ref && !ref[1].split('/').includes('..')) {
      const file = ref[1] + '.' + ref[2];
      const link = make('a', ref[3] ? 'Open source at line ' + ref[3] : 'Open source document');
      link.href =
        'https://github.com/marinomassimo-dot/legend-development/blob/' +
        g.commit +
        '/' +
        file.split('/').map(encodeURIComponent).join('/') +
        (ref[3] ? '#L' + ref[3] : '');
      link.target = '_blank';
      link.rel = 'noopener';
      side.append(link);
    }
    if (e.note) side.append(make('p', e.note));
  }
  function edgeRow(box, e) {
    row(
      box,
      edgeMark(e),
      g.nodes[e.a].label + ' → ' + g.nodes[e.b].label,
      () => {
        inspected = e;
        render();
      },
      edgeColor(e),
    );
  }
  function enterGroup(i) {
    signedView = '';
    group = i;
    bridge = null;
    inspected = null;
    sidePage = 0;
    render();
  }
  function enterBridge(key) {
    signedView = '';
    bridge = key;
    group = null;
    inspected = null;
    sidePage = 0;
    drawOverview();
    renderSide();
  }
  const mobile = window.matchMedia('(max-width:600px)');
  function drawOverview() {
    const { groups, pairs } = layer(),
      narrow = mobile.matches;
    const width = narrow ? 390 : 840,
      height = narrow ? 500 : 454;
    const coordinates = narrow
      ? [
          [98, 71],
          [292, 72],
          [185, 176],
          [65, 263],
          [306, 271],
          [114, 397],
          [289, 419],
        ]
      : [
          [144, 98],
          [422, 64],
          [695, 107],
          [271, 232],
          [550, 243],
          [138, 366],
          [702, 365],
        ];
    canvas.replaceChildren();
    canvas.setAttribute('viewBox', '0 0 ' + width + ' ' + height);
    canvas.setAttribute('aria-label', 'Overview by ' + el('nv-lens').selectedOptions[0].textContent);
    const focus = current ? records.get(current)[lens] : [];
    for (const [key, items] of pairs) {
      const [a, b] = key.split('/').map(Number),
        [x1, y1] = coordinates[a],
        [x2, y2] = coordinates[b];
      const strong = key === bridge || group === a || group === b;
      const d = 'M' + x1 + ' ' + y1 + ' L' + x2 + ' ' + y2;
      const line = svg('path', {
        d,
        fill: 'none',
        stroke: strong ? '#2a5d50' : '#9baea2',
        opacity: strong ? 0.94 : 0.53,
        'stroke-width': strong ? 3 : Math.min(3, 0.6 + Math.log10(items.length + 1) * 0.48),
      });
      canvas.append(
        control(
          [line, svg('path', { d, class: 'nv-hit' })],
          groups[a].name + ' ↔ ' + groups[b].name + ' · ' + items.length + ' relationships',
          () => enterBridge(key),
        ),
      );
    }
    for (const c of groups) {
      const [x, y] = coordinates[c.i],
        tint = palette[c.i],
        active = group === c.i,
        here = focus.includes(c.i);
      const r = (narrow ? 20 : 26) + Math.min(narrow ? 13 : 19, Math.log10(c.ids.length + 1) * (narrow ? 3 : 4)),
        shapes = [
          svg('circle', { cx: x, cy: y, r: r + 10, fill: tint, 'fill-opacity': 0.09 }),
          svg('circle', {
            cx: x,
            cy: y,
            r,
            fill: '#f7f9f3',
            stroke: tint,
            'stroke-width': active || here ? 3 : 1.5,
            'stroke-dasharray': here ? '4 2' : 'none',
            class: 'nv-outline',
          }),
        ];
      const lines = wrap(c.name, narrow ? 133 : 210, 2);
      for (const [i, label] of lines.entries()) shapes.push(textAt(x, y + r + 16 + i * 15, label));
      shapes.push(
        textAt(
          x,
          y + r + 17 + lines.length * 15,
          (here ? '● You are here · ' : '') + c.ids.length.toLocaleString('en') + ' record',
          'nv-small',
        ),
      );
      canvas.append(
        control(shapes, c.name + ' · ' + c.ids.length + ' record' + (here ? ' · current position' : ''), () =>
          enterGroup(c.i),
        ),
      );
      // The dots are real, independently selectable records. Sampling spans the alphabetical index.
      const count = Math.min(narrow ? 12 : 21, c.ids.length);
      for (let i = 0; i < count; i++) {
        const id = c.ids[Math.floor(((i + 0.5) * c.ids.length) / count)],
          angle = 2.4 * i,
          dist = (r - 6) * Math.sqrt((i + 0.5) / count);
        const dot = svg('circle', {
          cx: x + Math.cos(angle) * dist,
          cy: y + Math.sin(angle) * dist,
          r: 2 + Math.min(2.2, Math.log1p((adjacency.get(id) || []).length) * 0.55),
          fill: tint,
          stroke: '#fff',
          'stroke-width': 0.45,
        });
        const sample = control([dot], g.nodes[id].label + ' · ' + c.name, () => pick(id));
        // Keyboard access to the full group is provided by its labelled button and list.
        sample.setAttribute('tabindex', -1);
        canvas.append(sample);
      }
    }
    el('nv-key').textContent =
      (lens === 'biology'
        ? 'Domains are matched in the title. A record can appear in more than one domain. '
        : 'Groups are organized by record type. ') +
      'Open a dot to see its record. Lines combine recorded connections between groups.';
  }
  function groupPageSize() {
    return mobile.matches ? 6 : 8;
  }
  function drawGroup() {
    const c = layer().groups[group],
      narrow = mobile.matches,
      size = groupPageSize();
    sidePage = Math.min(sidePage, Math.max(0, Math.ceil(c.ids.length / size) - 1));
    const ids = c.ids.slice(sidePage * size, (sidePage + 1) * size),
      positions = new Map();
    const w = narrow ? 390 : 840,
      h = narrow ? 510 : 454;
    canvas.replaceChildren();
    canvas.setAttribute('viewBox', '0 0 ' + w + ' ' + h);
    canvas.setAttribute('aria-label', 'Records in ' + c.name);
    canvas.append(
      svg('ellipse', {
        cx: w / 2,
        cy: h / 2,
        rx: w * 0.38,
        ry: h * 0.4,
        fill: palette[group],
        'fill-opacity': 0.055,
        stroke: palette[group],
        'stroke-opacity': 0.46,
        'stroke-dasharray': '5 6',
      }),
    );
    ids.forEach((id, i) => {
      const angle = -Math.PI / 2 + (2 * Math.PI * i) / ids.length;
      positions.set(id, [w / 2 + Math.cos(angle) * w * 0.31, h / 2 + Math.sin(angle) * h * 0.32]);
    });
    for (const [id, [x, y]] of positions) {
      for (const e of adjacency.get(id) || []) {
        if (e.dir !== 'out' || e.b === id || !positions.has(e.b)) continue;
        const [u, v] = positions.get(e.b),
          d = 'M' + x + ' ' + y + ' L' + u + ' ' + v;
        canvas.append(
          control(
            [svg('path', { d, stroke: edgeColor(e), 'stroke-width': 1.7 }), svg('path', { d, class: 'nv-hit' })],
            edgeMark(e) + ' · ' + g.nodes[e.a].label + ' → ' + g.nodes[e.b].label,
            () => {
              inspected = e;
              renderSide();
            },
          ),
        );
      }
    }
    for (const [id, [x, y]] of positions) {
      const n = g.nodes[id],
        here = id === current,
        tint = palette[group];
      const shapes = [
        svg('circle', { cx: x, cy: y, r: here ? 15 : 10, fill: tint, stroke: 'white', 'stroke-width': 2 }),
      ];
      const lines = wrap(mapLabel(n), narrow ? 107 : 170, 2);
      lines.forEach((s, i) => shapes.push(textAt(x, y + 24 + i * 14, s)));
      if (effect(id) || here)
        shapes.push(textAt(x, y + 25 + lines.length * 14, (here ? '● You are here ' : '') + effect(id), 'nv-small'));
      canvas.append(control(shapes, n.label + ' · ' + n.kind, () => pick(id)));
    }
    const lines = wrap(c.name, narrow ? 135 : 195, 2);
    lines.forEach((s, i) => canvas.append(textAt(w / 2, h / 2 + i * 16, s)));
    el('nv-key').textContent =
      ids.length +
      ' records out of ' +
      c.ids.length.toLocaleString('en') +
      ' in this group. Lines show recorded relationships. Change pages to see more records.';
  }
  function neighborhood(id) {
    const near = new Map();
    for (const e of adjacency.get(id) || []) {
      if (e.dst === id) continue;
      if (!near.has(e.dst)) near.set(e.dst, []);
      near.get(e.dst).push(e);
    }
    const buckets = groupNames[lens].map(() => []);
    for (const [to, connections] of near) {
      const match =
        filter === 'all' ||
        (filter === 'effect' && ['INCREASE', 'DECREASE', 'NO_CHANGE'].includes(g.nodes[to].details?.direction)) ||
        (filter === 'contrast' && connections.some((e) => e.r === 'qualifies' || e.r === 'contradicts')) ||
        connections.some((e) => e.dir === filter);
      if (match) buckets[records.get(to)[lens][0]].push(to);
    }
    for (const ids of buckets) ids.sort(compareIds);
    const ids = [];
    for (let i = 0; buckets.some((b) => b.length > i); i++)
      for (const bucket of buckets) if (bucket[i]) ids.push(bucket[i]);
    return { near, ids };
  }
  // Only explicit directed edges count. Bound the search and state its limits in the interface.
  function loops(id) {
    if (loopCache.has(id)) return loopCache.get(id);
    const found = [],
      queue = [[id, []]],
      seen = new Set([id]);
    let scanned = 0,
      pos = 0;
    while (pos < queue.length && scanned < 30000 && found.length < 6) {
      const [at, path] = queue[pos++];
      for (const e of adjacency.get(at) || []) {
        if (++scanned > 30000) break;
        if (e.dir !== 'out') continue;
        const next = [...path, e];
        if (e.b === id) {
          found.push(next);
          if (found.length === 6) break;
        } else if (next.length < 4 && !seen.has(e.b)) {
          seen.add(e.b);
          queue.push([e.b, next]);
        }
      }
    }
    const report = { found, limited: scanned >= 30000 || found.length === 6 };
    loopCache.set(id, report);
    return report;
  }
  function drawLocal() {
    const { near, ids } = neighborhood(current),
      narrow = mobile.matches;
    const w = narrow ? 390 : 840,
      h = narrow ? 510 : 456,
      cx = w / 2,
      cy = h / 2;
    const npage = narrow ? 6 : pageSize;
    slice = Math.min(slice, Math.max(0, Math.ceil(ids.length / npage) - 1));
    const peers = cycle
      ? [...new Set(cycle.flatMap((e) => [e.a, e.b]))].filter((id) => id !== current)
      : ids.slice(slice * npage, (slice + 1) * npage);
    const points = new Map([[current, [cx, cy]]]);
    peers.forEach((id, i) => {
      const t = -Math.PI / 2 + (2 * Math.PI * i) / peers.length;
      points.set(id, [cx + Math.cos(t) * w * (narrow ? 0.32 : 0.34), cy + Math.sin(t) * h * 0.32]);
    });
    const ring = new Set(points.keys());
    const expanded = !cycle && branches.size ? drawBranches(points, w, h + 24) : null;
    canvas.classList.toggle('nv-expanded', Boolean(expanded));
    canvas.replaceChildren();
    canvas.setAttribute('viewBox', '0 0 ' + w + ' ' + (expanded?.height || h));
    canvas.setAttribute('aria-label', 'Around ' + g.nodes[current].label);
    const defs = svg('defs');
    const marker = svg('marker', {
      id: 'nv-arrow',
      viewBox: '0 0 8 8',
      refX: 7,
      refY: 4,
      markerWidth: 6,
      markerHeight: 6,
      orient: 'auto',
    });
    marker.append(svg('path', { d: 'M0 0L8 4L0 8Z', fill: '#536d61' }));
    defs.append(marker);
    canvas.append(defs);
    if (expanded) {
      canvas.append(svg('path', { d: 'M20 ' + h + 'H' + (w - 20), stroke: '#c7d6c9' }));
      canvas.append(textAt(cx, h + 17, 'Open branches', 'nv-small'));
    }
    canvas.append(
      svg('ellipse', {
        cx,
        cy,
        rx: w * 0.34,
        ry: h * 0.32,
        fill: 'none',
        stroke: '#c7d6c9',
        'stroke-dasharray': '3 7',
      }),
    );
    const drawn = new Map(),
      bundles = new Map();
    for (const from of points.keys())
      for (const e of adjacency.get(from) || []) {
        if (e.dir !== 'out' || !points.has(e.b) || drawn.has(e.i)) continue;
        if (cycle && !cycle.some((step) => step.i === e.i)) continue;
        const onRing = ring.has(e.a) && ring.has(e.b);
        const inBranch = expanded?.pairs.get(e.a)?.has(e.b) || expanded?.pairs.get(e.b)?.has(e.a);
        if (!onRing && !inBranch) continue;
        if (!cycle && filter !== 'all' && (e.a === current || e.b === current)) {
          if (!inBranch && ((filter === 'out' && e.a !== current) || (filter === 'in' && e.b !== current))) continue;
          if (!inBranch && filter === 'contrast' && !['contradicts', 'qualifies'].includes(e.r)) continue;
        }
        drawn.set(e.i, e);
        const key = JSON.stringify([e.a, e.b]);
        if (!bundles.has(key)) bundles.set(key, []);
        bundles.get(key).push(e);
      }
    for (const bundle of bundles.values()) {
      const e = ordered(bundle)[0],
        [x, y] = points.get(e.a),
        [u, v] = points.get(e.b);
      const len = Math.hypot(u - x, v - y) || 1,
        dx = (u - x) / len,
        dy = (v - y) / len;
      const bend = e.a === e.b ? 0 : bundles.has(JSON.stringify([e.b, e.a])) ? 23 : 0;
      const d =
        e.a === e.b
          ? 'M' +
            (x + 8) +
            ' ' +
            (y - 12) +
            ' C' +
            (x + 53) +
            ' ' +
            (y - 73) +
            ' ' +
            (x - 53) +
            ' ' +
            (y - 73) +
            ' ' +
            (x - 8) +
            ' ' +
            (y - 12)
          : 'M' +
            (x + dx * 20) +
            ' ' +
            (y + dy * 20) +
            ' Q' +
            ((x + u) / 2 - dy * bend) +
            ' ' +
            ((y + v) / 2 + dx * bend) +
            ' ' +
            (u - dx * 20) +
            ' ' +
            (v - dy * 20);
      const special = ['contradicts', 'qualifies', 'inferenza', 'associazione'].includes(e.r);
      const shapes = [
        svg('path', {
          d,
          fill: 'none',
          stroke: edgeColor(e),
          'stroke-width': special || cycle ? 2.7 : 1.6,
          'stroke-dasharray': e.r === 'inferenza' ? '6 4' : 'none',
          'marker-end': 'url(#nv-arrow)',
        }),
        svg('path', { d, class: 'nv-hit' }),
      ];
      const symbol = { contradicts: '!', qualifies: '≈', inferenza: '?', associazione: '↔' }[e.r];
      const mark = symbol || (!narrow && bundles.size <= 10 ? short(edgeMark(e), 20) : '');
      if (mark || bundle.length > 1) {
        // Give the current record and its label room beside the spokes.
        const t = e.a === current ? 0.64 : e.b === current ? 0.36 : 0.5;
        const labelX = x + (u - x) * t - dy * bend * 2 * t * (1 - t);
        const labelY = y + (v - y) * t + dx * bend * 2 * t * (1 - t);
        shapes.push(
          textAt(labelX, labelY - 5, (mark || '') + (bundle.length > 1 ? ' ×' + bundle.length : ''), 'nv-small'),
        );
      }
      canvas.append(
        control(
          shapes,
          bundle.map((v) => g.nodes[v.a].label + ' → ' + edgeMark(v) + ' → ' + g.nodes[v.b].label).join(' / '),
          () => {
            inspected = bundle;
            renderSide();
          },
        ),
      );
    }
    for (const [id, [x, y]] of points) {
      const n = g.nodes[id],
        tint = color(id),
        here = id === current,
        r = here ? 19 : 12;
      const shapes = [
        svg('circle', { cx: x, cy: y, r: r + 6, fill: tint, 'fill-opacity': here ? 0.19 : 0.1 }),
        svg('circle', {
          cx: x,
          cy: y,
          r,
          fill: here ? tint : '#fff',
          stroke: tint,
          'stroke-width': 2.4,
          class: 'nv-outline',
        }),
      ];
      if (here) shapes.push(svg('circle', { cx: x, cy: y, r: 4, fill: '#fff' }));
      const lineWidth = narrow ? 100 : 165,
        lines = wrap(mapLabel(n, here ? '' : g.nodes[current].label), lineWidth, 2);
      for (const [j, s] of lines.entries()) shapes.push(textAt(x, y + r + 17 + j * 14, s));
      const below = [here ? '● You are here' : '', effect(id) || typeLabel(n)].filter(Boolean).join(' · ');
      if (below) shapes.push(textAt(x, y + r + 18 + lines.length * 14, below, 'nv-small'));
      const point = control(
        shapes,
        (here ? 'Current position · ' : '') + n.label + ' · ' + n.kind + (effect(id) ? ' · ' + effect(id) : ''),
        () => {
          if (here) {
            inspected = null;
            renderSide();
          } else pick(id);
        },
      );
      point.setAttribute('data-map-node', id);
      if (here) point.setAttribute('data-center', '');
      canvas.append(point);
      if (!cycle && !here && branchNeighbors(id).length) {
        const opened = branches.has(id);
        const toggle = control(
          [
            svg('circle', { cx: x + 17, cy: y - 15, r: 8, fill: opened ? '#25654e' : '#fff', stroke: '#25654e' }),
            textAt(x + 17, y - 11.6, opened ? '−' : '+', opened ? 'nv-plus-open' : 'nv-plus'),
          ],
          (opened ? 'Collapse branch for ' : 'Expand neighbors of ') + mapLabel(n),
          () => {
            toggleBranch(id);
            [...canvas.querySelectorAll('[data-expansion]')].find((item) => item.dataset.expansion === id)?.focus();
          },
        );
        toggle.dataset.expansion = id;
        toggle.setAttribute('aria-pressed', String(opened));
        canvas.append(toggle);
      }
    }
    el('nv-key').textContent =
      'Arrow: recorded direction · ↔ association · ? inference · ! contrary evidence · ≈ limitation. ↑ and ↓ show the recorded outcome direction.';
    return { near, ids, npage };
  }
  // Expansions belong to the current anchor. Opening one does not navigate away.
  const branches = new Map();
  let branchPage = 0;
  let lateral = { open: false, query: '', field: 'all', page: 0 };
  const branchSize = () => (mobile.matches ? 2 : 3);
  const expandedPageSize = 3;

  const branchIndex = new Map();
  function branchNeighbors(id) {
    if (!branchIndex.has(id)) {
      const ids = [...new Set((adjacency.get(id) || []).map((edge) => edge.dst))];
      branchIndex.set(id, ids.filter((to) => to !== id && to !== current).sort(compareIds));
    }
    return branchIndex.get(id);
  }
  function toggleBranch(id) {
    if (branches.has(id)) branches.delete(id);
    else {
      branches.set(id, 0);
      branchPage = Math.floor((branches.size - 1) / expandedPageSize);
    }
    render();
  }
  function expandControl(box, id) {
    if (!branchNeighbors(id).length) return;
    const opened = branches.has(id);
    const button = action(
      opened ? '−' : '+',
      () => {
        toggleBranch(id);
        // The explorer replaces its contents after a toggle.
        side.querySelectorAll('[data-expansion]').forEach((el) => {
          if (el.dataset.expansion === id) el.focus({ preventScroll: true });
        });
      },
      box,
    );
    button.dataset.expansion = id;
    button.className = 'nv-expand';
    button.setAttribute(
      'aria-label',
      (opened ? 'Collapse branch for ' : 'Expand neighbors of ') + mapLabel(g.nodes[id]),
    );
    button.setAttribute('aria-pressed', String(opened));
  }
  function neighborRow(box, id, label = '') {
    const item = make('div', '');
    item.className = 'nv-neighbor';
    box.append(item);
    nodeRow(item, id, label);
    expandControl(item, id);
  }
  function renderBranches(box) {
    if (!branches.size) return;
    const heading = make('h3', 'Open branches · ' + branches.size);
    heading.id = 'nv-branches-title';
    box.append(heading);
    const start = branchPage * expandedPageSize;
    for (const [id, page] of [...branches.entries()].slice(start, start + expandedPageSize)) {
      const group = make('section', '');
      group.className = 'nv-branch';
      box.append(group);
      neighborRow(group, id, 'Open branch');
      const list = branchNeighbors(id);
      const size = branchSize();
      for (const dst of list.slice(page * size, (page + 1) * size)) {
        const first = ordered((adjacency.get(id) || []).filter((link) => link.dst === dst))[0];
        neighborRow(group, dst, (first.dir === 'in' ? '← ' : '→ ') + edgeMark(first));
      }
      pager(
        group,
        list.length,
        page,
        (next) => {
          branches.set(id, next);
          render();
        },
        size,
      );
    }
    pager(
      box,
      branches.size,
      branchPage,
      (next) => {
        branchPage = next;
        render();
      },
      expandedPageSize,
    );
  }
  function drawBranches(points, width, top) {
    branchPage = Math.min(branchPage, Math.max(0, Math.ceil(branches.size / expandedPageSize) - 1));
    const visible = [...branches.entries()].slice(branchPage * expandedPageSize, (branchPage + 1) * expandedPageSize);
    const pairs = new Map();
    const rowHeight = 99;
    visible.forEach(([id, page], index) => {
      const y = top + rowHeight * index + 29;
      // A branch origin can be on another ring page. Keep it visible with its own neighbors.
      if (!points.has(id)) points.set(id, [width * 0.18, y]);
      const peers = branchNeighbors(id).slice(page * branchSize(), (page + 1) * branchSize());
      pairs.set(id, new Set(peers));
      peers.forEach((key, slot) => {
        if (!points.has(key)) points.set(key, [width * (0.41 + 0.24 * slot), y]);
      });
    });
    return { pairs, height: top + visible.length * rowHeight };
  }
  const lateralFields = {
    all: 'All fields',
    title: 'Title or identifier',
    target: 'Target',
    model: 'Model or context',
    endpoint: 'Outcome',
    provenance: 'Attribution, version or input',
  };
  function renderLateral(box, nearby) {
    const panel = make('details', '');
    panel.className = 'nv-lateral';
    panel.open = lateral.open;
    panel.ontoggle = () => {
      lateral.open = panel.open;
    };
    panel.append(make('summary', 'Find related mentions'));
    const form = make('form', '');
    const label = make('label', 'Find related records');
    label.htmlFor = 'nv-lateral-term';
    const input = document.createElement('input');
    input.type = 'search';
    input.id = label.htmlFor;
    input.value = lateral.query;
    input.required = true;
    const field = document.createElement('select');
    field.setAttribute('aria-label', 'Matching field');
    for (const [value, name] of Object.entries(lateralFields)) field.add(new Option(name, value));
    field.value = lateral.field;
    const output = make('div', '');
    output.setAttribute('aria-live', 'polite');
    output.className = 'nv-lateral-results';
    const submit = make('button', 'Search');
    submit.type = 'submit';
    form.append(label, input, field, submit);
    panel.append(form, output);
    box.append(panel);
    function showResults() {
      const term = lateral.query.trim().toLowerCase();
      output.replaceChildren();
      if (!term) return;
      const terms = term.split(/\s+/);
      const matches = [];
      for (const x of indexed) {
        const n = x.n;
        if (n.id === current || nearby.has(n.id)) continue;
        const d = n.details || {};
        const texts = {
          title: x.title + ' ' + n.id,
          target: String(d.target_id || ''),
          model: d.context ? JSON.stringify(d.context) : '',
          endpoint: String(d.endpoint || ''),
          provenance: [d.attribution, d.version, ...(d.evidence_sets || [])].filter(Boolean).join(' '),
        };
        const fields = Object.keys(texts).filter(
          (key) =>
            (lateral.field === 'all' || lateral.field === key) &&
            terms.every((token) => texts[key].toLowerCase().includes(token)),
        );
        if (fields.length) matches.push({ id: n.id, fields });
      }
      matches.sort(
        (a, b) =>
          Number(a.fields.length === 1 && a.fields[0] === 'title') -
            Number(b.fields.length === 1 && b.fields[0] === 'title') || compareIds(a.id, b.id),
      );
      output.append(
        make('p', matches.length + ' text matches for “' + lateral.query + '”. Open a source to assess the match.'),
      );
      const size = 5;
      for (const match of matches.slice(lateral.page * size, (lateral.page + 1) * size)) {
        const item = make('div', '');
        item.className = 'nv-lateral-match';
        const n = g.nodes[match.id];
        item.dataset.lateralNode = match.id;
        row(
          item,
          short(mapLabel(n), 135),
          match.fields.map((key) => lateralFields[key]).join(' · '),
          () => pick(match.id),
          color(match.id),
        );
        const where = n.label.toLowerCase().indexOf(terms[0]);
        if (where >= 130) {
          const start = Math.max(0, where - 42);
          item.append(make('p', '…' + n.label.slice(start, start + 110) + '…'));
        }
        item.append(sourceLink(n));
        output.append(item);
      }
      pager(
        output,
        matches.length,
        lateral.page,
        (next) => {
          lateral.page = next;
          showResults();
        },
        size,
      );
    }
    form.onsubmit = (ev) => {
      ev.preventDefault();
      lateral = { open: true, query: input.value.trim(), field: field.value, page: 0 };
      showResults();
    };
    if (lateral.query) showResults();
  }

  let signedView = '',
    pins = [],
    searchPage = 0;
  const withSign = all.filter((n) => effect(n.id)).sort((a, b) => compareIds(a.id, b.id));
  let displayed = null;
  function pagedRows(items, put, size = pageSize) {
    sidePage = Math.min(sidePage, Math.max(0, Math.ceil(items.length / size) - 1));
    items.slice(sidePage * size, (sidePage + 1) * size).forEach(put);
    pager(
      side,
      items.length,
      sidePage,
      (p) => {
        sidePage = p;
        renderSide();
      },
      size,
    );
  }
  function researchLinks(n, box) {
    if (n.kind === 'dismissal_ledger') {
      const memory = decisionMemory(n);
      if (memory) box.append(memory);
      return;
    }
    const d = n.details || {}, review = d.consultation;
    if (!review && !/^PMID:\d{6,9}$/.test(n.id)) return;
    const panel = make('details', '');
    panel.className = 'nv-lateral nv-evidence';
    panel.append(make('summary', 'Sources and reading scope'));
    box.append(panel);
    if (n.kind === 'classified finding' && !review?.unresolved)
      box.append(make('p', 'Research limit unavailable in this edition. Check the original before comparing.'));
    const locators = review?.locators || [];
    if (locators.length) panel.append(make('p',
      locators.filter(r => r.status === 'receipt mention').length + ' reading mentions · ' +
      locators.filter(r => r.status === 'verified').length + ' verified panel links'));
    const papers = new Set([...(review?.papers || []), ...locators.filter(l => l.pmid).map(l => 'PMID:' + l.pmid)]);
    if (!review) papers.add(n.id);
    panel.append(make('p', [d.endpoint, d.reading_depth?.replaceAll('_', ' '), g.commit?.slice(0, 9)].filter(Boolean).join(' · ')));
    for (const paper of papers) {
      if (!/^PMID:\d{6,9}$/.test(paper)) continue;
      const number = paper.slice(5);
      const indexed = g.public_atlas && (g.nodes[paper]?.kind === 'paper evidence' ||
        (adjacency.get(paper) || []).some(e => e.r === 'analysis linked to study'));
      const link = make('a', paper + (indexed ? ' · Evidence first' : ' · PubMed'));
      link.href = indexed ? 'fonti/PMID' + number + '.html?view=evidence' : 'https://pubmed.ncbi.nlm.nih.gov/' + number + '/';
      panel.append(link);
    }
    for (const l of locators) {
      const citation = [l.status, l.pmid && 'PMID ' + l.pmid, l.citation || l.anchor,
        ...(l.supplement_mentions || []), l.line && 'line ' + l.line].filter(Boolean).join(' · ');
      const line = make('p', citation);
      if (l.id !== n.id && g.nodes[l.id]) nodeRow(panel, l.id, citation);
      else {
        panel.append(line);
        if (l.status === 'receipt mention') {
          panel.append(make('small', l.scope));
          for (const ref of l.dossier_mentions || []) panel.append(make('p', ref.panel + ' · dossier line ' + ref.line));
          if (l.supplement_review) panel.append(make('p', 'Supplement · ' + l.supplement_review));
        }
      }
    }
    if (!locators.length) panel.append(make('p', 'No passage linked here. Check the original source.'));
    if (!review) return;
    const check = make('details', '');
    check.className = 'nv-lateral nv-challenge';
    check.append(make('summary', 'What could change this conclusion?'));
    box.append(check);
    if (review.unresolved) check.append(make('p', review.unresolved));
    for (const item of [...(review.objections || []), ...(review.assumptions || []), ...(review.decision || [])]) {
      if (item.scope === 'dossier' && item.text) {
        check.append(make('p', 'Dossier · ' + item.relation + ' · line ' + item.line + ' · ' + item.text));
      } else if (g.nodes[item.id]) nodeRow(check, item.id, item.qualification || item.next_action || item.relation || 'Decision');
    }
    for (const c of review.checks || []) check.append(make('p', 'Dossier check · ' + c.relation + ' · line ' + c.line + ' · ' + c.text));
    const families = review.families || [];
    for (const id of families) {
      const key = 'evidence-set:' + id;
      const links = (adjacency.get(key) || []).filter(e => e.r === 'analyses input');
      if (g.nodes[key]) nodeRow(check, key, links.length + ' linked analyses to revisit if this input is excluded');
    }
    const seen = new Set([n.id]), candidates = [];
    const topics = data => new Set((data.target_id || '').toLowerCase().split(' / ').filter(Boolean));
    const target = topics(d);
    let frontier = [n.id];
    for (let hop = 1; hop <= 2; hop++) {
      const next = [];
      for (const prior of frontier) {
        for (const id of g.nodes[prior].details.consultation?.related || []) {
          if (seen.has(id) || !g.nodes[id]) continue;
          seen.add(id);
          next.push(id);
          const data = g.nodes[id].details, inputs = data.evidence_sets || [];
          const shared = inputs.filter(key => families.includes(key));
          const overlap = shared.length ? 'Shares ' + shared.join(', ') :
            inputs.length && families.length ? 'No declared overlap' : 'Overlap unknown';
          const via = hop === 2 ? 'via ' + prior : '';
          const common = [...topics(data)].filter(term => target.has(term));
          const checks = (data.consultation?.checks || []).map(c => 'Check ' + c.relation + ' at dossier line ' + c.line + ' · ' + c.text);
          candidates.push([id, [overlap, via, data.endpoint, data.evidence_scope, ...checks].filter(Boolean).join(' · '), common.length, hop]);
        }
      }
      frontier = next;
    }
    if (!families.length) check.append(make('p', 'No input family declared. Overlap unknown.'));
    if (candidates.length) {
      candidates.sort((a, b) => b[2] - a[2] || a[3] - b[3] || a[0].localeCompare(b[0]));
      check.append(make('p', 'Related questions within two links. Check model and endpoint before treating any as independent evidence.'));
      const list = make('div', '');
      check.append(list);
      function display(page) {
        list.replaceChildren();
        candidates.slice(page * 3, page * 3 + 3).forEach(([id, label]) => nodeRow(list, id, label));
        pager(list, candidates.length, page, display, 3);
      }
      display(0);
    }
  }
  function inspectRecord(id, box) {
    const n = g.nodes[id],
      d = n.details || {};
    box.append(make('h3', mapLabel(n)), make('p', typeLabel(n) + (n.status ? ' · ' + n.status : '')));
    if (effect(id)) box.append(make('p', effect(id) + ' · ' + (d.endpoint || n.label)));
    if (d.epistemic_status || d.evidence_scope)
      box.append(make('p', [d.epistemic_status, d.evidence_scope].filter(Boolean).join(' · ')));
    if (n.kind === 'intervention card') {
      box.append(make('p', [d.directional_summary, d.assessment].filter(Boolean).join(' · ')));
      for (const limit of d.limits || []) box.append(make('p', limit));
    }
    if (d.attribution || d.version || d.evidence_sets)
      box.append(make('p', [d.attribution, d.version, ...(d.evidence_sets || [])].filter(Boolean).join(' · ')));
    box.append(sourceLink(n));
  }
  function renderSide() {
    side.replaceChildren();
    if (inspected) {
      action('← Back', () => {
        inspected = null;
        renderSide();
      });
      for (const e of Array.isArray(inspected) ? inspected : [inspected]) edgeDetail(e);
      return;
    }
    if (view === 'atlas') {
      const { groups, pairs } = layer();
      if (signedView) {
        action('← All groups', () => {
          signedView = '';
          render();
        });
        side.append(make('h3', 'Outcome direction'));
        const select = document.createElement('select');
        select.setAttribute('aria-label', 'Recorded direction');
        for (const [k, v] of Object.entries(signs)) select.add(new Option(v, k));
        select.value = signedView;
        select.onchange = () => {
          signedView = select.value;
          sidePage = 0;
          renderSide();
        };
        side.append(select);
        const list = withSign.filter((n) => n.details.direction === signedView);
        side.append(make('p', list.length + ' records with that direction.'));
        pagedRows(list, (n) => nodeRow(side, n.id, n.details.endpoint));
        return;
      }
      if (bridge !== null) {
        const [a, b] = bridge.split('/').map(Number),
          es = pairs.get(bridge) || [];
        action('← All groups', () => {
          clearChoice();
          render();
        });
        side.append(
          make('h3', groups[a].name + ' ↔ ' + groups[b].name),
          make('p', es.length + ' relationships between these groups.'),
        );
        pagedRows(es, (e) => edgeRow(side, e));
        return;
      }
      if (group !== null) {
        const c = groups[group];
        action('← All groups', () => {
          clearChoice();
          render();
        });
        side.append(
          make('h3', c.name),
          make('p', c.ids.length.toLocaleString('en') + ' records. Choose a starting point.'),
        );
        const size = groupPageSize();
        for (const id of c.ids.slice(sidePage * size, (sidePage + 1) * size)) nodeRow(side, id);
        pager(
          side,
          c.ids.length,
          sidePage,
          (p) => {
            sidePage = p;
            inspected = null;
            render();
          },
          size,
        );
        return;
      }
      side.append(make('h3', 'Explore the groups'));
      for (const c of groups)
        if (c.ids.length)
          row(side, c.name, c.ids.length.toLocaleString('en') + ' record', () => enterGroup(c.i), palette[c.i]);
      if (withSign.length)
        action('Explore outcomes ↑ ↓ = ?', () => {
          signedView = 'INCREASE';
          sidePage = 0;
          renderSide();
        });
      return;
    }
    const n = g.nodes[current];
    if (!n) return;
    if (cycle) {
      action('← Record neighborhood', () => {
        cycle = null;
        render();
      });
      side.append(
        make('h3', 'Cycle of ' + cycle.length + ' relationships'),
        make('p', 'Arrows lead back to the starting record. Each step retains the source’s meaning.'),
      );
      cycle.forEach((e) => edgeRow(side, e));
      return;
    }
    if (loopList) {
      action('← Record neighborhood', () => {
        loopList = null;
        renderSide();
      });
      side.append(make('h3', 'Directed cycles through this record'));
      loopList.found.forEach((path, i) =>
        row(
          side,
          '↻ ' + path.length + ' hops',
          path
            .map((e) => g.nodes[e.a].label)
            .concat(n.label)
            .join(' → '),
          () => {
            cycle = path;
            render();
          },
        ),
      );
      side.append(
        make(
          'p',
          'Search covers up to four hops and shows up to six examples. Document cycles can reflect citation links.',
        ),
      );
      return;
    }
    const { near, ids, npage } = displayed;
    inspectRecord(current, side);
    researchLinks(n, side);
    const bar = make('div', '');
    bar.className = 'nv-nav';
    side.append(bar);
    const pinned = pins.includes(current);
    action(
      pinned ? 'Remove bookmark' : 'Bookmark this point',
      () => {
        pins = pinned ? pins.filter((id) => id !== current) : [...pins, current];
        renderTrail();
        renderSide();
      },
      bar,
    ).setAttribute('aria-pressed', String(pinned));
    const deep = make('a', 'Open record and sources ↓');
    deep.href = '#details-title';
    deep.onclick = (ev) => {
      ev.preventDefault();
      el('details-title').tabIndex = -1;
      el('details-title').focus();
    };
    bar.append(deep);
    const loopInfo = loops(current);
    if (loopInfo.found.length)
      action(
        '↻ ' + loopInfo.found.length + (loopInfo.limited ? ' or more' : '') + ' cycles found',
        () => {
          loopList = loopInfo;
          renderSide();
        },
        bar,
      );
    else
      bar.append(
        make(
          'small',
          loopInfo.limited ? 'No cycle found within the search limit.' : 'No cycle found within four hops.',
        ),
      );
    renderLateral(side, near);
    side.append(make('h3', 'Neighborhood · ' + near.size + ' neighbors'));
    const select = document.createElement('select');
    select.setAttribute('aria-label', 'Neighbors to show');
    for (const [k, v] of Object.entries({
      all: 'All neighbors',
      in: 'Incoming links',
      out: 'Outgoing links',
      effect: 'Outcomes with a direction',
      contrast: 'Contradictions and limitations',
    }))
      select.add(new Option(v, k));
    select.value = filter;
    select.onchange = () => {
      filter = select.value;
      slice = 0;
      render();
    };
    side.append(select);
    if (!ids.length) side.append(make('p', 'No neighbors match this filter.'));
    for (const id of ids.slice(slice * npage, (slice + 1) * npage)) {
      const relations = near.get(id),
        first = ordered(relations)[0];
      neighborRow(
        side,
        id,
        (first.dir === 'in' ? '← ' : '→ ') +
          edgeMark(first) +
          (relations.length > 1 ? ' +' + (relations.length - 1) : ''),
      );
    }
    pager(
      side,
      ids.length,
      slice,
      (p) => {
        slice = p;
        render();
      },
      npage,
    );
    renderBranches(side);
  }
  function renderTrail() {
    const box = el('nv-trail');
    box.replaceChildren();
    function append(ids, label) {
      if (!ids.length) return;
      box.append(make('small', label));
      for (const id of ids) {
        const b = action(g.nodes[id].label, () => pick(id), box);
        b.title = g.nodes[id].label;
        if (id === current) b.setAttribute('aria-current', 'location');
      }
    }
    append(trail, 'Visited');
    append(pins, 'Bookmarks');
  }
  function render() {
    const local = view === 'near' && Boolean(current);
    el('nv-title').textContent = local ? mapLabel(g.nodes[current]) : 'Research map';
    el('nv-return').hidden = local || !current;
    if (local) displayed = drawLocal();
    else {
      canvas.classList.remove('nv-expanded');
      if (group !== null) drawGroup();
      else drawOverview();
    }
    renderSide();
    renderTrail();
  }
  const hints = JSON.parse(el('search-hints')?.textContent || '{}');
  function search() {
    const q = el('nv-search').value.trim().toLowerCase();
    results.replaceChildren();
    if (!q) return;
    const terms = q.split(/\s+/);
    const scope = el('nv-scope').value;
    if (scope === 'evidence') {
      const match = /^(?:pmid[: ]*)?(\d{6,9})$/.exec(q);
      if (!match) return results.append(make('p', 'Enter one PMID to open the recorded index.'));
      const id = 'PMID:' + match[1];
      const available = g.public_atlas && (g.nodes[id]?.kind === 'paper evidence' ||
        (adjacency.get(id) || []).some(e => e.r === 'analysis linked to study'));
      const link = make('a', available ? 'Open the passage index · ' + id : 'Open on PubMed · ' + id);
      link.href = available ? 'fonti/PMID' + match[1] + '.html?view=evidence' : 'https://pubmed.ncbi.nlm.nih.gov/' + match[1] + '/';
      results.append(link, make('p', 'Previous interpretations stay hidden on the index. Source selection can still give clues.'));
      return;
    }
    const matches = indexed.filter(({ n, title }) => {
      if (!scope) return terms.every(t => title.includes(t) || n.id.toLowerCase().includes(t));
      const d = n.details || {};
      const values = scope === 'limits' ? [d.evidence_scope, d.resume_when, d.next_action] : [d.endpoint, d.context, d.target_id];
      const text = values.filter(Boolean).join(' ').toLowerCase();
      return terms.every(t => text.includes(t));
    });
    for (const [left, a, right, b, relation] of hints.names || []) {
      if (left.toLowerCase() !== q && right.toLowerCase() !== q) continue;
      const other = left.toLowerCase() === q ? right : left;
      action(left + ' (' + a + ') · ' + relation + ' · ' + right + ' (' + b + ') → Search ' + other,
        () => { el('nv-search').value = other; searchPage = 0; search(); }, results);
    }
    if (scope === 'measure') {
      for (const group of hints.measures || []) {
        const requested = group.filter(t => (' ' + q + ' ').includes(' ' + t + ' ')).sort((a,b) => b.length - a.length)[0];
        if (!requested) continue;
        for (const phrase of group) {
          if (phrase === requested) continue;
          const variant = q.replace(requested, phrase);
          action('Related wording · ' + variant, () => {
            el('nv-search').value = variant; searchPage = 0; search();
          }, results);
        }
      }
    }
    const score = (x) => (x.title === q || x.n.id.toLowerCase() === q ? 2 : x.title.startsWith(q) ? 1 : 0);
    matches.sort((a, b) => score(b) - score(a) || compareIds(a.n.id, b.n.id));
    results.append(make('p', matches.length + ' results'));
    const size = 5;
    for (const {n} of matches.slice(searchPage * size, (searchPage + 1) * size)) {
      const d = n.details || {};
      const why = scope === 'limits' ? d.evidence_scope || d.resume_when || d.next_action : scope ? d.endpoint || d.context || d.target_id : '';
      nodeRow(results, n.id, why);
    }
    pager(
      results,
      matches.length,
      searchPage,
      (p) => {
        searchPage = p;
        search();
      },
      size,
    );
  }
  el('nv-scope').onchange = el('nv-search').oninput = () => {
    searchPage = 0;
    search();
  };
  el('nv-lens').onchange = () => {
    lens = el('nv-lens').value;
    clearChoice();
    signedView = '';
    render();
    search();
  };
  el('nv-overview').onclick = () => {
    view = 'atlas';
    signedView = '';
    clearChoice();
    render();
  };
  el('nv-return').onclick = () => {
    view = 'near';
    signedView = '';
    clearChoice();
    render();
  };
  mobile.addEventListener('change', () => {
    slice = 0;
    sidePage = 0;
    render();
  });
  return {
    locate(id) {
      if (id !== current) {
        branches.clear();
        branchIndex.clear();
        branchPage = 0;
        lateral = { open: false, query: '', field: 'all', page: 0 };
      }
      if (id !== current || view !== 'near') filter = 'all';
      current = id;
      view = 'near';
      clearChoice();
      signedView = '';
      if (trail.at(-1) !== id) trail = [...trail, id].slice(-6);
      render();
    },
    home() {
      branches.clear();
      branchIndex.clear();
      branchPage = 0;
      lateral = { open: false, query: '', field: 'all', page: 0 };
      current = '';
      view = 'atlas';
      clearChoice();
      signedView = '';
      filter = 'all';
      render();
    },
  };
})();
