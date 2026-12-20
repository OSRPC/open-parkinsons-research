# Imaging research: a practical discussion guide for clinics

20 December 2026 · English · AI-assisted planning draft; independent clinical, ethics and legal review pending.

This guide prepares a research discussion. It does not claim that a hospital has joined OSRPC, that OSRPC has a clinical data service, or that any scans have been transferred. Start with a defined research question and existing clinical or research collections. No new scans, radiation exposure or tissue collection are proposed by this document.

## A useful first meeting

Ask the clinical team whether it can provide a **non-identifying, collection-level inventory**: modalities, approximate cohort size in broad ranges, acquisition years, repeat visits, clinical labels, medication and DBS states, available protocol documentation, and who controls access. Avoid small identifiable subgroups, patient lists, clinical reports, names, exact dates and DICOM files in introductory correspondence.

Agree one question, the responsible hospital principal investigator, a radiology or nuclear medicine lead, and a data-management contact. With the hospital's research office and Data Protection Officer, determine the lawful basis, applicable health-data condition, ethics and institutional approvals, consent compatibility, agreements, permitted users and processing location. Requirements depend on the protocol and local rules; a generic template does not establish permission.

An initial deliverable can be a public protocol and non-identifying dataset description, with approved aggregate summaries. Keep any later approved individual-level research in an institutionally authorised environment. The public OSRPC website, repository and general chatbot uploads are not patient-data intake channels.

## What to inventory

| Area | Useful information | Interpretation limits |
| --- | --- | --- |
| MRI | T1/T2/FLAIR, diffusion, susceptibility or neuromelanin sequences if available; resting/task fMRI; field strength, voxel size, acquisition and processing versions, motion and quality exclusions | Structural MRI does not directly count dopamine neurons. fMRI BOLD is an indirect haemodynamic measure. Different sequences and scanners are not interchangeable. |
| PET | Exact tracer and target, acquisition and reconstruction protocol, reference region, quantitative endpoint, image quality and relevant medication state | FDG, FDOPA and DAT tracers measure different biological processes. A coloured brain image has no meaning without its tracer, scale and protocol. |
| DaT-SPECT | Ioflupane/FP-CIT or other exact tracer, scanner, acquisition/reconstruction method, reference database, quantitative endpoint and clinical indication | DaTscan is SPECT, not PET. Reduced presynaptic DAT signal alone cannot distinguish all degenerative parkinsonian syndromes. Clinical interpretation requires the treating specialist. |
| Microscopy / pathology | Tissue or cell model, anatomical region, preparation, stain/antibody, controls, magnification, pixel/voxel calibration, channels, raw versus processed data and image transformations | Post-mortem tissue, animal models and cultured cells answer different questions. A stain or selected field is not a whole-brain measurement. |
| Neuron activity imaging | Cell origin and differentiation, dopaminergic markers, calcium indicator, acquisition rate, stimulation, treatments, biological replicates and controls | Calcium fluorescence is indirect. Membrane current and conductance require appropriate electrophysiological experiments; images alone cannot demonstrate an electrical leakage mechanism. |

Record clinical diagnoses and their uncertainty, disease duration, clinical outcome definitions, relevant treatment state, follow-up, and non-Parkinson comparison groups where authorised. Do not equate repeated scans, cells, image fields or technical replicates with independent participants or biological replicates.

## Obtaining external research data

1. **Start with the publication and provider record.** Record the accession, DOI, exact dataset version, modality, cohort provenance and licence. Check corrections and duplicated cohorts.
2. **Public downloads:** OpenNeuro provides eligible public snapshots; the catalogue links dataset descriptions and versions. INDI provides Parkinson MRI cohorts with provider-specific reuse restrictions. NeuroVault hosts derived group maps, not a substitute for raw images.
3. **Application route:** PPMI imaging access requires a qualified-researcher application, Data Use Agreement and compliance with its Publications Policy. The hospital investigator should lead any application and agree the permitted workspace and users. ENIGMA-PD collaboration and proposals do not automatically grant access to all contributing sites' raw scans.
4. **Microscopy and molecular imaging:** Search BioImage Archive, IDR, EMPIAR and EMDB. Check whether a record contains tissue, culture, raw micrographs, reconstructed molecular maps or only illustrative figures. For cell lines and tissue, use the relevant repository's application, material-transfer and ethics process; image reuse does not give access to physical samples.
5. **Keep the access decision visible.** Mark each resource public, application required, permission required, unavailable or not verified. Do not describe a controlled collection as downloaded or available to OSRPC before approval.

## Before any hospital data transfer

- Specify the scientific purpose, minimum variables, access list, retention, withdrawal/deletion arrangements, permitted analyses and publication process. Establish controller/processor roles and any required transfer safeguards with the institution.
- Have the hospital assess GDPR Articles 6 and 9 and research safeguards under Article 89, alongside Italian rules and institutional requirements. Pseudonymised health data remain personal data; removal of names alone does not establish anonymity.
- Validate de-identification of DICOM headers, private tags, dates and identifiers embedded in pixels, overlays, reports, screenshots and linked files. Structural head images can reveal facial anatomy. Use a documented approach compatible with the approved scientific purpose and assess residual risk and impact on analysis.
- Keep the re-identification key at the responsible institution under its approved controls. Use approved encrypted transfer and storage, role-based access, logs and a defined incident process. Check backups and derivatives as well as originals.
- Organise eligible neuroimaging using a pinned BIDS specification, and microscopy using suitable OME formats with calibration and channel metadata. Format conversion and validators do not certify anonymity, research quality or legal compliance.
- Predefine quality control, outcome measures, exclusions and independent validation. Split machine-learning evaluation by participant and, where possible, by site or time. Prevent repeated visits and overlapping cohorts from leaking between training and test sets.
- Publish only outputs cleared through the institution's disclosure process. Aggregate maps, rare subgroup summaries and learned models may also require disclosure review.

## A concrete first research package

Prepare a one-page question, a collection-level inventory, an access decision log, a data dictionary and a draft analysis plan. Begin feasibility work using published figures, public metadata and approved aggregate results. Move to individual-level scans only under a separately approved institutional protocol and workspace.

[Collection-level inventory template](collection-inventory-template.csv) · [Research library](https://osrpc.org/library.html) · [Imaging hub](https://osrpc.org/imaging.html)

## Primary sources and provider guidance

- [PPMI access and agreements](https://www.ppmi-info.org/access-data-specimens/download-data/)
- [OpenNeuro user guide](https://docs.openneuro.org/user-guide/) and [INDI Parkinson MRI](https://fcon_1000.projects.nitrc.org/indi/retro/parkinsons.html)
- [ENIGMA Parkinson working group](https://enigma.ini.usc.edu/ongoing/enigma-parkinsons/) and [NeuroVault FAQ](https://www.neurovault.org/FAQ)
- [EANM/SNMMI dopaminergic imaging guideline, Morbelli et al. 2020](https://doi.org/10.1007/s00259-020-04817-8)
- [Published PET/SPECT comparison, Jakobson Mo et al. 2018](https://doi.org/10.1186/s13550-018-0450-0)
- [Human neural aggregate microscopy, Gualda et al. 2014](https://doi.org/10.3389/fncel.2014.00221)
- [DICOM confidentiality profiles](https://dicom.nema.org/medical/dicom/current/output/chtml/part15/chapter_e.html) and [recognisable visual features](https://dicom.nema.org/MEDICAL/Dicom/current/output/chtml/part15/sect_E.3.2.html)
- [GDPR official text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) and [Open Brain Consent](https://open-brain-consent.readthedocs.io/en/stable/)
- [BIDS](https://bids-specification.readthedocs.io/en/stable/) and [OME-NGFF](https://ngff.openmicroscopy.org/)
