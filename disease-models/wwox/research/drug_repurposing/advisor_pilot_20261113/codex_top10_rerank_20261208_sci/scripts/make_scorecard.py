"""Build scorecard.tsv for ADV-599 from the base table plus explicit, reviewable overrides.
Run from the worktree root:  python3 -I <this file> <table.json> <out dir>
Research use only. No dose, regimen or concentration of any drug appears here.
"""
import json, re, sys, os, collections

R = 'disease-models/wwox/research/drug_repurposing/continuous_compounds'
table = json.load(open(sys.argv[1]))
out = sys.argv[2]
base_full = {r['order']: r['compound'] + ' ' + r['strand'] for r in json.load(open(sys.argv[3]))['rows']}
lines = open(f'{R}/README.md', encoding='utf-8').read().split('\n')
paras = [l for l in lines[239:715] if l.strip()]


def clean(s):
    return re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)


# fix row 93 (POPS) that was mapped to l_serine
for r in table:
    if r['order'] == 93:
        r['folder'] = 'palmitoyl_oleoyl_phosphatidylserine'
        ps = [p for p in paras if '(palmitoyl_oleoyl_phosphatidylserine/' in p]
        if ps:
            r['verdict'] = clean(ps[0])
            m = re.search(r'(Reopen[^.]*\.)', r['verdict'])
            r['reopen'] = m.group(1) if m else ''
        r['gse'] = 'GSE158684'

# extras: folders present in continuous_compounds but not numbered in the queue table
extras = ['amlexanox', 'btx_a51', 'clemizole', 'diranersen', 'es_481', 'ganaxolone', 'ketamine', 'lithium',
          'perampanel', 'relutrigine', 'tideglusib']
for f in extras:
    ps = [p for p in paras if re.search(r'\(' + re.escape(f) + r'/', p)]
    v = clean(ps[0]) if ps else ''
    m = re.search(r'(Reopen[^.]*\.)', v)
    table.append(dict(order='-', folder=f, compound=f.replace('_', ' '), verdict=v, reopen=m.group(1) if m else '',
                      gse='', nfiles=0, reviewed_delta=int(os.path.exists(f'{R}/{f}/reviewed_delta_20261204.md')),
                      has_para=int(bool(ps)), readme=os.path.exists(f'{R}/{f}/README.md')))
# the two compounds of the 2026-11-23 cycle that sit outside continuous_compounds/
table.append(dict(order='-', folder='../ethosuximide_20261123', compound='ethosuximide (cycle 2026-11-23)',
                  verdict='Keep a developmental hypothesis for a direct perturbation test. The experiments used to make this comparison contain no ethosuximide-treated WWOX-deficient sample. [ethosuximide_20261123/README.md]',
                  reopen='Reopen on matched native CaV3 engagement with separable effects on spontaneous initiation, spread and sustained firing. [continuous_compounds/README.md, completed targeted follow-up: ethosuximide]',
                  gse='GSE156243,GSE158681,GSE158682,GSE126075', nfiles=0, reviewed_delta=0, has_para=1, readme=True))
table.append(dict(order='-', folder='../memantine_20261123', compound='memantine (cycle 2026-11-23)',
                  verdict='A pattern of gene expression that detects prolonged NMDA stress in stimulated mouse neurons fails its prespecified test in untreated Wwox-deficient mouse brain. No sample in the WWOX studies analyzed here received memantine. [memantine_20261123/README.md]',
                  reopen='A short-lived or cell-specific effect during bursts remains plausible (same file); RP-024 decides whether a use-dependent pore blocker deserves a slice experiment against d-APV.',
                  gse='GSE158681,GSE158682,GSE156243', nfiles=0, reviewed_delta=1, has_para=1, readme=True))

# ---------------------------------------------------------------- axis A overrides
A = {}
A['../ethosuximide_20261123'] = ('A4', 1, 'Only genotype-compared intervention arm in a WWOX-null animal (PMID 32000863 Fig 7b; two targeting strains, one paper, one laboratory; provoked seizure, 6 null mice per arm). Weakest link: wild-type arms sit at the floor, so the genotype x drug interaction would need about 180 to 320 animals per cell (fig7_quant_ethosuximide_lithium_sci_20261115/README.md); human WWOX-DEE EEG is not absence-type and the one adult case on record shows no sustained effect of a seven-drug list (analysis/downstream_wwox_independent_rescue_census_20260921.md W2.4-W2.5).')
A['../memantine_20261123'] = ('A2c', 1, 'Class-tool arm only: d-APV (competitive, pan-subunit NMDAR block) eliminated spontaneous bursts in neuron-specific Wwox S-KO neocortical slices P13-P17 (PMID 34634460, ex vivo, one laboratory). Memantine itself never given to a WWOX system; its own activity-signature test failed in untreated WWOX tissue (memantine_20261123/README.md).')
A['lithium'] = ('A3', 1, 'Arm in Wwox-null mice (PMID 32000863 Fig 7d) but suppresses the provoked score in all three genotypes, wild type included: no WWOX specificity (census row 7). Target state: pSer9/total GSK3B lower in null tissue (Fig 7c, one representative blot).')
A['btx_a51'] = ('A3', 1, 'One engineered WWOX-knockout organoid clone, reagent not MYC-selective, layer-neuron output not rescued (PMID 42397075; census row 8).')
A['probenecid'] = ('A3n', 1, 'Same-class arm went the wrong way: selective pannexin-1 blocker BB-FCF raised burst frequency in Wwox S-KO slices (PMID 34634460; census row 5). Dossier: BB-FCF shows no clear WWOX burst suppression.')
for f in ['ketamine', 'radiprodil', 'amantadine', 'dextromethorphan', 'felbamate']:
    A[f] = ('A2c', 1, 'Class-tool arm only (d-APV, PMID 34634460, ex vivo); the compound itself was not given to a WWOX system and use-dependent pore block differs from the competitive tool (RP-024 holds that question open).')
A['tideglusib'] = ('A2', 1, 'Target-state datum only: pSer9/total GSK3B lower in Wwox-null cerebellum, hippocampus and cortex (Cheng 2020 Fig 7c, one blot, P20 vs P14 date conflict in the paper); WWOX-GSK3B binding in SH-SY5Y (Wang 2012). No drug arm; in non-WWOX adult kainate mice GSK3 inhibitors raised hippocampal injury (PMID 30237424).')
A['diranersen'] = ('A2', 1, 'Target-state datum only: more pT181-Tau aggregate staining in 3-week Wwox knockout brain (PMID 25650666, n = 5); Tau lowering never tested in WWOX loss.')
A['topiramate'] = ('A2', 1, 'One WWOX child (PMID 39101447) with two roughly three-month intervals without recurrence on successive regimens, second after topiramate added (confounded, n = 1); Grik1 lower in knockout hippocampal inhibitory nuclei (GSE158684, one pool per genotype). Infant placebo-controlled trial negative (PMID 20089937).')
for f in ['valproate', 'vigabatrin']:
    A[f] = ('A2', 1, 'Appears in published WOREE responder rows only in confounded combinations (VPA + steroids; PB + VGB + ACTH; census W2.5); no per-drug outcome. Direct Wwox muscle data for vigabatrin concern mitochondrial mass, not seizure.')
for f in ['clobazam', 'clonazepam', 'levetiracetam', 'rufinamide']:
    A[f] = ('A2', 1, 'Listed among antiseizure drugs recorded in WOREE cohort rows (census W2.5); no per-drug outcome or denominator. ' + ('Wwox S-KO pyramidal first-spike amplitude and input resistance differ from wild type (PMID 34634460), so firing readouts cannot be read as in other models. ' if f == 'rufinamide' else ''))
A['clemastine'] = ('A2t', 1, 'WWOX-specific disease phenotype in the drug\'s mechanistic space: P17 neuronal S-KO callosum has about 55 vs 180 myelinated profiles per field and higher g-ratio (Repudi 2021 Brain Fig 5A-C), N1 callosal latency longer by about 0.74 ms (read from bars by this repository). No clemastine arm in a WWOX system; in Wwox-intact mice clemastine raised mature oligodendrocyte share while N1 velocity fell (Palma 2022, clemastine/callosal_propagation.md).')
A['lacosamide'] = ('A1', 1, 'Target-state datum: Wwox S-KO pyramidal cells more depolarised than wild type (PMID 34634460); no drug arm. Post-kainate rat crossover showed no seizure-rate difference on drug vs vehicle (PMID 32420627).')
A['carisbamate'] = ('A1', 1, 'A readout exists (adult Wwox P47T/P47T mice have spontaneous generalised seizures with EEG correlate, 3 vs 3 mice, PMID 36828035) but the drug was not given; evidence otherwise non-WWOX.')
A['creatine'] = ('A0n', 1, 'Dossier\'s own prespecified WWOX test failed: creatine-synthesis transcripts did not decrease jointly in knockout cortex and organoids (creatine/README.md, verdict).')
A['memantine'] = A['../memantine_20261123']
A['fructose_bisphosphate'] = ('A0n', 1, 'Opposite direction: Wwox-null fibroblast panel shows a HIGHER native pool; held neural transcripts do not establish flux.')
A['folinic_acid'] = ('A0n', 0, 'Direct WOREE report lists folate as normal in the metabolic work-up; no analyte values.')
A['levocarnitine'] = ('A0n', 0, 'Three published WWOX case descriptions list a normal acylcarnitine screen without values (PMIDs 30361190, 42092735).')
A['riboflavin'] = ('A1m', 1, 'Lower SLC52A2/RFK/FLAD1 RNA in three bulk deposits did not reproduce in adult Wwox P47T hippocampus (GSE215425, 5 vs 5 animals).')
A['taurine'] = ('A1', 1, 'Transcript-level only; and in immature cortex (P2-P4, non-WWOX) taurine increased firing in about 57% of pyramidal and 57% of GABAergic neurons, i.e. net excitation at that age.')
A['stiripentol'] = ('A1', 1, 'Gabra3/Gabra1 ratio rises in bulk tissue and falls in two nuclear pools (one pool per genotype); drug untested.')

# ---------------------------------------------------------------- axis C (background knowledge of SCI; NOT from the dossiers)
S3 = {
    'lithium': 'narrow therapeutic window needing serial blood levels; renal, thyroid and neurological toxicity (the operator\'s named counterexample)',
    'valproate': 'boxed warnings: hepatotoxicity (highest in young children and mitochondrial disease), pancreatitis, teratogenicity; broad interactions with co-ASMs',
    'felbamate': 'boxed warnings: aplastic anaemia and hepatic failure',
    'vigabatrin': 'permanent visual-field loss with mandatory vision monitoring (hard in a child who cannot cooperate)',
    'perampanel': 'boxed warning: serious psychiatric and behavioural reactions',
    'dantrolene': 'boxed warning: hepatotoxicity (oral, long term)',
    'deferiprone': 'boxed warning: agranulocytosis, frequent blood counts',
    'mefloquine': 'boxed neuropsychiatric and vestibular adverse effects',
    'fenfluramine': 'boxed warning: valvular heart disease and pulmonary hypertension, echocardiographic monitoring programme',
    'baricitinib': 'boxed warnings: serious infection, thrombosis, malignancy',
    'ketamine': 'psychotomimetic and abuse liability; developing-brain neurotoxicity signal for repeated anaesthetic exposure; haemodynamic effects',
    'd_cycloserine': 'dossier itself: epilepsy contraindication',
    'bexarotene': 'boxed teratogenicity; hyperlipidaemia and central hypothyroidism',
    'carbamazepine': 'boxed warnings: serious skin reactions (HLA-linked) and aplastic anaemia; enzyme inducer altering co-ASM levels',
    'btx_a51': 'investigational oncology multi-kinase agent; marrow suppression expected',
    'phenytoin': 'narrow window with non-linear kinetics and level monitoring (lithium-like); many interactions',
}
S2 = {
    '../ethosuximide_20261123': 'GI upset and behavioural effects common; rare blood dyscrasia, hypersensitivity and lupus-like reactions; level and interaction with valproate (long paediatric use, manageable)',
    '../memantine_20261123': 'dizziness, confusion, agitation; seizures reported in labelling (caution in epilepsy); paediatric data thin',
    'clemastine': 'sedation and anticholinergic effects; first-generation antihistamines carry a seizure-threshold caution (check label); no paediatric myelin trial safety record',
    'topiramate': 'metabolic acidosis, cognitive slowing, reduced sweating with heat risk, kidney stones; stacks with acetazolamide/zonisamide',
    'levetiracetam': 'irritability and behavioural change in children; renal dosing',
    'lacosamide': 'PR prolongation, dizziness; modest interaction burden',
    'brivaracetam': 'somnolence, behavioural; modest interactions',
    'rufinamide': 'QT shortening, somnolence; valproate raises levels',
    'clobazam': 'sedation, tolerance, drooling; levels raised by stiripentol/cannabidiol and others',
    'clonazepam': 'sedation, tolerance and withdrawal, hypersalivation',
    'stiripentol': 'inhibits CYP enzymes and raises levels of clobazam and several other co-ASMs: the interaction burden is the problem',
    'cannabidiol': 'hepatic enzyme rise (worse with valproate) and levels of clobazam raised',
    'lamotrigine': 'serious rash (higher with valproate); interaction-dependent dosing',
    'cenobamate': 'DRESS risk with fast titration; QT shortening; raises phenytoin/clobazam levels',
    'oxcarbazepine': 'hyponatraemia, HLA-linked skin reactions; enzyme effects on co-ASMs',
    'acetazolamide': 'metabolic acidosis, kidney stones, paraesthesia; stacks with topiramate and ketogenic diet',
    'zonisamide': 'acidosis, kidney stones, heat intolerance in children, sulfonamide reactions',
    'tiagabine': 'non-convulsive status and seizure worsening reported in non-epileptic-use; dizziness',
    'riluzole': 'liver enzyme rise, neutropenia',
    'amantadine': 'livedo, hallucinations, seizure caution',
    'dextromethorphan': 'serotonergic and CYP2D6 interactions',
    'ganaxolone': 'somnolence; approved paediatric neurosteroid (CDKL5), manageable',
    'fingolimod': 'first-dose bradycardia, infections, macular oedema',
    'montelukast': 'boxed neuropsychiatric events warning',
    'dimethyl_fumarate': 'lymphopenia and infection risk',
    'anakinra': 'infection risk',
    'guanfacine': 'hypotension, bradycardia, sedation',
    'verapamil': 'cardiac conduction and CYP interactions',
    'diazoxide': 'hyperglycaemia, fluid retention',
    'primidone': 'sedation; enzyme inducer; converts to phenobarbital',
    'potassium_bromide': 'bromism with long half-life, rash, sedation',
    'sodium_dichloroacetate': 'reversible peripheral neuropathy',
    'sodium_selenate': 'narrow nutritional margin (selenosis)',
    'sodium_selenite': 'narrow nutritional margin (selenosis)',
    'allopurinol': 'HLA-linked severe skin reactions',
    'amiloride': 'hyperkalaemia',
    'caffeine_citrate': 'tachycardia, seizure-threshold effects in some settings',
    'celecoxib': 'cardiovascular and GI risk',
    'metformin': 'GI intolerance; lactic acidosis in renal impairment',
    'minocycline': 'tooth discolouration, drug hypersensitivity, vestibular effects',
    'miglustat': 'GI effects, tremor, neuropathy',
    'roflumilast': 'psychiatric and GI effects',
    'pitolisant': 'QT prolongation',
    'suvorexant': 'daytime sedation',
    'terazosin': 'hypotension',
    'zinc_acetate': 'copper deficiency with sustained use',
    'omaveloxolone': 'liver enzyme rise, lipid changes',
    'tideglusib': 'investigational; hepatic enzyme signal reported in trials (verify)',
    'lutein': '', }
SQ = ['azetukalner', 'bexicaserin', 'relutrigine', 'es_481', 'radiprodil', 'ov329', 'jbpos0101', 'padsevonil', 'soticlestat',
      'darigabat', 'carisbamate', 'tezampanel', 'mavoglurant', 'clemizole', 'carabersat', 'vatiquinone', 'rt001', 'olesoxime',
      'pridopidine', 'losigamone', 'diranersen', 'amlexanox', 'two_deoxy_d_glucose', 'fosmetpantotenate', 'phosphopantetheine',
      'mitoquinone', 'acadesine', 'nalfurafine', 'sobetirome', 'remacemide', 'cannabidivarin', 'agmatine', 'proglumide']

# ---------------------------------------------------------------- axis B (class by keywords unless overridden)
SYMP = re.compile(r'(burst|firing|recurren|seizure|sodium|GABA|NMDA|AMPA|inhibitory|excitat|kainate|synchrony|discharge|channel|\bcurrent|potassium|calcium|release|recruit)', re.I)
MYEL = re.compile(r'(myelin|sheath|oligodendro|\bOPC\b|glial maturation|lineage)', re.I)
Bover = {
    '../ethosuximide_20261123': ('B-sym', 'provoked seizure score lower in Wwox-null mice (P14-P20, 6 per arm, mean-curve bound crosses zero under widened tolerance); no spontaneous-seizure, developmental or Wnt readout; N-15: seizure control has not improved development in published children'),
    '../memantine_20261123': ('B-sym', 'ex vivo burst elimination by the competitive tool d-APV (P13-P17 slice, late-stage network state); memantine effect unmeasured; transcription premise failed'),
    'clemastine': ('B-dev', 'mechanistic only: pro-differentiation of oligodendrocyte lineage; WWOX hypomyelination phenotype is measured (P17), a drug effect on it is not; adverse-direction conduction hint in Wwox-intact mice'),
    'lithium': ('B-sym', 'provoked seizure score lower in all three genotypes (not WWOX-specific)'),
    'taurine': ('B-neg', 'immature cortex: net excitation at P2-P4 in a non-WWOX preparation'),
    'creatine': ('B-neg', 'premise test failed in WWOX transcripts; healthy-child MRS creatine unchanged after supplementation'),
}


def bclass(r):
    if r['folder'] in Bover:
        return Bover[r['folder']]
    full = base_full.get(r['order'], r['compound'])
    if MYEL.search(full):
        return ('B-dev', 'mechanistic only: myelin or lineage hypothesis; no drug effect measured in any WWOX preparation')
    if SYMP.search(full):
        return ('B-sym', 'mechanistic only: circuit or seizure-type hypothesis; acute suppression does not establish recovery (roadmap, selection section); no drug effect measured in any WWOX preparation')
    return ('B-met', 'mechanistic only: energy, cofactor, redox or lipid hypothesis; no drug effect measured in any WWOX preparation')


# ---------------------------------------------------------------- axis D (missing in-silico piece)
D = {
    '../ethosuximide_20261123': 'Size a SPONTANEOUS spike-wave endpoint (not PTZ) from per-animal ECoG values in PMID 42422765 with a pre-stated expected reduction; the PTZ interaction sizing (about 180 to 320 animals per cell) is already done and shows the held design cannot establish genotype specificity.',
    '../memantine_20261123': 'Kinetic prediction of burst-frequency reduction by use-dependent block versus the measured d-APV elimination under the slice\'s burst conditions (prediction fixed first; RP-024 asks the same question).',
    'clemastine': 'Conduction-model prediction of the N1 latency difference from the measured myelinated-profile loss (about 55 vs 180 per field) against the observed 0.74 ms: does N1 latency track myelin at all in this preparation?',
    'topiramate': 'Structured extraction of every published WWOX case with its antiseizure drug timeline and outcome denominators (shared with levetiracetam, clobazam, valproate, vigabatrin, rufinamide, clonazepam).',
    'levetiracetam': 'Same WWOX case-series extraction as topiramate (per-drug outcome and co-medication timeline).',
    'lacosamide': 'Matched-voltage availability model using the measured Wwox S-KO resting potential difference versus wild type; prediction of the drug\'s relative effect on the two genotypes.',
    'clobazam': 'Same WWOX case-series extraction; plus stiripentol/cannabidiol interaction map for the co-medications recorded.',
    'rufinamide': 'Same WWOX case-series extraction; availability model at the Wwox S-KO input resistance and spike amplitude.',
    'radiprodil': 'Predicted GluN2B-sensitive fraction of NMDAR charge from subunit RNA by cell class in P17 nuclei, stated before the slice measurement (RP-059).',
    'acetylcysteine': 'Direction test of SLC1A1, SLC7A11 and SLC1A2 in the one independent origin held (GSE126075, H9 knockdown, one library per condition), sign fixed beforehand.',
}


def first_sentences(v, n=2):
    v = re.sub(r'\*\*[^*]*\*\*\.?\s*', '', v, count=1)
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z(])', v)
    return ' '.join(parts[:n]).strip()


rows = []
for r in table:
    f = r['folder']
    key = f
    if f == 'lithium':
        r['verdict'] = 'Lithium stays a conditional mechanistic probe (postmitotic, not a candidate); the report score is exploratory and motivates no clinical decision. [lithium/reviewed_delta_20261204.md, section "What this does to the decision"]'
        r['reopen'] = 'Prediction kept from that file: it improves the late response in already active connections without changing the first response; recovery at matched recruitment, persistence after verified washout and new connections are to be tested separately.'
    if f == 'perampanel':
        r['verdict'] = 'Clinical denominators, behavior and vigilance now have named source boundaries. The matched-state founder comparison tests how contact predictions and receptor geometry account for the reciprocal functional controls and can select the next occupancy-plus-current comparison. [continuous_compounds/README.md, checkpoint "Completed targeted follow-up: perampanel"]'
        r['reopen'] = 'Juvenile cortical AMPA/NMDA and hippocampal release remain separate experiments (same paragraph).'
    if f == 'diranersen':
        r['verdict'] = 'Keep diranersen, a Tau-lowering antisense oligonucleotide, as a limited, conditional Tau-reduction control for the GSK3-beta-Tau branch, not as a candidate for any WWOX disease. [diranersen/README.md, Decision]'
        r['reopen'] = 'Whether lowering Tau changes anything in WWOX loss has not been tested in any record read there (same file).'
    if not r['reopen'] and r['verdict']:
        sents = re.split(r'(?<=[.!?])\s+(?=[A-Z(])', r['verdict'].strip())
        sents = [x for x in sents if x.strip()]
        r['reopen'] = '(no "Reopen" sentence printed; last sentence of the verdict paragraph) ' + (sents[-1] if sents else '')
    a = A.get(key)
    if not a:
        a = ('A1', 1, 'Transcript-level only: the dossier cites WWOX RNA deposits (' + r['gse'] + ') for the target pathway; the three Aqeilan-laboratory neuronal-deletion deposits and the organoid deposit count as one origin; no drug arm.') if r['gse'] else ('A0', 0, 'No WWOX-specific datum on the target pathway cited by the dossier.')
    # safety
    if f in S3:
        c = ('S3', S3[f])
    elif f in S2:
        c = ('S2', S2[f])
    elif f in SQ:
        c = ('S?', 'investigational or thin paediatric safety record; not assessable here')
    else:
        c = ('S1', 'no hard-to-manage hazard recalled by SCI (absence of a recalled flag, not a safety finding; dossier silent)')
    b = bclass(r)
    d = D.get(f, 'None in silico: the missing piece is a WWOX-specific measurement named in the reopening condition (column E).')
    rows.append(dict(order=r['order'], compound=r['compound'], folder=f, first_ten=int(isinstance(r['order'], int) and r['order'] <= 10),
                     A_tier=a[0], A_origins=a[1], A_basis=a[2], B_class=b[0], B_note=b[1], C_tier=c[0], C_hazard=c[1],
                     D_missing_in_silico_piece=d, E_reopen=r['reopen'], verdict_first_sentences=first_sentences(r['verdict']),
                     source=(f'{R}/README.md (verdict paragraph); ' + (f'{R}/{f}/' if not f.startswith('..') else 'drug_repurposing/' + f[3:] + '/') )))
cols = list(rows[0].keys())
with open(os.path.join(out, 'scorecard.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('\t'.join(cols) + '\n')
    for r in rows:
        fh.write('\t'.join(str(r[c]).replace('\t', ' ').replace('\n', ' ') for c in cols) + '\n')
# summary
fo = [r for r in rows if r['first_ten']]
rest = [r for r in rows if r['order'] != '-' and not r['first_ten']]
ordA = ['A0n', 'A0', 'A1m', 'A1', 'A2', 'A2c', 'A2t', 'A3n', 'A3', 'A4']
print('rows', len(rows), 'queue', len([r for r in rows if r['order'] != '-']), 'extras', len([r for r in rows if r['order'] == '-']))
print('A first ten', collections.Counter(r['A_tier'] for r in fo))
print('A rest of queue', sorted(collections.Counter(r['A_tier'] for r in rest).items()))
print('C first ten', collections.Counter(r['C_tier'] for r in fo))
print('C rest', sorted(collections.Counter(r['C_tier'] for r in rest).items()))
print('C all', sorted(collections.Counter(r['C_tier'] for r in rows).items()))
print('B all', sorted(collections.Counter(r['B_class'] for r in rows).items()))
print('S3:', [r['folder'] for r in rows if r['C_tier'] == 'S3'])
print('A>=A2:', [(r['folder'], r['A_tier']) for r in rows if r['A_tier'] in ('A2', 'A2c', 'A2t', 'A3', 'A3n', 'A4')])
