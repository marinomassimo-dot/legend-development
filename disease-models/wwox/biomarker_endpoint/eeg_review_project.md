# EEG Review Project

**Status · Waiting for a paired EEG recording and clinical report.** Recorded 26 November 2026. This is an exploratory research project for WWOX developmental and epileptic encephalopathy. The clinical report is the reference for specialist interpretation. The project asks whether access to the recording adds a reproducible observation that can sharpen a LEGEND research question.

## What to obtain before reopening

- The complete digital scalp EEG exported as EDF/EDF+ with annotations preserved, or the complete native export with its companion files and a way to read it. Keep acquisition and channel labels, reference or montage, sampling rate, filters, and time alignment with any report annotations.
- The matching report and the context needed to compare segments: age at recording, periods of wakefulness and scored sleep where available, and relevant recording conditions. For repeat studies, document time since medication changes and other contextual differences when known.
- An agreed restricted location for the recording and report. This Git repository stores the method and references only. Raw files, report text, timestamps from private EEGs, and clinical details stay within the approved clinical or research environment.

## What we would test

1. **Compare two readings.** With the report and a fixed set of LEGEND references, first record the most useful research question and the proposed next analysis. Then add the recording and ask what materially changes. Rehearse the measurement and segment handling on a public annotated pediatric EEG before using a paired clinical record. The public sample checks the method.
2. **Start from annotated events.** Verify channels, time alignment and quality. Try a small number of reproducible measures, such as event duration, clustering versus isolated events, or event burden per analyzable minute within a comparable sleep or wake state. Keep the relevant excerpts, montage and timestamps available to the reviewer in the restricted environment. Record artefacts and segmentation limits. An unannotated candidate event requires specialist confirmation before it can count as an epileptiform event.
3. **Link the observation to a decision.** Use DREAM to look for a relevant pattern across the human descriptions and WWOX models. For each retained link, document the observation, what is inferred, an alternative explanation, and what in silico analysis or experiment could discriminate them. For example, clustering in annotated scalp EEG could motivate checking whether public WWOX model data support measuring inter-event intervals in addition to mean burst frequency. Each measurement retains its own species, age, preparation and recording scale. Receptor attribution and treatment response require independent evidence.
4. **Ask for a focused second read.** Give a second reviewer the report, candidate segments and recording context before revealing the first research interpretation. Ask the neurophysiologist to resolve any clinical annotation or interpretation that the research comparison depends on. Any use of an AI service with clinical files depends on its approval within the applicable data perimeter.

## Decision at the end of the pilot

Continue only if the trace adds at least one independently checkable detail that changes what LEGEND would search for, measure, or reopen compared with the report alone. If the same conclusions follow, if the measurement is unscorable, or if the link only restates a known result, record that outcome and its reason. Across serial EEGs, compare like states first and document age, recording conditions, medication and intercurrent changes. Treat any longitudinal signal as exploratory. The project provides research questions for discussion with the clinical team.

## Starting materials

- [Clinical monitoring endpoint scope](clinical_monitoring_endpoints_current.md) and [LEGEND electrophysiology coverage map by model and age](../research/drug_repurposing/generation_it59_20261119/COVERAGE_MATRIX_EEG_BY_AGE_IT_20261125.md).
- [Oliver et al., WWOX-DEE cohort, including EEG](https://pmc.ncbi.nlm.nih.gov/articles/PMC10952634/) and [IFCN–ILAE standards for routine and sleep EEG](https://pubmed.ncbi.nlm.nih.gov/36762397/).
- [Public annotated pediatric EEG dataset](https://doi.org/10.17632/mtpb9j8npf.1), [MNE reader formats](https://mne.tools/stable/api/reading_raw_data.html), and [EPViz](https://github.com/jcraley/epviz). Start with a local reader and timestamped annotations. Bipolar-only data require a compatible method or model; check the montage before any automated inference.
