# Parkinson imaging and neuron research

20 December 2026 · English · AI-assisted discovery and educational content; independent review pending.

[Imaging hub and licensed figures](https://osrpc.org/imaging.html) · [Clinic discussion guide](CLINIC-DISCUSSION-GUIDE.md) · [Collection-level inventory template](collection-inventory-template.csv) · [Full research library](https://osrpc.org/library.html)

This collection connects MRI, PET, DaT-SPECT, microscopy, molecular structures and neuron activity methods. It hosts public descriptions and licensed published figures. No raw patient scans, participant tables, clinical records or controlled datasets were obtained. Public access links are not a claim that OSRPC owns or has approval to process the underlying data.

## Publication discovery

[3,945 candidate citation records](reading-list.csv) selected from the existing 137,265-record bibliography using title keywords. This is a subset, not 3,945 additional publications. Overlapping topic memberships: MRI 1,859; PET 1,169; SPECT/DaT 756; microscopy/tissue 253; neuron/cell imaging 242. The counts are discovery hits, not independently screened studies. [Exact patterns, source commit and checksum](reading-list-methods.json).

Titles can miss relevant studies or include false matches, incidental imaging and non-Parkinson work. The provider can assign a future issue year to an already indexed article; bibliographic wording is preserved. Check original papers, current notices, diagnoses, clinical versus preclinical setting, cohort overlap, image licences and data availability. No new live literature search or systematic review is implied.

## Dataset discovery

The main directory now contains 158 resources. This expansion adds 42: 18 OpenNeuro datasets and 24 imaging, microscopy, standards and access references. [OpenNeuro discovery records](openneuro-discovery.json) and [dataset-level source descriptions](openneuro-descriptions.json) preserve provider metadata and snapshot DOI where supplied. The earlier ds002778 EEG entry was retained without duplication. Raw files and individual records were not downloaded.

The 18 new accessions are a finite discovery snapshot, not an exhaustive search of OpenNeuro. Some records are EEG/MEG rather than images; SKIP tasks and repeated visits can share participants. Confirm the snapshot contents and current access terms before proposing an analysis. General neuroscience methods resources are explicitly distinguished from Parkinson patient datasets.

## Published images and reuse

Four original, unmodified published figures are included in [media/](media/), with source URLs, authors, figure numbers, licences, checksums and interpretation limits in [media-credits.json](media-credits.json). Jakobson Mo et al. 2018 is CC BY 4.0; Gualda et al. 2014 states CC BY in its copyright notice. Preserve each image's source-specific licence and attribution; the repository licence cannot replace it. Browser display scales images without changing the source bytes.

Figures are educational illustrations, not raw analysis-ready imaging datasets or a diagnosis. The neuron and calcium figures show human neural cultures in a methods study, not images of Parkinson patients. No image is AI-generated.
