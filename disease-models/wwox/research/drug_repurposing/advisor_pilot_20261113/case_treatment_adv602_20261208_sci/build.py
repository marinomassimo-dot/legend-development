"""ADV-602 tables. The rows below are the extraction; this script only writes and counts them.

Run from this folder: python3 -I build.py
Writes publications.tsv, case_rows.tsv, drug_counts.tsv beside itself.
No dose or regimen figure appears here: where a quoted sentence printed one it is replaced by [omitted].
A case row is one case as one publication prints it. Rows are never matched between publications.

Outcome codes, per drug and row (what the paper writes, not what the drug did):
  B  benefit stated for this drug by name (given alone, or added as the one stated change)
  BC benefit stated for a named combination that contains it
  N  no benefit stated for this drug by name
  NC no benefit stated for a named combination that contains it
  A  adverse effect stated for this drug
  L  listed, no outcome tied to it (a global "refractory" sentence does not count)
  X  the paper contradicts itself
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# pmid, year, first author, depth, WWOX case rows in the publication (own, as printed), verbatim statement, note
PUBS = [
    ('24369382', 2014, 'Mallaret', 'targeted passages of full text (held PDF)', '6', '', 'No antiseizure drug named. Ataxia-with-epilepsy phenotype; the paper says family 1 was described before gene identification (PMID 17470496, abstract only, no drug named there).'),
    ('24456803', 2014, 'Abdel-Salam', 'targeted passages of full text (held XML)', '2', 'Seizures partially responded to valproate and lamotrigine. / ... could partially be controled by valproate and lamotrigine.', ''),
    ('25403906', 2015, 'Ben-Salem', 'abstract only', '1', '', 'No drug in the abstract. A later table (PMID 35792847) tabulates valproate and steroids for it; not counted here.'),
    ('25411445', 2015, 'Mignot', 'abstract only', '5', 'pharmacoresistant epilepsy starting in the 1st weeks of life', 'Statement covers the four null/null patients of the pooled families; no drug named.'),
    ('25716914', 2015, 'Valduga', 'abstract only', '2', '', 'No treatment named.'),
    ('26345274', 2015, 'Tabarki', 'abstract only', '5', 'intractable epilepsy', 'No drug named.'),
    ('27121845', 2016, 'Alkhateeb', 'abstract only', 'not stated', '', 'Intellectual-disability family; no seizure treatment in the abstract.'),
    ('27495153', 2016, 'Elsaadany', 'targeted passages of full text (held XML)', '2', 'A trial of antiepileptic medications including phenobarbitone, clonazepam, phenytoin and levetiracetam, all failed to control the seizures. / Antiepileptic medications including phenobarbitone, clobazam and topiramate showed partial response.', ''),
    ('28721938', 2017, 'Tarta-Arsene', 'targeted passages of full text (held text)', '1', 'treated with phenobarbital, with control of focal seizures, but persisting spasms ... Vigabatrine (VGB) was added to phenobarbital and the seizures and EEG were completely controlled for a month ... Synthetic ACTH was added, with complete control of seizures, however ... no motor or cognitive development was identified.', ''),
    ('29808465', 2018, 'Johannsen', 'targeted passages of full text (held PDF)', '2', 'still refractory to multiple antiepileptic drugs and to a ketogenic diet', 'One row names only the diet; the other names no drug.'),
    ('30094525', 2018, 'Serin', 'abstract only', '1', '', 'No drug in the abstract. PMID 35792847 tabulates vigabatrin, valproate, levetiracetam; not counted here.'),
    ('30361190', 2018, 'Shaukat', 'targeted passages of full text (held PDF)', '2', 'Vigabatrin was added and the spasms resolved, however, he soon developed other seizure types ... which improved after adding levetiracetam. / Phenobarbital was given and seizures improved. ... Vigabatrin was added with a partial response. ... despite being on four antiepileptic medications including vigabatrin, sodium valproate, clobazam, and phenobarbital.', ''),
    ('30746283', 2018, 'Ehaideb', 'targeted passages of full text (open XML)', '3', 'The seizure was refractory to antiepileptic medications.', 'No drug named.'),
    ('30356099', 2019, 'Piard', 'targeted passages of full text + four supplementary workbooks', '20', 'Drug resistance was reported in 19 of 20 (95%) patients.', 'No drug named in the body or in Supplemental Table 1; one row seizure free with the drug unnamed. Supplemental Table 3 re-tabulates earlier literature and is not counted.'),
    ('30362252', 2019, 'Davids', 'targeted passages of full text (open XML)', '1', 'Pharmacotherapeutics provided little relief to seizure activity but the child was optimized to a regimen of phenobarbital, topiramate, and pyridoxine.', ''),
    ('30853297', 2019, 'Weisz-Hubshman', 'targeted passages of full text (held PDF text)', '6', 'Various AED failed to control the seizures.', 'No drug named.'),
    ('31669195', 2019, 'Yang', 'abstract only', '1', '', 'No drug in the abstract. PMID 35792847 tabulates phenobarbital and levetiracetam; not counted here.'),
    ('32037574', 2020, 'Su', 'abstract only', '1', 'Although the seizures in our case can be controlled by phenobarbital and topiramate, the prognosis of WOREE is poor.', 'Age and duration of control not in the abstract.'),
    ('32051108', 2020, 'He', 'abstract only', '1', 'The seizures ... were refractory to drugs.', 'No drug named.'),
    ('34034642', 2021, 'Havali', 'abstract only', '6', '', 'No treatment in the abstract.'),
    ('35573960', 2022, 'Riva', 'targeted passages of full text (open XML) + supplementary table', '1', 'Several anti-seizure medications (ASM) were ineffective (i.e., valproate, vigabatrin, clonazepam, clobazam, levetiracetam, rufinamide, and CBD oil) or determined adverse events such as extreme drowsiness or increased secretions (i.e., phenobarbital, nitrazepam). Moreover, [omitted] cycles of ACTH had very poor results. The ketogenic diet did not significantly improve seizures and was suspended.', 'Order of the drugs is not printed.'),
    ('35712340', 2022, 'Sukkar', 'targeted passages of full text (open XML)', '1', '', 'No drug named.'),
    ('35792847', 2022, 'Al Baradie', 'targeted passages of full text (held HTML and PDF)', '9', 'See case_rows.tsv.', 'Its Table 3 re-tabulates 61 literature cases; only its own nine are counted.'),
    ('36537114', 2023, 'Chong', 'targeted passages of full text through held retrieval chunks; supplements not seen', '5', 'the institution of a ketogenic diet in patients 1, 2, and 4 notably improved seizure control / At 2years of age, seizures were poorly controlled with clobazam, vigabatrin, and zonisamide.', 'The paper says two of the five were published before and updated.'),
    ('36779245', 2023, 'Oliver', 'targeted passages of full text + supplements (no drug-response narrative in them)', '13', 'Epilepsy was resistant to antiseizure medications (ASMs) in all patients, except Patient 5. Different ASMs were used, single or in combination, with variable efficacy.', 'Table 2 lists drugs per patient, current ones underlined; no per-drug outcome. The paper says two of its patients were briefly reported before.'),
    ('37974179', 2023, 'Dong', 'targeted passages of full text (open XML)', '1', 'The administration of antiepileptic drugs (sodium valproate and topiramate tablet) was not effective.', ''),
    ('38407561', 2024, 'Nishino', 'abstract only', '1', 'Vitamin B6 and zonisamide were administered ... however, the seizures were not relieved. Despite altering the type and dosage of antiepileptic drugs and ACTH therapy, the seizures were intractable.', ''),
    ('39039877', 2024, 'Wang', 'abstract only (article in Chinese)', '12', '2 cases were seizure-free, and 9 cases still had seizures after multiple anti-seizure medications', 'No drug named; one death.'),
    ('39101447', 2024, 'You', 'targeted passages of full text (open XML)', '1', 'Levetiracetam [omitted] and phenobarbital [omitted] were administered ... There was no recurrence for about 3 months. ... She was treated with topiramate [omitted] and did not experience a recurrence for about 3 months. ... With vigabatrin [omitted] added to the treatment, epileptic seizures gradually decreased.', 'At 11 months the video-EEG recorded clinical seizures the parents had not noticed.'),
    ('39416860', 2024, 'Feng', 'targeted passages of full text (open XML)', '1', 'The patient was treated with [omitted] phenobarbital [omitted] and [omitted] levetiracetam [omitted]. The child was treated and discharged in good condition. But he died at the age of 6 months.', 'No seizure outcome stated.'),
    ('39507621', 2024, 'Teplyshova', 'targeted passages of full text (open XML)', '1', 'Various antiseizure medications have been prescribed: phenobarbital, valproic acid, carbamazepine, topiramate, levetiracetam, ethosuximide, and perampanel. No sustained positive effect of treatment was detected.', 'Adult. The negative covers the list, not each drug.'),
    ('40875931', 2025, 'Gao', 'abstract only', '50', '', 'Family questionnaire through the WWOX Foundation; the abstract reports no treatment. May include people also described elsewhere; not matched.'),
    ('41442931', 2026, 'Choi', 'abstract only', '2', 'Brain magnetic resonance imaging during vigabatrin treatment revealed new symmetrical signal changes in the globus pallidi and thalami consistent with VABAM.', 'Safety observation; seizure response to vigabatrin not stated.'),
    ('42092735', 2026, 'Serce Pehlevan', 'targeted passages of full text (open XML)', '1', 'Phenobarbital was initiated ... resulting in a marked reduction in seizure-like events. ... vigabatrin was added to phenobarbital; however, the patient continued to experience epileptic spasms ... After valproic acid was introduced, the frequency of spasms decreased ... Following the addition of clobazam, the spasms completely subsided.', 'Follow-up ends at 4 months of age (1 month seizure free).'),
    ('42193054', 2026, 'Sapuppo', 'targeted passages of full text (open XML)', '1', 'due to the persistence of seizures, treatment with levetiracetam as an ASM was initiated ... Based on the electrical pattern and the persistence of critical episodes, carbamazepine was added', 'Died before 3 months of age.'),
    ('42721537', 2026, 'Guevara', 'abstract only', '7', 'Epilepsy was drug-resistant in all.', 'No drug named.'),
    ('43135548', 2026, 'Shah', 'targeted passages of full text (open XML) + supplement', 'not counted', '', 'No antiseizure drug named for the WWOX family.'),
    # cohorts of mixed genetic causes that print a WWOX row
    ('29314763', 2018, 'Palmer', 'targeted passages of full text (open XML)', '1', '', 'No treatment on the WWOX row; the paper says the case was published before.'),
    ('30061856', 2018, 'Ko', 'targeted passages of full text (open XML)', '1', 'WWOX (1): 1/1 responder at 3, 6 and 12 months (Table 3); responder defined as at least 90% seizure reduction.', 'Ketogenic-diet cohort.'),
    ('31618474', 2019, 'Burgess', 'targeted passages of full text (open XML); supplements not retrievable from the open bucket', '1', '', 'Table 1: not seizure free; no drug on the row.'),
    ('31780880', 2019, 'Fernandez-Marmiesse', 'targeted passages of full text + supplement', '1', 'hard-to-control generalized seizures', 'No drug named.'),
    ('33336130', 2020, 'Mir', 'targeted passages of full text (open XML)', '1', '', 'WWOX named among the causes of children starting a ketogenic diet; no outcome by gene.'),
    ('34145886', 2021, 'Zou', 'targeted passages of full text + supplement', '2', '', 'No treatment on the WWOX rows.'),
    ('35715422', 2022, 'Yang', 'targeted passages of full text (open XML)', '1', 'Oxcarbazepine was effective for patients with SCN2A, ATP7A+WWOX, and PRRT2 mutations.', 'Table 3 WWOX row reads 0 seizure free, 0 reduced over 50%, 1 ineffective beside "1(OXC)" as effective drug; the row also carries an ATP7A variant.'),
    ('37095367', 2023, 'Bayanova', 'targeted passages of full text (open XML)', '1', '', 'No treatment stated.'),
    ('37583270', 2023, 'Nagarajan', 'targeted passages of full text (open XML)', '4', 'Table 4, WWOX rows: "response with VGB"; "responded to initial hormonal therapy, relapse, response with NZ"; "failed initial hormonal therapy, response with ZON"; "failed initial hormonal therapy, poor responder, Failed KD".', 'Infantile epileptic spasms cohort; abbreviations expanded from the table key.'),
    ('38250573', 2023, 'Krygier', 'targeted passages of full text (open XML)', '1', '', 'No drug on the WWOX row.'),
    ('38256219', 2024, 'Vetri', 'targeted passages of full text (open XML)', '1', 'Table row #007, AED column: "PH, LVT, PHT, GVG".', '"PH" is not in the paper abbreviation key and is not assigned; GVG is vigabatrin by the key. No outcome.'),
    ('38374498', 2024, 'Majethia', 'targeted passages of full text (open XML); supplements not retrievable', '1', '', 'No drug on the WWOX row.'),
    ('40083435', 2025, 'Kava', 'targeted passages of full text + supplement', '1', '', 'No treatment on the WWOX row.'),
    ('40126049', 2025, 'Cerulli Irelli', 'targeted passages of full text + supplement', '3', 'WWOX (3 pts): mean seizure reduction 41.7% (SD 38.2); 50% responder rate 2/3; CGI improvement 2/3 (Table 2).', 'Add-on cannabidiol, retrospective multicentre.'),
    ('40429983', 2025, 'Sabau', 'targeted passages of full text (open XML)', 'not stated', '', 'WWOX listed under genetic results with drug impact; no drug for it.'),
    ('40565516', 2025, 'Tozkir', 'targeted passages of full text + supplement', '1', '', 'No treatment on the WWOX row.'),
    ('40884527', 2025, 'Beretti', 'targeted passages of full text (open XML)', '2', '', 'No treatment by gene.'),
    ('41153369', 2025, 'Sunnetci-Akkoyunlu', 'targeted passages of full text (open XML)', '2', '', 'No treatment on the WWOX rows.'),
    ('42334048', 2026, 'Villanueva', 'targeted passages of full text (open XML)', '1', '', 'WWOX among the etiologies of a fenfluramine cohort; no outcome by gene.'),
    ('42394473', 2026, 'Karaer', 'targeted passages of full text (open XML)', '2', '', 'One WWOX row marked drug resistant; no drug named.'),
]

ABBR = {'PB': 'phenobarbital', 'LEV': 'levetiracetam', 'VPA': 'valproate', 'VGB': 'vigabatrin', 'TPM': 'topiramate',
        'CLB': 'clobazam', 'CZP': 'clonazepam', 'LTG': 'lamotrigine', 'CBZ': 'carbamazepine', 'PHT': 'phenytoin',
        'ZNS': 'zonisamide', 'KD': 'ketogenic diet', 'ACTH': 'ACTH', 'STER': 'corticosteroid (oral/unspecified)',
        'ESM': 'ethosuximide', 'PER': 'perampanel', 'RFM': 'rufinamide', 'CBD': 'cannabidiol', 'NZP': 'nitrazepam',
        'LCM': 'lacosamide', 'MDZ': 'midazolam', 'DZP': 'diazepam', 'OXC': 'oxcarbazepine', 'BRV': 'brivaracetam',
        'B6': 'pyridoxine', 'FFA': 'fenfluramine'}

R = []  # pmid, label as the paper prints it, drugs 'CODE:outcome' in printed order, age at start / at response, response, development


def row(pmid, label, drugs, ages='not stated', response='', dev='not stated'):
    R.append((pmid, label, drugs, ages, response, dev))


row('24456803', 'II:1', 'VPA:BC LTG:BC', 'seizures from 40 days; drug start not stated', 'partial control')
row('24456803', 'II:4', 'VPA:BC LTG:BC', 'seizures from 2 months; response described at 12 months', 'partial response', 'severe delay')
row('27495153', 'Patient 1', 'PB:N CZP:N PHT:N LEV:N', 'seizures from 7 weeks', 'all failed', 'severe impairment')
row('27495153', 'Patient 2', 'PB:BC CLB:BC TPM:BC', 'seizures from 7 weeks', 'partial response; intractable at 16 months')
row('28721938', 'single case', 'PB:B VGB:B ACTH:B', 'PB at 4 weeks; seizure free at 6 months', 'PB controlled focal seizures only; VGB full control for one month then relapse; ACTH full seizure control, EEG still abnormal; seizures returned when PB taper was considered and later resisted all drugs', 'no motor or cognitive development')
row('29808465', 'Patient 2', 'KD:N', 'spasms from 2 months; status at 10 years', 'refractory to drugs and diet', 'no development')
row('30361190', 'Case 1', 'STER:B VGB:B LEV:B', 'steroid at about 7 months', 'steroid partial; spasms resolved with VGB; later seizure types improved with LEV; infrequent seizures at 2 years', 'profound delay at 2 years')
row('30361190', 'Case 2', 'PB:B VGB:B VPA:NC CLB:NC', 'PB at about 5 weeks; VGB at 4 months', 'PB improved; VGB partial; spasms at 11 months on VGB, VPA, CLB, PB', 'profound delay')
row('30362252', 'single case', 'PB:NC TPM:NC B6:NC', 'seizures from 2 weeks', 'little relief')
row('32037574', 'single case', 'PB:BC TPM:BC', 'not in abstract', 'seizures controlled (duration not in abstract)', 'poor prognosis stated')
row('35573960', 'single case', 'VPA:N VGB:N CZP:N CLB:N LEV:N RFM:N CBD:N PB:A NZP:A ACTH:N KD:N', 'not stated per drug', 'ineffective; PB and nitrazepam adverse (drowsiness or secretions)', 'multi-daily seizures')
row('35792847', 'Patient 1.1', 'LEV:B', 'seizures from 6 months; controlled at 9 years 9 months', 'one seizure every 6-10 months; longest seizure-free interval 21 months', 'profound delay')
row('35792847', 'Patient 1.2', 'PB:L TPM:L LTG:L CBZ:L LEV:L CLB:L', 'seizures from 6 months', 'tonic seizures several times a week on the last three', 'global delay')
row('35792847', 'Patient 2.1', 'VGB:B', 'started at onset (2 months)', 'controlled; myoclonic seizures on a later EEG', 'no visual fixation')
row('35792847', 'Patient 2.2', 'LEV:L VGB:B', 'LEV then VGB after hypsarrhythmia (onset 2 months)', 'controlled on VGB', 'non-verbal, non-ambulatory')
row('35792847', 'Patient 3.1', 'PB:N CZP:N TPM:N KD:B', 'onset 2 months; diet after 14 months of age or later', 'refractory to the drugs; responded well to the diet', 'non-verbal, non-ambulatory')
row('35792847', 'Patient 3.2', 'PB:L LEV:L VPA:L', 'not stated', 'no outcome', 'profound delay')
row('35792847', 'Patient 4', 'LEV:BC TPM:BC VPA:L', 'onset 6 months', 'myoclonic and focal seizures controlled on LEV and TPM')
row('35792847', 'Patient 5', 'VPA:L TPM:L CZP:L VGB:L', 'onset 40 days', 'no outcome after VGB was added', 'delay and regression')
row('35792847', 'Patient 6', 'VGB:B KD:L', 'VGB at onset (3 weeks); diet at 11 months', 'VGB controlled; breakthrough with fever; seizure free about 9 months at last visit while on the diet', 'globally delayed')
row('36537114', 'Patient 1', 'KD:B', 'not stated', 'notably improved seizure control', 'profound delay')
row('36537114', 'Patient 2', 'KD:B', 'not stated', 'notably improved seizure control', 'profound delay')
row('36537114', 'Patient 4', 'KD:B', 'not stated', 'notably improved seizure control', 'profound delay')
row('36537114', 'text patient (number not resolved on the held surface)', 'CLB:NC VGB:NC ZNS:NC', 'at 2 years', 'poorly controlled', 'severely impaired')
OLIVER = ['PB VPA RFM VGB PHT', 'LEV VPA LTG CLB CBZ ACTH CZP', 'VGB VPA LEV CZP', 'PB RFM LEV CBZ', 'VPA LEV',
          'CLB TPM CBD MDZ PER PB LEV CZP OXC VGB LCM ESM LTG DZP', 'LTG ZNS CLB LCM MDZ PHT PB STER ACTH TPM KD VGB VPA LEV',
          'VGB PB DZP', 'LEV OXC CBD', 'LEV VGB CBD', 'CLB LCM CBD LEV CBZ STER VGB KD VPA', 'VPA KD PB LEV TPM CLB MDZ',
          'VPA LTG BRV VGB LEV CLB TPM PER']
ONSET = ['2 d', '34 d', '2 m', '7 d', '1 m', '2.5 m', '17 d', '14 d', '10 m', '4 m', '1 d', '2 m', '4 m']
for i, d in enumerate(OLIVER, 1):
    row('36779245', 'Patient %d' % i, ' '.join(x + ':L' for x in d.split()), 'seizure onset %s; drug ages not printed' % ONSET[i - 1],
        'not drug resistant (current VPA; LEV stopped)' if i == 5 else 'drug resistant; no per-drug outcome')
row('37974179', 'single case', 'VPA:NC TPM:NC', 'seizures from 15 days', 'not effective')
row('38407561', 'single case', 'B6:NC ZNS:NC ACTH:N', 'early infancy', 'seizures not relieved; intractable', 'severe delay')
row('39101447', 'single case', 'LEV:BC PB:BC TPM:B VGB:B', 'LEV+PB at onset (19 days); TPM at 5 months; VGB at 8 months', 'about 3 months without recurrence on LEV+PB; about 3 months after TPM; seizures decreased with VGB, none visible at 13 months, some still on EEG at 11 months', 'no motor milestones')
row('39416860', 'single case', 'PB:L LEV:L', 'not stated', 'no seizure outcome; died at 6 months')
row('39507621', 'single case', 'PB:L VPA:L CBZ:L TPM:L LEV:L ESM:L PER:L', 'not stated per drug', 'no sustained positive effect of the list; spasms and autonomic seizures stopped by 1.5 years (not attributed)', 'severe')
row('41442931', 'child 1', 'VGB:A', 'not in abstract', 'MRI signal changes during vigabatrin', 'profound delay')
row('41442931', 'child 2', 'VGB:A', 'not in abstract', 'MRI signal changes during vigabatrin', 'profound delay')
row('42092735', 'single case', 'PB:B VGB:N VPA:B CLB:B', 'PB after day 14; seizure free 1 month at age 4 months', 'PB marked reduction; spasms continued with VGB; fewer with VPA; ceased after CLB was added', 'movement disorder persisted')
row('42193054', 'single case', 'LEV:N CBZ:L', 'neonatal', 'seizures persisted; drug resistant', 'died before 3 months')
row('30061856', 'WWOX (1)', 'KD:B', 'cohort row', 'at least 90% reduction at 3, 6 and 12 months')
row('35715422', 'Patient 10', 'OXC:X', 'seizure onset 3.5 months', 'text: effective; table: ineffective column')
row('37583270', 'row 37', 'STER:N VGB:B', 'seizures from 2 months; seizure free at 12 months', 'hormonal therapy failed; response with vigabatrin')
row('37583270', 'row 38', 'STER:B NZP:B', 'spasms from 3 months; seizure free at 12 months', 'hormonal response then relapse; response with nitrazepam', 'non-ambulatory')
row('37583270', 'row 39', 'STER:N ZNS:B', 'seizures from 2 months; seizure free at 6 months', 'hormonal therapy failed; response with zonisamide; spasms persisted in outcome column')
row('37583270', 'row 40', 'STER:N KD:N', 'spasms from 2 months; at 30 months', 'poor responder; diet failed', 'non-ambulatory')
row('38256219', '#007', 'LEV:L PHT:L VGB:L', 'age 7 at testing', 'no outcome (a fourth abbreviation, PH, is not defined by the paper)', 'severe')
row('40126049', 'WWOX (3 pts), responders', 'CBD:B', 'add-on', 'at least 50% reduction (2 of 3)')
row('40126049', 'WWOX (3 pts), responders (second)', 'CBD:B', 'add-on', 'at least 50% reduction (2 of 3)')
row('40126049', 'WWOX (3 pts), non-responder', 'CBD:N', 'add-on', 'below 50% reduction')
row('33336130', 'WWOX (1)', 'KD:L', 'cohort row', 'no outcome by gene')
row('42334048', 'WWOX (1)', 'FFA:L', 'cohort row', 'no outcome by gene')


def write(name, header, rows):
    with open(os.path.join(HERE, name), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_NONE, quotechar=None, escapechar='\\')
        w.writerow(header)
        w.writerows(rows)


meta = {p[0]: p for p in PUBS}
write('publications.tsv', ['pmid', 'year', 'first_author', 'depth', 'wwox_case_rows', 'rows_naming_a_drug', 'statement_verbatim', 'note'],
      [[p[0], p[1], p[2], p[3], p[4], sum(1 for r in R if r[0] == p[0]), p[5] or '-', p[6] or '-'] for p in sorted(PUBS, key=lambda p: (p[1], p[0]))])
write('case_rows.tsv', ['pmid', 'first_author', 'year', 'label_in_paper', 'drugs_in_printed_order_with_outcome_code', 'age_at_start_or_response', 'stated_response', 'development'],
      [[r[0], meta[r[0]][2], meta[r[0]][1], r[1], r[2], r[3], r[4] or '-', r[5]] for r in sorted(R, key=lambda r: (meta[r[0]][1], r[0]))])

CODES = ['B', 'BC', 'N', 'NC', 'A', 'X', 'L']
tab = {}
for r in R:
    seen = set()
    for tok in r[2].split():
        d, c = tok.split(':')
        assert d in ABBR and c in CODES and d not in seen, (r[0], r[1], tok)
        seen.add(d)
        t = tab.setdefault(d, {'rows': 0, 'pubs': set(), 'bpubs': set(), **{k: 0 for k in CODES}})
        t['rows'] += 1
        t[c] += 1
        t['pubs'].add(r[0])
        if c in ('B', 'BC'):
            t['bpubs'].add(r[0])
for d in ABBR:  # drugs the assignment names are reported even at zero
    tab.setdefault(d, {'rows': 0, 'pubs': set(), 'bpubs': set(), **{k: 0 for k in CODES}})
out = []
for d, t in sorted(tab.items(), key=lambda kv: (-kv[1]['rows'], kv[0])):
    out.append([ABBR[d], t['rows'], len(t['pubs']), t['B'], t['BC'], t['N'], t['NC'], t['A'], t['X'], t['L'], len(t['bpubs'])])
for name in ('memantine', 'clemastine', 'lithium'):
    out.append([name, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
write('drug_counts.tsv', ['drug', 'case_rows', 'publications', 'benefit_by_name', 'benefit_in_named_combination', 'no_benefit_by_name',
                          'no_benefit_in_named_combination', 'adverse', 'self_contradiction', 'listed_only', 'publications_stating_any_benefit'], out)
named = [r for r in R]
attributed = sum(1 for r in named if any(t.split(':')[1] != 'L' for t in r[2].split()))
print('publications', len(PUBS), '| rows naming a drug or diet', len(named), '| rows with any outcome tied to a named drug', attributed,
      '| publications contributing rows', len({r[0] for r in named}))
for o in out:
    print('\t'.join(map(str, o)))
