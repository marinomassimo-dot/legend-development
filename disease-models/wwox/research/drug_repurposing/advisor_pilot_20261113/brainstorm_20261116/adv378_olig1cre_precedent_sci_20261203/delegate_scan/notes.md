# Delegate scan notes (PubMed, 2026-12-03)

Hits are total_count reported by the tool. Short queries; tool ANDs terms.

| # | Query string | Hits |
|---|---|---|
| 1 | oligodendrocyte seizures knockout mice | 36 |
| 2 | connexin47 connexin32 double knockout seizures | 0 |
| 3 | Kir4.1 oligodendrocyte seizures conditional | 1 |
| 4 | Tsc1 OR Pten oligodendrocyte myelin seizures | 3098 (OR spread; unusable) |
| 5 | shiverer seizure threshold | 4 (all irrelevant: meperidine, rocuronium) |
| 6 | Myrf conditional knockout seizures | 0 |
| 7 | Dicer oligodendrocyte seizures tremor | 0 |
| 8 | Plp1 mutant mice seizures | 1 |
| 9 | kindling demyelination oligodendrocyte precursor | 1 |
| 10 | epilepsy mouse myelin loss after seizures | 2 |
| 11 | oligodendrocyte-specific deletion hyperexcitability | 0 |
| 12 | myelin deficit no seizures oligodendrocyte conditional | 1 |
| 13 | Tsc1 oligodendrocyte hypomyelination | 6 |
| 14 | Pten oligodendrocyte hypermyelination seizures | 1 |
| 15 | Gjc2 OR Gjb1 OR connexin47 oligodendrocyte seizure | 491 (OR spread; top 8 not opened) |
| 16 | Olig1-Cre Pdk1 oligodendrocyte seizures | 0 |
| 17 | OPC deletion mice epilepsy | 0 |
| 18 | pilocarpine OR kainate oligodendrocyte myelin hippocampus mice | 10765 (OR spread; top 8 not opened) |
| 19 | Mbp shiverer EEG epilepsy | 0 |
| 20 | Olig2-Cre knockout seizures hypomyelination | 0 |

## Reading depth
- PMC body (Europe PMC fullTextXML, grepped with python3 -I): PMC5903864 (Larson 2018), PMC12861014 (Bartel 2026), PMC6167053 (eLife 2018 Kir4.1; seizure and Cre passages only). That is 3 body reads, not the requested 6.
- Everything else abstract only (labelled in models.tsv).

## Access failures
- Europe PMC fullTextXML returned HTTP 500 for PMC13154311 (Tubb4a), PMC4305468 (Sox10 gray tremor), PMC6725991, PMC8482862 (the last two were not requested by me; they appear in the scratch folder, probably from a parallel session writing to the same job scratch dir). PubMed tool get_full_text_article for PMC13154311 returned empty full_text. No 403 or challenge page was met. PMC10566302 (Ank2) was requested but its file was not opened (budget).
- The folder $CLAUDE_JOB_DIR/tmp/ft also holds files I did not write (other PMC ids); ignored.

## Key findings (stated from the record)
- Kir4.1 deleted in mature OL (Mog-iCre): spontaneous and fatal seizures, lower threshold, with normal myelin and normal OL density (Larson 2018). Against "myelin deficit upstream"; for OL ion homeostasis upstream.
- Kir4.1 Olig2-Cre and Cnp-Cre cKO (eLife 2018, PMID 30204081): generalized seizures from about 3 months, lethality by 6 months, with axonal damage.
- Slc35a2 Olig2-Cre: hypomyelination patches at P15, P21, P60; spontaneous seizures on EEG at P90-P100; PTZ-sensitive adults. No early EEG, so seizure onset age is not mapped and "OL first" is shown only as examined ages.
- Acquired: cuprizone demyelination followed by interictal spikes and seizures (abstract only); PTZ kindling with reported demyelination (abstract only).

## Rejected or not usable
- Connexin 32/47 double KO: 0 PubMed hits for the seizure query; not verified, dropped.
- Myrf conditional, Dicer in OL, Mbp shiverer EEG: 0 hits; dropped (shiverer hits were unrelated drug papers).
- Plp1 mutants: only a Foxg1 ASO paper (PMID 39409184; Plp1 overexpression, seizure susceptibility, not an OL-first lesion); not tabulated.
- NgR1 KO TBI (40233041), sevoflurane (39789243), neuronal Tsc1 (28183733), Tsc1 remyelination (28694334), Slc35a2 in utero electroporation (38909838; neuronal): not OL-lineage lesion with seizure order.
- Tsc1 OL-lineage and Rptor/Rictor papers (27416896, 24948799) and Pten Olig2-Cre (24395742): no seizure statement in the abstract; recorded as other, NOT as against-precedents. Class C is thus nearly empty (only Tmem151a Olig2-cKO, a weak, neuronal-gene case).

## Could not confirm
Onset ages of the first seizure and of the first OL lesion for every abstract-only row; unit n for most rows; Cre specificity quotes for Tubb4a, Sox10, cuprizone, kindling rows; whether Tsc1 or Pten OL-lineage lines were ever examined for seizures; the Olig1-Cre Pdk1 primary (PMID 33276084) and the 2026 anchor paper (not searched in PubMed beyond a 0-hit query); first authors of several records (author lists not printed); Kir4.1 cKO seizure onset in the Mog-iCre line; 6 requested body reads (3 done); connexin32/47, Myrf, Dicer, shiverer seizure phenotypes (no hits, not a statement that none exist).
