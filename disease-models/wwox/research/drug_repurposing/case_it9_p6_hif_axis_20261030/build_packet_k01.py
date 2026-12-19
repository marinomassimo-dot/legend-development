#!/usr/bin/env python3
"""Writes cards/K01_hif_axis_glycolytic_shift.packet.json (IT9 P6) and builds the card with the bridge. Deterministic, offline, stdlib.

  build_packet_k01.py           write the packet and the card
  build_packet_k01.py --check   exit 1 if either stored file differs from a fresh build
  build_packet_k01.py --help

The packet is a hand-authored statement in the shape of framework/scripts/repurposing_bridge.py (schema 1). Every sentence below is taken from the case record
(README.md of this directory) and the sources it names; nothing here is a result of this script. Proposed, not performed; no efficacy claim.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DR = HERE.parent
ROOT = HERE.parents[4]
CARD_ID = "K01_hif_axis_glycolytic_shift"
CASE = "disease-models/wwox/research/drug_repurposing/case_it9_p6_hif_axis_20261030/README.md"
P4CE = "disease-models/wwox/research/drug_repurposing/qualification_it9_p4c_e_20261030"
HIF10 = "disease-models/wwox/research/drug_repurposing/hif_it10_p21_20261031"

CTX_ORG = {"disease_id": "WWOX-deficient human cerebral organoid model (engineered knockout; NOT a patient allele)", "genotype": "WWOX knockout versus wild type (4 versus 2 libraries, one laboratory)",
           "species": "human", "cell_type": "cerebral organoid, bulk RNA", "developmental_stage": "organoid, culture week 15"}


def packet() -> dict:
    return {
        "schema_version": 1,
        "axis": "K / IT9 P6 case: the HIF axis in the glycolytic shift (Q2)",
        "route": "BENEFICIO_PRECOCE",
        "mission_dimensions": {
            "track": "A",
            "track_definition": "mission.md section 5: Track A = variant-independent WWOX loss of function; Track B = variant or allele-class specific (e.g. the Q230P missense class); Track C = repurposing, which is a method of reaching A or B, not a third lesion class",
            "route": "BENEFICIO_PRECOCE",
            "route_definition": "RECUPERO_PROFONDO = deep recovery of the lost function; BENEFICIO_PRECOCE = concrete partial benefit, symptomatic control or protection of function, with paediatric feasibility and time in view",
            "route_note": "A mechanism experiment about whether the HIF-dependent part of the glycolytic shift is adaptive or harmful: partial benefit at best, and only if the shift is harmful. Not deep recovery. Track B: none.",
            "the_two_dimensions_are_independent": "a card keeps both: a variant-independent lever can be a partial-benefit lever, and a lesion-specific one can aim at deep recovery",
        },
        "candidate": {"id": "P6-K-01", "name": "HIF axis lowering (genetic HIF1A and EPAS1 knockdown; PX-478-class lever) in the glycolytic shift, with a prolyl-hydroxylase inhibitor as a conditional arm (the disease direction is not established): a mechanism experiment, not a treatment"},
        "disease_assertions": [
            {"id": "DA-K01-001", "target_id": "HIF-1alpha protein and HIF target genes", "endpoint": "HIF-1alpha protein (normoxia) and HIF target transcripts; glucose uptake after HIF1A knockdown",
             "direction": "INCREASE", "source": "PMID 25012504 (Abu-Remaileh 2014): Wwox-null mouse embryonic fibroblasts, MCF7 WWOX knockdown, brown fat and muscle of Wwox-null mice; NOT a neural cell type",
             "locator": "disease-models/wwox/research/deepdive_manifests/PMID25012504.json; needs.json NEED-PDH-PYRUVATE-AXIS observation O1; case record section 2",
             "epistemic_status": "DATO", "reading_depth": "complete_fulltext_read",
             "context": {"disease_id": "Wwox-null mouse cells and tissues (non-neural, proliferative)", "genotype": "Wwox-null versus wild type", "species": "mouse and human cell line", "cell_type": "embryonic fibroblast; MCF7; brown fat; muscle", "developmental_stage": "embryonic fibroblast and adult tissue"},
             "measured_result_note": "HIF-1alpha protein is readily detected in the NUCLEI of knockout MEFs in normoxia and barely in wild type (qualitative nuclear-fraction detection), with less hydroxylation; HIF targets are higher; HIF1A knockdown rescues glucose uptake in the knockout MEFs; the difference disappears under hypoxia. HIF1A mRNA is comparable in skeletal muscle of knockout and wild-type mice (the paper's statement is for muscle, not MEFs). In knockout mice digoxin RAISES blood glucose (reversing their low glucose) and lowers GLUT1 and PHD3 expression. No neural cell type was examined.",
             "receipt": "FTR-20260814-25012504-01", "evidence_scope": "WWOX_BIOLOGY_OTHER_CONTEXT"},
            {"id": "DA-K01-002", "target_id": "EPAS1, HK2, SLC2A1, ARNT, HIF1A transcripts", "endpoint": "ratio of normalised counts, knockout over wild type", "direction": "INCREASE",
             "source": "GSE156243, the deposit of the 2021 organoid paper (PMID 34268881); descriptive extraction in the IT9 P4c-e package (organoid_target_gene_rows.tsv); not an evaluation by reversal of any gene set",
             "locator": P4CE + "/organoid_target_gene_rows.tsv; " + P4CE + "/records/E-01_PX-478.md section 6; " + HIF10 + "/premises_it10_p21.tsv a2, a3; " + HIF10 + "/maturity_stress_check_it10_p21.tsv",
             "epistemic_status": "INFERENZA", "reading_depth": "queried_not_full_read", "context": CTX_ORG,
             "measured_result_note": "EPAS1 3.80 times, HK2 4.73 times, SLC2A1 2.67 times, ARNT 1.46 times; HIF1A mRNA 0.84 times (flat, as expected for a protein-level axis); PDK1 0.78 times. Four versus two libraries, one laboratory; the glycolytic genes also fall with elapsed culture time in unperturbed spheroids, so composition or maturity can contribute. IT10 P2.1 (premises a2, a3): the elevation is selective, a partly canonical hypoxia-response pattern and not a uniform glycolytic upshift (ADM, HK2, P4HA1, SLC2A1, BHLHE40, ANKRD37, EGLN3, DDIT4 up; PGK1, ALDOA, ENO1, PKM, PFKP, NDRG1, CA9 flat), compatible with HIF activity, with oxygen limitation of the organoid and with MYC (MYC +0.56 log2); the knockout's offsets in 12 progenitor and neuronal marker genes predict only a small maturity-related shift (median +0.08 to +0.16 log2 for HK2, SLC2A1, LDHA) against the observed +2.18, +1.40 and +0.75, which makes marker-measured maturity a minor contributor but does not exclude composition by unmeasured subpopulations or culture state (exploratory, calibration from another laboratory). HK2, SLC2A1 and PDK1 belong to the six-gene IT7 readout (guard IT7_READOUT6): they are observations here and cannot be used to evaluate any compound.",
             "evidence_scope": "COMPUTATIONAL_RESULT"},
            {"id": "DA-K01-003", "target_id": "HIF1A activity and expression readouts (HRE-luciferase, HIF1A mRNA, total HIF-1alpha by immunocytochemistry) and lactate", "endpoint": "HRE-luciferase activity; HIF1A mRNA; total HIF-1alpha (ICC); lactate in medium, by condition", "direction": "INCREASE",
             "source": "PMID 35328751 (Baryla 2022): human skin fibroblast line 1BR.3.N transduced with WWOX sgRNA/Cas9, a polyclonal puromycin-selected pool that the paper calls knockout (WWOX protein about 8.5-fold lower, mRNA about 3-fold lower; non-neural); normoxia or hypoxia by normo- or hyperglycaemia",
             "locator": "disease-models/wwox/research/deepdive_manifests/PMID35328751.json entries 0 and 4; " + HIF10 + "/premises_it10_p21.tsv b4; needs.json NEED-PDH-PYRUVATE-AXIS observation O2",
             "epistemic_status": "DATO", "reading_depth": "partial_fulltext_read",
             "context": {"disease_id": "human fibroblast WWOX sgRNA line (non-neural)", "genotype": "WWOX sgRNA CRISPR/Cas9 lentivirus versus control (polyclonal puromycin-selected pool)", "species": "human", "cell_type": "fibroblast line 1BR.3.N", "developmental_stage": "cell line"},
             "measured_result_note": "Restated 2026-10-31 (IT10 P2.1 and an independent verification of the source; Results 2.2 to 2.6 and Methods 4.2 read, figures not viewed). HRE-luciferase activity is HIGHER in the WWOX-depleted pool in 3 of 4 conditions; HIF1A mRNA is 1.5 to 1.9-fold higher (significant in 2 of 4); total HIF-1alpha by immunocytochemistry is higher in 2 conditions (the normoxia ones); lactate is higher in all four. The cytoplasmic and nuclear blots are separate assertions (DA-K01-005, DA-K01-006) and do not agree with these readouts on compartment. The earlier card text reported only the cytoplasmic decrease. Two laboratories (this one and the MEF paper) and no neural cell are not five confirmations. HIF-1alpha and HIF-2alpha protein have not been measured in any WWOX-deficient MAMMALIAN neural cell (one fly neuronal readout exists, DA-K01-008).",
             "receipt": "FTR-20261026-35328751-05", "evidence_scope": "WWOX_BIOLOGY_OTHER_CONTEXT"},
            {"id": "DA-K01-005", "target_id": "cytoplasmic HIF-1alpha protein (western blot)", "endpoint": "cytoplasmic HIF-1alpha protein by condition", "direction": "DECREASE",
             "source": "PMID 35328751 (Baryla 2022): the same polyclonal WWOX sgRNA fibroblast pool; fractionated blot, 6 h, one repetition shown",
             "locator": "disease-models/wwox/research/deepdive_manifests/PMID35328751.json entry 9 and entry 11 (Figure 6a, hand readings); " + HIF10 + "/premises_it10_p21.tsv b4",
             "epistemic_status": "DATO", "reading_depth": "partial_fulltext_read",
             "context": {"disease_id": "human fibroblast WWOX sgRNA line (non-neural)", "genotype": "WWOX sgRNA CRISPR/Cas9 lentivirus versus control (polyclonal puromycin-selected pool)", "species": "human", "cell_type": "fibroblast line 1BR.3.N", "developmental_stage": "cell line"},
             "measured_result_note": "Cytoplasmic HIF-1alpha is LOWER in two of four conditions (about two-fold in normoxia with normoglycaemia, p below 0.01, and nearly two-fold in hypoxia with normoglycaemia, p below 0.001); no significant difference is reported for the other two; one blot repetition is shown. It is the cytoplasmic pool, whereas the MEF increase is nuclear: different compartments, so this neither confirms nor cleanly contradicts the MEF observation.",
             "receipt": "FTR-20261026-35328751-05", "evidence_scope": "WWOX_BIOLOGY_OTHER_CONTEXT"},
            {"id": "DA-K01-006", "target_id": "nuclear HIF-1alpha protein (western blot)", "endpoint": "nuclear HIF-1alpha protein by condition", "direction": "NO_CHANGE",
             "source": "PMID 35328751 (Baryla 2022): the same polyclonal WWOX sgRNA fibroblast pool; fractionated blot",
             "locator": "disease-models/wwox/research/deepdive_manifests/PMID35328751.json entry 4 (Results 2.6.1); " + HIF10 + "/premises_it10_p21.tsv b4",
             "epistemic_status": "DATO", "reading_depth": "partial_fulltext_read",
             "context": {"disease_id": "human fibroblast WWOX sgRNA line (non-neural)", "genotype": "WWOX sgRNA CRISPR/Cas9 lentivirus versus control (polyclonal puromycin-selected pool)", "species": "human", "cell_type": "fibroblast line 1BR.3.N", "developmental_stage": "cell line"},
             "measured_result_note": "The Results say, verbatim, \"We didn't observed WWOX influence on HIF1\u03b1 protein in nuclear fraction\": no difference was observed (the authors' wording; not a demonstrated equivalence). The authors' Discussion nevertheless states that WWOX knock-out leads to increased HIF1A mRNA and protein together with its translocation to the nucleus, which their own fractionated blot does not show; what survives of that sentence is the HRE reporter and mRNA result (DA-K01-003).",
             "receipt": "FTR-20261026-35328751-05", "evidence_scope": "WWOX_BIOLOGY_OTHER_CONTEXT"},
            {"id": "DA-K01-007", "target_id": "HIF-axis and glycolysis transcripts (Hif1a, Epas1, Hk2, Slc2a1, Ldha, Pgk1, Ndrg1, P4ha1), mouse brain at P17", "endpoint": "log2 ratio of TPM, Wwox-deleted over control, four contrasts", "direction": "DECREASE",
             "source": "GSE158681 and GSE158682 (P17 Wwox conditional and germline deletion brain; inputs identical to the IT6 P4 analysis by sha256), computed anew in IT10 P2.1; NOT the organoid",
             "locator": HIF10 + "/mouse_p17_hif_genes_it10_p21.tsv; " + HIF10 + "/premises_it10_p21.tsv a6",
             "epistemic_status": "INFERENZA", "reading_depth": "queried_not_full_read",
             "context": {"disease_id": "Wwox-deleted mouse brain (neuron-targeted, progenitor-targeted and germline deletion; hippocampus and cortex)", "genotype": "Wwox deletion versus control, 2 to 3 knockout versus 2 to 4 control animals", "species": "mouse", "cell_type": "bulk brain tissue", "developmental_stage": "P17"},
             "measured_result_note": "A COUNTER-OBSERVATION to the organoid rows: no elevation of HIF-axis or glycolysis transcripts in any of four contrasts; Hif1a within +-0.2 log2, Hk2 flat (-0.01 to +0.35), Epas1 lower (-0.21 to -0.58, animal-separated in 3 of 4), Slc2a1, Ldha and Pgk1 lower, Ndrg1 and P4ha1 lower in all four, Gfap higher. Caveats: bulk tissue and TPM; the animals come from lines with severe epilepsy and death at 3 to 4 weeks; background differences between control groups; no protein; gliosis and hypomyelination change composition. It does not side with the organoid: a species or in-vivo-versus-organoid disagreement is the largest unresolved fact of this axis. Exploratory, post hoc (IT10 P2.1 disclosure).",
             "evidence_scope": "COMPUTATIONAL_RESULT"},
            {"id": "DA-K01-008", "target_id": "sima:GFP (the single Drosophila HIF-alpha) fluorescence, adult fly brain", "endpoint": "whole-brain ROI fluorescence of a sima:GFP reporter after neuronal Wwox knockdown, amyloid-beta 42 background", "direction": "NO_CHANGE",
             "source": "PMID 42909904 (Lucas-Clarke 2026), Results (Figure 5F and G), Methods (imaging of the sima:GFP reporter) and supplementary stock table",
             "locator": "disease-models/wwox/research/deepdive_manifests/PMID42909904.json entries 66, 67 and 68; " + HIF10 + "/premises_it10_p21.tsv b7",
             "epistemic_status": "DATO", "reading_depth": "partial_fulltext_read",
             "context": {"disease_id": "Drosophila neuronal Wwox knockdown in an amyloid-beta 42 background (not a DEE model)", "genotype": "pan-neuronal Wwox RNAi versus control, with human amyloid-beta 42 transgene", "species": "Drosophila", "cell_type": "adult fly brain", "developmental_stage": "day 14, normoxia"},
             "measured_result_note": "No change (t = 0.6623, P = 0.5185, N = 7 to 9 brains; amyloid background, one genotype pair, normoxia, not measured without the transgene or under hypoxia). The reporter's identity is internally inconsistent in the paper: the Results (and legend) say 'endogenously tagged sima:GFP', the Methods name 'the genetically encoded reporter line UAS-sima:GFP' (a driver-expressed transgene, whose level reports protein stability and not transcription), and the stock table lists a GFP-tagged sima PBac line (BDSC 42672). Sima is the single fly HIF-alpha, so no HIF-1 versus HIF-2 split is possible. The authors attribute the lactate rise to Atf4, not to sima. The only neural HIF-alpha protein readout in a WWOX-loss model, invertebrate, and not evidence of absence in mammals.",
             "evidence_scope": "WWOX_BIOLOGY_OTHER_CONTEXT"},
            {"id": "DA-K01-009", "target_id": "hallmark gene sets HYPOXIA, APOPTOSIS and GLYCOLYSIS (GSEA), Wwox P47T homozygote brain regions", "endpoint": "hallmark gene-set enrichment in prefrontal cortex, cortex and hippocampus (and the cerebellum)", "direction": "UNKNOWN",
             "source": "PMID 36828035 (Hussain 2023), Results 2.8 and 2.9, Figures 8b and 9c; the knock-in is a missense (P47T) allele in the first WW domain",
             "locator": "disease-models/wwox/research/deepdive_manifests/PMID36828035.json entry 41 (figure attestation); full text Results 2.8: 'hallmark gene set analysis also revealed hypoxia, apoptosis, and glycolysis pathways enrichment in all three brain regions (Fig. 8b)'",
             "epistemic_status": "DATO", "reading_depth": "partial_fulltext_read",
             "context": {"disease_id": "Wwox P47T/P47T knock-in mouse (first WW domain missense), chronic spontaneous generalised seizures in adults", "genotype": "P47T homozygote versus wild type", "species": "mouse", "cell_type": "brain regions, bulk RNA-seq", "developmental_stage": "adult"},
             "measured_result_note": "An UNRESOLVED in-vivo observation beside the P17 counter-observation (DA-K01-007): the text reports enrichment of the HYPOXIA, APOPTOSIS and GLYCOLYSIS hallmark sets in all three forebrain regions (and, in the cerebellum, glycolysis and hypoxia among matching sets) WITHOUT stating a direction; IT10 P5 did not view Figures 8b and 9c. An earlier manifest entry (entry 41, a figure attestation not quote-matched) records positive normalised enrichment scores of about 1.3 to 2.3 for these sets in all three regions; that attestation is carried, not re-verified. Gene-set enrichment of RNA-seq is not HIF protein or activity; the allele is a missense knock-in, not a null; the HIF package of IT10 P2.1 did not list this paper.",
             "evidence_scope": "WWOX_EXPERIMENT_IN_DEE_SYSTEM"},
        ],
        "drug_assertions": [
            {"id": "DR-K01-001", "target_id": "HIF-1alpha protein and HIF target genes (GLUT-1, VEGF)", "endpoint": "HIF-1alpha protein, transactivation and target genes after PX-478", "direction": "DECREASE",
             "source": "PubMed abstracts (Koh 2008, cancer cell lines in normoxia and hypoxia; Welsh 2004, HT-29 colon xenografts); NOT WWOX EVIDENCE",
             "locator": P4CE + "/records/E-01_PX-478.md sections 2 and 5; literature_abstracts.jsonl",
             "epistemic_status": "DATO", "reading_depth": "abstract_only",
             "context": {"disease_id": "cancer cell lines and a colon xenograft (not WWOX)", "genotype": "UNKNOWN", "species": "human cell lines in mouse xenografts", "cell_type": "cancer cell lines", "developmental_stage": "adult mouse"},
             "measured_result_note": "PX-478 lowers HIF-1alpha protein and transactivation in cancer lines (reported mechanisms: lower HIF1A mRNA, inhibited translation, less deubiquitination) and lowers HIF-1alpha, VEGF and GLUT-1 in xenografts. BNIP3, HK2, LDHA and LDHB are not reported in the abstracts. No neural datum.",
             "evidence_scope": "OTHER_DISEASE_PRECEDENT"},
            {"id": "DR-K01-002", "target_id": "behaviour and hippocampal neurons after prenatal hypoxia; body weight and liver enzymes", "endpoint": "ASD-like behaviour, necrotic neurons, body weight, ALP and ALT", "direction": "UNKNOWN",
             "source": "PubMed abstract of a 2024 rat study of prenatal hypoxia (PX-478 started one or three weeks after birth); NOT WWOX EVIDENCE",
             "locator": P4CE + "/records/E-01_PX-478.md section 4", "epistemic_status": "DATO", "reading_depth": "abstract_only",
             "context": {"disease_id": "rat prenatal-hypoxia model with ASD-like behaviour (not WWOX)", "genotype": "UNKNOWN", "species": "rat", "cell_type": "whole animal", "developmental_stage": "postnatal"},
             "measured_result_note": "Improved behaviour and fewer hippocampal necrotic neurons are reported, and also lower body weight and raised ALP and ALT after the one-week start: a mixed result, abstract only, one model. Kept as UNKNOWN direction because favourable and unfavourable endpoints are reported together.",
             "evidence_scope": "OTHER_DISEASE_PRECEDENT"},
            {"id": "DR-K01-003", "target_id": "PX-478 quantitative activity annotation", "endpoint": "any quantitative activity or mechanism annotation", "direction": "UNKNOWN",
             "source": "compound-database retrieval, molecule-first, for the PX-478 free-base record and its salt record, 2026-10-30; NOT WWOX EVIDENCE",
             "locator": P4CE + "/chembl_mechanism.tsv; " + P4CE + "/identity.tsv", "epistemic_status": "DATO", "reading_depth": "queried_not_full_read",
             "context": {"disease_id": "not applicable", "genotype": "not applicable", "species": "not applicable", "cell_type": "not applicable", "developmental_stage": "not applicable"},
             "measured_result_note": "No quantitative activity annotation and no mechanism annotation is held: an ABSENT datum, not a negative. The structure carries a bis(2-chloroethyl)amino N-oxide (nitrogen-mustard alert); only an adult intravenous phase 1 study is registered; no CNS or paediatric datum.",
             "evidence_scope": "EXTERNAL_DATABASE_RECORD"},
            {"id": "DR-K01-004", "target_id": "HIF stabilisation by prolyl-hydroxylase inhibition (direction control)", "endpoint": "EGLN1 inhibition; seizure and secondary-hypothyroidism label statements; thyroid-receptor action reported in a 2025 paper", "direction": "INCREASE",
             "source": "compound-database values for roxadustat (EGLN1 IC50 in the nanomolar to micromolar range; thyroid-receptor EC50 in the low nanomolar range), EU product information (seizures common); NOT WWOX EVIDENCE",
             "locator": P4CE + "/records/E-02_roxadustat.md", "epistemic_status": "DATO", "reading_depth": "partial_fulltext_read",
             "context": {"disease_id": "renal anaemia (not WWOX)", "genotype": "UNKNOWN", "species": "human and rodent", "cell_type": "enzyme and whole organism", "developmental_stage": "adult"},
             "measured_result_note": "A prolyl-hydroxylase inhibitor RAISES HIF; whether that is the disease direction is NOT established (direction conditional, H-protect; IT10 P2.1 withdrew 'disease direction by construction'), so a prolyl-hydroxylase inhibitor is a conditional arm and not a 'mimic'; roxadustat is not a lever: its own label lists seizures (and secondary hypothyroidism), and a 2025 paper (Morita 2025, passages read) reports thyromimetic action, which is not a label statement; together with brain necrosis in rats this excludes roxadustat itself as a control in a seizure disorder (the reasons are label and pharmacology reasons, not direction). Compound-specific HIF-independent actions of prolyl-hydroxylase inhibitors (PMID 42150425) mean that no evidence is transferred between members and that any such arm needs HIF-null and prolyl-hydroxylase-null controls. A prolyl-hydroxylase inhibitor without thyromimetic action (molidustat, from that single report) is named in the experiment and is TO BE VERIFIED.",
             "evidence_scope": "EXTERNAL_DATABASE_RECORD"},
            {"id": "DR-K01-005", "target_id": "neuronal injury after genetic loss of neuronal HIF-1alpha or HIF-2alpha (neonatal and adult hypoxia-ischaemia)", "endpoint": "infarct or injury size, mortality, preconditioning and cooling benefit", "direction": "INCREASE",
             "source": "Baranova 2007 (PMID 17554006) and Helton 2005 (PMID 15843612), full text targeted; neonatal reports PMIDs 19672073, 24713818, 40159309 (HIF-1alpha, one research group) and 34487578 (HIF-2alpha), abstracts; NOT WWOX EVIDENCE",
             "locator": HIF10 + "/direction_evidence_it10_p21.tsv rows c1 to c6",
             "epistemic_status": "DATO", "reading_depth": "abstract_only",
             "context": {"disease_id": "mouse hypoxia-ischaemia and ischaemia models (not WWOX)", "genotype": "neuron-restricted HIF-alpha deletion", "species": "mouse", "cell_type": "whole animal", "developmental_stage": "neonatal and adult"},
             "measured_result_note": "Loss of neuronal HIF-1alpha or HIF-2alpha worsens neonatal hypoxic-ischaemic injury and removes the benefit of preconditioning and cooling (abstract level; the three HIF-1alpha reports come from one research group); in the adult one full-text report agrees (larger infarct) and one goes the other way (brain-wide deletion protective). Lean: protective in neonatal acute injury; adult sign conflicts. A conditional pointer for the direction question (H-protect versus H-harm), acute injury and not a chronic genetic encephalopathy: no valence is assigned to the HIF change in a WWOX-deficient developing neuron.",
             "evidence_scope": "OTHER_DISEASE_PRECEDENT"},
            {"id": "DR-K01-006", "target_id": "seizure and epileptogenesis outcomes after raising or lowering HIF-1alpha", "endpoint": "kindling, spontaneous seizure rate, CaV3.2 promoter activity and network firing", "direction": "UNKNOWN",
             "source": "PMIDs 24889205 (DMOG versus KC7F2 in rat seizure models), 42276303 (HIF-1alpha overexpression), 34021541 (miR-485 acting on HDAC5, HIF1alpha and PFKFB3), abstracts; PMID 36655171 (activity raises LDHA through AMPK and HIF-1alpha), targeted full text; NOT WWOX EVIDENCE",
             "locator": HIF10 + "/direction_evidence_it10_p21.tsv rows c9 to c12",
             "epistemic_status": "DATO", "reading_depth": "abstract_only",
             "context": {"disease_id": "rodent seizure models and cultured neurons (not WWOX)", "genotype": "UNKNOWN", "species": "rat, mouse, human tissue", "cell_type": "whole animal and cultured neurons", "developmental_stage": "adult and in vitro"},
             "measured_result_note": "Two-sided: a HIF agonist (DMOG) delayed epileptogenesis in the chronic phase and an inhibitor did the opposite, with no acute effect; HIF-1alpha overexpression raised CaV3.2 promoter activity and network firing; lowering HIF-1alpha, HDAC5 and PFKFB3 together accompanied fewer seizures; chronic neuronal activity itself raises LDHA through AMPK and HIF-1alpha. A glycolytic shift in a hyperactive network need not be WWOX-dependent. Abstract level for most rows; both agonist and inhibitor are non-selective.",
             "evidence_scope": "OTHER_DISEASE_PRECEDENT"},
        ],
        "p4_fields": {
            "endpoint_pursued": "In WWOX-deficient versus corrected (isogenic add-back) human neural cells, at 5 percent oxygen (physioxia) as the primary condition beside 21 and 1 percent: HIF-1alpha and HIF-2alpha protein, nuclear and cytoplasmic, then whether lowering the axis (genetic HIF1A and EPAS1 knockdown, singly and together; a PX-478-class lever as a second arm) lowers lactate or extracellular acidification, glucose uptake and the five other members of the guard-scope 10-gene glycolysis set reported individually (a change there confirms the seed, it does not validate a lever), and what that does to network activity (multielectrode array), viability and SOX2/NEUN fractions. The direction of the HIF change is not established (two-sided literature, all non-WWOX): raising HIF is a conditional arm (H-protect), lowering it a conditional arm (H-harm), and three rivals that need no HIF role (culture state or composition, neuronal activity, MYC) have their own arms. The deciding readout is lactate or extracellular acidification and glucose uptake plus the five genes PGK1, ALDOA, ENO1, PFKP and PKM reported individually; the six IT7 readout genes and the 10-gene glycolysis set they belong to are guard-scope members and cannot decide.",
            "functional_evidence_available": "None in a WWOX-deficient MAMMALIAN neural cell at the protein level; one fly neuronal readout exists (sima:GFP unchanged, amyloid background, reporter identity inconsistent). Non-neural: HIF-1alpha protein up in Wwox-null mouse embryonic fibroblasts (normoxia) with rescue by HIF1A knockdown; in a polyclonal human fibroblast pool HRE-luciferase is higher in 3 of 4 conditions, HIF1A mRNA 1.5 to 1.9-fold higher, total HIF-1alpha higher in 2 and lactate higher in all 4, while the cytoplasmic blot is lower in 2 of 4 and the nuclear blot shows no difference (different compartments). Human KO organoid: EPAS1 3.80 times, HK2 4.73 times, SLC2A1 2.67 times, HIF1A mRNA flat (transcripts, 4 versus 2 libraries), a selective hypoxia-response pattern. Counter-observation: mouse P17 brain shows no elevation of HIF-axis transcripts. Unresolved in vivo: hallmark hypoxia, apoptosis and glycolysis gene-set enrichment in the P47T knock-in brain (direction not stated in the text).",
            "temporal_or_model_limit": "WWOX-HIF-1alpha protein data are from non-neural cells; organoid data are transcripts of one deposit; the compound statements are cancer-model abstracts; human cells at the week of the phenotype are prenatal-equivalent.",
            "cellular_context": {"target_expression": "HIF1A and ARNT are detected in all adult tissues (HPA, class level); EPAS1 adult brain expression is vascular; HIF protein in WWOX-deficient neural cells is UNKNOWN.",
                                 "cells_tissue_stage": "none measured in WWOX-deficient neural cells at the protein level.", "coverage": "UNKNOWN.",
                                 "limits": "HIF1A mRNA is flat in both human neural systems; the glycolytic transcripts can reflect maturity or composition; transcripts are not flux or HIF activity."},
        },
        "p4_card": {
            "identity": "A mechanism, not one compound: the HIF axis (HIF-1alpha, HIF-2alpha/EPAS1, ARNT). Genetic knockdown is the primary arm; PX-478 (ChEMBL CHEMBL4117516, free base; salt record CHEMBL4061538; verified by structure; a nitrogen-mustard alert) is one PX-478-class pharmacological arm; a prolyl-hydroxylase inhibitor is a conditional arm, direction conditional (H-protect) and not established as the disease direction, run only beside HIF-null and prolyl-hydroxylase-null controls (roxadustat is excluded on label and pharmacology grounds: seizures common and secondary hypothyroidism on its label, thyromimetic action in a 2025 paper).",
            "indication_and_transfer": "WWOX-DEE only IF a HIF-dependent part of the glycolytic shift exists in WWOX-deficient neural cells and is harmful. The direction of the shift is uncertain, so both outcomes are conditional hypotheses; nothing here is a treatment proposal.",
            "novelty_for_woree": "NOT NEW as a pathway (DL-MECH-020 HIF1A to PDK to PDH; digoxin judged the wrong clinical object, N-07). NEW as a generated proposal (IT9 P2 Q2 'opposes' arm, qualified in IT9 P4c-e as KEEP-AS-PROPOSAL, a mechanism experiment).",
            "state_of_known_roads": "DL-MECH-020, N-07, N-08, HYP-20260709-05 (PDK/DCA, card E03 and I01), card E02 (LDH).",
            "pathway_and_objective": "BENEFICIO_PRECOCE; Track A.",
            "expected_contribution": "UNKNOWN. The experiment decides whether the HIF-dependent shift is adaptive (then lowering it should worsen viability or differentiation) or harmful (then lowering it should improve them).",
            "mechanism": "Targets: HIF1A (HGNC:4910), EPAS1 (HGNC:3374), ARNT (HGNC:700); direction wanted: lower the axis, only IF the shift is harmful; the HIF target genes SLC2A1, HK2, LDHA, LDHB, BNIP3 and PDK1 are the IT7 readout and may not be used to evaluate any compound (guard IT7_READOUT6).",
            "sources": {"internal": ["DL-MECH-020", "N-07", "PAPER 024 (PMID 25012504)", "PAPER 023 (PMID 35328751)", "case record " + CASE, "generation_it9_p1_20261030/seeds.tsv S022 S023 S025 S028 S031 S032", "qualification_it9_p4c_e_20261030/records/E-01_PX-478.md and E-02_roxadustat.md", "qualification_it9_p4b_a_20261030/records (belzutifan, P3-03)"],
                        "external_not_wwox_evidence": ["SIGNOR records on the ARNT_HIF1A complex (one review reference) and the primary record Bruick 2000 (HIF-1 to BNIP3, non-neural cell lines)", "PX-478 abstracts (cancer models)", "compound-database values and the EU label for roxadustat"]},
            "evidence_for_and_against": {
                "for": ["Wwox-null cells show higher HIF-1alpha protein and HIF targets, rescued by HIF1A knockdown (non-neural, normoxia).", "The human knockout organoid shows EPAS1 3.80 times, HK2 4.73 times and SLC2A1 2.67 times (transcripts)."],
                "against": ["HIF1A mRNA is flat in the organoid and HIF-1alpha protein is not measured in any WWOX-deficient mammalian neural cell (one fly reporter is unchanged).", "A human fibroblast pool shows LOWER cytoplasmic HIF-1alpha in two of four conditions and no nuclear difference on its own blot, one blot repetition shown (a different compartment from the nuclear increase in mouse cells), although its reporter, mRNA, total protein and lactate readouts go up; the authors' claim of nuclear translocation is not supported by their own blot.", "Mouse P17 brain shows no elevation of HIF-axis transcripts (four contrasts; bulk, transcript, epileptic lines): the in-vivo brain does not side with the organoid.", "The direction of a HIF change is open and two-sided: loss of neuronal HIF-alpha worsens neonatal hypoxic-ischaemic injury in mice, so lowering the axis may be harmful; rival explanations that need no HIF role are culture state or composition, neuronal activity and MYC.", "The engine edge HIF1A to BNIP3 is review-sourced; the primary record is in non-neural lines.", "PX-478 has no activity annotation in the compound database, a nitrogen-mustard alert, only adult phase 1 data and no CNS datum; the HIF axis supports neuronal energy and survival programmes, so lowering it may be harmful.", "The organoid glycolytic genes also fall with culture time, so maturity or composition can explain part of the shift (exploratory)."],
                "transfer_limits": "No datum from a WWOX-deficient neural cell at the HIF protein or flux level; non-neural cells and cancer models only.",
            },
            "time_to_access": "UNKNOWN.",
            "time_to_benefit": "UNKNOWN.",
            "pharmacology": "PX-478: no activity or mechanism annotation in the compound database; action reported in cancer models; mustard alert; adult intravenous phase 1 only. Roxadustat: HIF-prolyl-hydroxylase inhibitor; label: seizures and secondary hypothyroidism; thyromimetic action from a 2025 paper (excluded as a lever on label and pharmacology grounds). Belzutifan (HIF-2alpha inhibitor) stays INCONCLUSIVE: HIF-2alpha protein in WWOX-deficient neural cells is unmeasured.",
            "paediatrics_and_interactions": "UNKNOWN. No paediatric suitability is presumed by this card, for the candidate or for any historical authorisation of it for another use.",
            "scope_of_checks": {"support_and_replication": "One laboratory for the mouse protein data; one deposit for the organoid transcripts; abstract-level compound statements.",
                                "formal_checks": "The 25012504 reading is a complete read with a receipt; the 35328751 reading is partial with receipts; PX-478 statements are abstract level; the case record is a proposal awaiting an independent verification.",
                                "card_inferences_owed_audit": "Statements marked INFERENZA, including every statement about what a lever would do in WWOX-deficient neural tissue, are OWED a blind audit by another actor."},
            "question_history": ["IT9 P1 seeds S022, S023, S025, S028, S031, S032 (question Q2)", "IT9 P2 Q2 'opposes' arm (v2, v3 engine)", "IT9 P4b-a (belzutifan INCONCLUSIVE, AR-12 and dichloroacetate reference-only) and P4c-e (PX-478 KEEP-AS-PROPOSAL; roxadustat DROP as a lever)", "IT9 P6 2026-10-30: this card closes the case with a discriminating experiment with conditional arms"],
            "predictions": "None; no engine, no score. The experiment is proposed, not performed.",
            "next_measurement": "Discriminating experiment with conditional arms (case record section 7, as extended by IT10 P2.1 and IT10 P5). Step 0: in WWOX-deficient versus corrected (isogenic add-back, two independent knockout clones or lines) human neural cells measure HIF-1alpha and HIF-2alpha protein, with hydroxylation or a HIF reporter if available, nuclear and cytoplasmic fractions separately, at 5 percent oxygen (physioxia, primary) and at 21 and 1 percent; 2D or progenitor cultures are primary. Organoids at week 8 to 15 have hypoxic cores and an organoid arm therefore requires a hypoxia marker (pimonidazole-type) and size matching in both genotypes, with stressed-cell filtering of any single-cell data. Rival-explanation arms: an activity-silenced arm (tetrodotoxin-type silencing in both genotypes, because chronic activity itself raises LDHA through AMPK and HIF-1alpha) and a MYC loss-of-function arm beside arm A (MYC is a primary-author rival for HK2 and SLC2A1). If a raised HIF protein is found: arm A genetic HIF1A and EPAS1 knockdown (singly and together) is primary; arm B a PX-478-class lever beside a non-mustard HIF-1alpha inhibitor, with arm A as the specificity reference; arm C starts GENETIC (VHL or EGLN1 loss) in both knockout and corrected cells, and a prolyl-hydroxylase inhibitor runs only beside HIF1A/EPAS1-null and prolyl-hydroxylase-null controls, compound by compound (compound-specific HIF-independent actions are documented; molidustat as a non-thyromimetic option is one report, TO BE VERIFIED; not roxadustat); the direction of that arm is conditional (H-protect), not the disease direction. Deciding readout: lactate or extracellular acidification and glucose uptake plus PGK1, ALDOA, ENO1, PFKP and PKM reported individually (they belong to the guard-scope 10-gene set, so a change there confirms the seed and does not validate a lever); the six IT7 genes cannot decide. Network activity on a multielectrode array, viability and SOX2/NEUN fractions give the valence (adaptive versus harmful), relative to untreated knockout and to corrected cells, because HIF-1alpha can raise firing; a mixed outcome leaves the valence unresolved. Falsifier: neither HIF protein is higher in the WWOX-deficient neural cells (in the relevant compartment and oxygen condition), or knockdown does not move lactate or glucose uptake.",
            "status": "hypothesis",
            "value_added": "Puts the HIF axis, the only Q2 item with direct non-neural WWOX support, on one card with its counter-evidence (cytoplasmic HIF-1alpha lower in a human fibroblast pool with no nuclear difference on its blot, flat organoid HIF1A mRNA, no elevation of HIF-axis transcripts in mouse P17 brain), the dropped and inconclusive neighbours and the guard that bars the six readout genes from evaluation.",
            "clinical_census": "ClinicalTrials.gov API v2, 2026-10-30 (IT9 P4c-e): PX-478 one study overall (phase 1, adult solid tumours and lymphoma); epilepsy, seizure, hypomyelination, neurodevelopment, WWOX and paediatric terms 0. A zero is no hits for the query string on that date, not proof that no study exists.",
        },
        "not_known": ["HIF-1alpha and HIF-2alpha protein in any WWOX-deficient neural cell.", "Whether the HIF-dependent part of the glycolytic shift is adaptive or harmful.", "Whether PX-478 or any HIF-lowering lever reaches or acts in neural cells at tolerable exposure."],
        "evidence_against": ["Cytoplasmic HIF-1alpha lower in a human fibroblast pool in two of four conditions, nuclear blot without a difference (different compartment from the MEF nuclear increase), while its reporter, mRNA and lactate readouts are up.", "Mouse P17 brain shows no elevation of HIF-axis transcripts.", "No activity annotation in the compound database, a mustard alert and no CNS data for the one named compound.", "The organoid glycolytic genes also fall with culture time (maturity or composition)."],
        "bridge_gaps_exposed": ["The WWOX-side rows are non-neural or transcript-level and the compound rows are cancer-model abstracts: no comparison is formed where target, endpoint and every context dimension must match."],
        "translation": {"pediatric_suitability": "UNKNOWN", "cns_exposure": "UNKNOWN", "interactions": "UNKNOWN", "access": "UNKNOWN", "time_to_benefit": "UNKNOWN", "functional_rescue": "UNKNOWN"},
        "p4_roadmap_fields": {"indication_and_transfer": "WWOX-DEE only IF a HIF-dependent part of the glycolytic shift exists in WWOX-deficient neural cells and is harmful.",
                              "verification_scope": json.dumps({"support_and_replication": "One laboratory for the mouse protein data; one deposit for the organoid transcripts; abstract-level compound statements.",
                                                                "formal_checks": "The 25012504 reading is a complete read with a receipt; compound statements are abstract level.",
                                                                "card_inferences_owed_audit": "INFERENZA statements are owed a blind audit by another actor."})},
        "label_lookup": {"status": "NOT_ATTEMPTED"},
        "card_conventions": ["IPOTESI throughout; the bridge forces it. No score, rank, probability or blended index is carried.",
                             "directional_summary compares signs only where target, endpoint and every context dimension match; UNRESOLVED is a statement about the record, not about the biology.",
                             "Every WWOX-side row is non-neural or transcript-level; compound rows are NOT WWOX EVIDENCE.",
                             "Abstract-level PubMed statements are labelled abstract_only; none carries a receipt.",
                             "label_lookup is NOT_ATTEMPTED in the bridge: the bridge has no network.",
                             "No dose, route, schedule or paediatric suitability appears."],
        "no_new_reading": "No paper was newly read in full for this card; the readings are those of the IT9 P4c-e and P4b-a packages and the existing receipts named in the assertions.",
        "target_census": {"dir": P4CE, "symbols": ["HIF1A", "EPAS1", "ARNT", "EGLN1", "BNIP3"]},
    }


def build() -> tuple[str, str]:
    pk = json.dumps(packet(), indent=1, ensure_ascii=False) + "\n"
    r = subprocess.run([sys.executable, "-B", str(ROOT / "framework/scripts/repurposing_bridge.py"), "-"], input=pk, capture_output=True, text=True, cwd=ROOT)
    if r.returncode != 0:
        # the bridge reads a path: fall back to a temporary file next to the stored packet
        tmp = DR / "cards" / (CARD_ID + ".packet.json")
        tmp.write_text(pk, encoding="utf-8")
        r = subprocess.run([sys.executable, "-B", str(ROOT / "framework/scripts/repurposing_bridge.py"), str(tmp)], capture_output=True, text=True, cwd=ROOT)
        if r.returncode != 0:
            raise SystemExit("bridge failed:\n" + r.stdout + r.stderr)
    return pk, r.stdout


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    pk, card = build()
    pp, cp = DR / "cards" / (CARD_ID + ".packet.json"), DR / "cards" / (CARD_ID + ".card.json")
    if a.check:
        ok = pp.exists() and cp.exists() and pp.read_text(encoding="utf-8") == pk and cp.read_text(encoding="utf-8") == card
        print("K01: current" if ok else "K01: STALE")
        return 0 if ok else 1
    pp.write_text(pk, encoding="utf-8")
    cp.write_text(card, encoding="utf-8")
    print("wrote", pp.name, cp.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
