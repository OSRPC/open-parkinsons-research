# Research resources

**Expanded 20 December 2026 · English directory · AI-assisted; independent review pending**

[Search the research library on OSRPC.org](https://osrpc.org/library.html) · [Dataset discovery and access guide](evidence/resources/README.md) · [Download CSV](evidence/resources/catalogue.csv) · [Download JSON](evidence/resources/catalogue.json) · [929 GEO dataset records](evidence/resources/geo-series.csv) · [Research bibliography](evidence/living/README.md)

116 databases, cohorts, repositories, individual datasets and research services are indexed below. Access labels describe the route to a resource, not a blanket right to download or redistribute its contents. Consult the current provider documentation and record-level licence. Controlled datasets remain with their providers. Public descriptions and supporting general neuroscience resources do not establish clinical evidence or Parkinson-specific coverage.

## Biospecimens and cell models

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [NINDS Human Cell and Data Repository](https://nindsgenetics.org/) | Research cell lines and associated metadata for neurological disease. | **Application required**. Material requests, agreements, eligibility and fees may apply. |
| [NIH NeuroBioBank](https://neurobiobank.nih.gov/) | Postmortem human brain-tissue resources and research access. | **Application required**. Tissue requires approved requests; the catalogue is separate from the specimens. |
| [EBiSC](https://ebisc.org/) | Human induced pluripotent stem-cell lines and associated metadata. | **Application required**. Material agreements, availability and charges apply; check donor and line relationships. |
| [hPSCreg](https://hpscreg.eu/) | Human pluripotent stem-cell line identities and provenance. | **Public reference**. A registered line is not a guarantee of disease-model validity or material availability. |

## Cell and molecular data

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [FOUNDIN-PD](https://www.ppmi-info.org/access-data-specimens/download-data) | Multi-assay molecular data from PPMI-derived iPSC models. | **Application required**. Cell lines and assays are linked to PPMI; do not count them as independent participant cohorts. |
| [ASAP CRN Cloud](https://parkinsonsroadmap.org/tools-and-resources/datasets/) | Harmonised postmortem brain and other foundational research datasets. | **Application required**. Submit the provider's Data Use Application; cloud compute may incur charges. |
| [GEO](https://www.ncbi.nlm.nih.gov/geo/) | Functional-genomics series, public study metadata and data links. | **Mixed access**. Check series, organism, tissue, assay, sample dependencies and linked raw-data restrictions. |
| [SRA](https://www.ncbi.nlm.nih.gov/sra) | Sequencing study descriptions and raw-read links. | **Mixed access**. Open and controlled studies differ; some human data redirect to dbGaP. |
| [European Nucleotide Archive](https://www.ebi.ac.uk/ena/browser/) | Sequence studies, experiments and raw-read records. | **Mixed access**. INSDC records can mirror SRA; avoid treating mirrored accessions as new studies. |
| [BioStudies / ArrayExpress](https://www.ebi.ac.uk/biostudies/) | Functional genomics, supplementary data and study-to-dataset links. | **Mixed access**. Legacy GEO mirrors and superseries can overlap; check record-level access. |
| [Expression Atlas](https://www.ebi.ac.uk/gxa/home) | Baseline and differential expression across curated experiments. | **Public reference**. Check organism, tissue, design and analysis pipeline before comparison. |
| [Single Cell Expression Atlas](https://www.ebi.ac.uk/gxa/sc/home) | Single-cell expression experiments and analysis views. | **Public reference**. Cells are nested within donors; avoid treating cells as independent patients. |
| [Human Cell Atlas](https://explore.data.humancellatlas.org/) | Human tissue single-cell projects and downloadable study resources. | **Mixed access**. Check project provenance and licence; not every atlas is a Parkinson cohort. |
| [CELLxGENE Discover](https://cellxgene.cziscience.com/) | Single-cell collections and expression exploration. | **Mixed access**. Check donor overlap, collection licence and assay harmonisation. |
| [Allen Brain Atlas](https://portal.brain-map.org/) | Brain expression, cell types and anatomical reference resources. | **Mixed access**. Reference anatomy and cell types do not by themselves establish disease effects. |
| [Human Protein Atlas](https://www.proteinatlas.org/) | Tissue, cell and protein-expression reference information. | **Public reference**. Check assay validation and tissue context; cite original evidence. |
| [PRIDE](https://www.ebi.ac.uk/pride/) | Proteomics study records, spectra and processed-data links. | **Mixed access**. Record PXD identifier, assay, protein inference and study-specific terms. |
| [MetaboLights](https://www.ebi.ac.uk/metabolights/) | Metabolomics studies, methods and associated data. | **Mixed access**. Check MTBLS identifier, sample handling and metabolite identification confidence. |
| [Metabolomics Workbench](https://www.metabolomicsworkbench.org/) | Metabolomics study metadata and analysis resources. | **Mixed access**. Check study-specific access, units and analytical platform. |

## Digital biomarkers

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [mPower](https://www.synapse.org/Synapse:syn4993293) | Mobile-phone gait, voice, tapping and cognitive-task research. | **Application required**. Follow Synapse certification and data-use requirements; raw voice can be sensitive. |
| [BEAT-PD](https://www.synapse.org/Synapse:syn20825169) | Wearable-sensor Parkinson symptom-modelling challenge resources. | **Mixed access**. Check challenge-specific access agreements and repeated-subject structure. |
| [UCI Machine Learning Repository](https://archive.ics.uci.edu/datasets?search=parkinson) | Voice, handwriting and movement research benchmarks. | **Mixed access**. Split repeated recordings by participant; benchmark accuracy is not clinical validation. |
| [Oxford Parkinson voice benchmark (UCI 174)](https://archive.ics.uci.edu/dataset/174/parkinsons) | Acoustic voice-feature benchmark for Parkinson classification research. | **Public download**. Check the dataset licence and group repeated recordings by participant. |
| [Oxford Parkinson telemonitoring (UCI 189)](https://archive.ics.uci.edu/dataset/189/parkinsons+telemonitoring) | Repeated voice features and UPDRS targets from a telemonitoring study. | **Public download**. UPDRS values include interpolation; keep participants separate between train and test sets. |
| [Parkinson speech with multiple sounds (UCI 301)](https://archive.ics.uci.edu/dataset/301/parkinson+s+speech+with+multiple+types+of+sound+recordings) | Voice features from vowels, numbers, words and sentences. | **Public download**. Repeated tasks and recordings are clustered within speakers; check independent test-set design. |
| [Parkinson disease classification (UCI 470)](https://archive.ics.uci.edu/dataset/470/parkinson+s+disease+classification) | Acoustic features for Parkinson classification methods research. | **Public download**. Check class definitions, feature preprocessing and participant-level separation. |
| [Replicated acoustic features (UCI 489)](https://archive.ics.uci.edu/dataset/489/parkinson+dataset+with+replicated+acoustic+features) | Repeated sustained-vowel acoustic features for dependent-observation methods. | **Public download**. Replicated rows are not independent subjects; the provider explicitly warns about this dependence. |
| [Spiral drawings (UCI 395)](https://archive.ics.uci.edu/dataset/395/parkinson+disease+spiral+drawings+using+digitized+graphics+tablet) | Digitised handwriting, spiral and stability-test research recordings. | **Public download**. Check overlap with UCI 358 and preserve subject-level groups. |
| [Improved spiral test (UCI 358)](https://archive.ics.uci.edu/dataset/358/improved+spiral+test+using+digitized+graphics+tablet+for+monitoring+parkinson+s+disease) | Tablet pen coordinates, pressure, timing and drawing tests. | **Public download**. Check overlap with UCI 395 before treating the sets as independent validation. |
| [Daphnet Freezing of Gait (UCI 245)](https://archive.ics.uci.edu/dataset/245/daphnet+freezing+of+gait) | Annotated wearable accelerometry during laboratory walking tasks. | **Public download**. Laboratory freezing-event enrichment differs from everyday prevalence; split by participant. |

## Discovery catalogues

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [ASAP Catalog](https://parkinsonsroadmap.org/catalog/) | Datasets, protocols, code and other ASAP research outputs. | **Mixed access**. Access and reuse follow the destination record and repository. |
| [MJFF data resources guide](https://mjff-researchcommunity.github.io/getting-started-PD-data/) | Navigation for PPMI, GP2, AMP-PDRD and Fox Insight. | **Public reference**. Provider instructions can change faster than secondary guides. |
| [Zenodo](https://zenodo.org/) | Datasets, software, preprints and other research outputs with persistent identifiers. | **Mixed access**. Check each record's licence, version and provenance; deposition is not peer review. |
| [Dryad](https://datadryad.org/) | Publication-linked datasets and reuse documentation. | **Mixed access**. Check study metadata and any access embargo or sensitive-data restrictions. |
| [Figshare](https://figshare.com/) | Datasets, figures, code and supplementary research outputs. | **Mixed access**. Licences and version history are record-specific. |
| [OSF](https://osf.io/) | Preregistrations, protocols, project data and analysis materials. | **Mixed access**. Public and private projects differ; registration does not guarantee completed work. |
| [FAIRsharing](https://fairsharing.org/) | Research databases, reporting standards and data policies. | **Public reference**. Use the original resource to confirm current availability and terms. |
| [re3data](https://www.re3data.org/) | Discovery of discipline-specific and general data repositories. | **Public reference**. A catalogue entry is not endorsement or permission to access every dataset. |

## Genetics

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [GP2](https://gp2.org/data-resources/) | Global Parkinson genetics, diverse-ancestry cohorts, code and training. | **Application required**. Release 13 retired Tier 1; current data access uses approved Verily Workbench access. Check release-specific locality and export restrictions. |
| [dbGaP](https://www.ncbi.nlm.nih.gov/gap/) | Genotype and phenotype studies and access documentation. | **Mixed access**. Study metadata may be public; participant data often require authorised access. |
| [European Genome-phenome Archive](https://ega-archive.org/) | Human genetic and phenotypic studies with data-access committees. | **Application required**. Request access from the study committee and obey consent and export conditions. |
| [GWAS Catalog](https://www.ebi.ac.uk/gwas/search?query=Parkinson%20disease) | Published associations and study-specific summary-statistics links. | **Mixed access**. Check ancestry, genome build, phenotype and original study; statistics availability varies. |
| [Neurodegenerative Disease Knowledge Portal](https://ndkp.hugeamp.org/) | Interactive genetic association results and functional evidence linked by GP2. | **Mixed access**. Use the GP2-linked Broad portal. Check contributing study, current data permission and cohort overlap. |
| [PGS Catalog](https://www.pgscatalog.org/) | Published polygenic scores, development cohorts and evaluations. | **Public reference**. A published score is not a validated diagnostic tool across ancestries. |
| [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/) | Submitted clinical interpretations and supporting variant evidence. | **Public reference**. Check condition, review status, conflicts and submission date. |
| [ClinGen](https://clinicalgenome.org/) | Curated gene-disease and variant-interpretation resources. | **Public reference**. Scope and evidence level vary; do not infer clinical actionability from a gene match. |
| [gnomAD](https://gnomad.broadinstitute.org/) | Population variant frequencies and constraint annotations. | **Public reference**. Reference frequencies are not disease-specific penetrance estimates. |
| [Ensembl](https://www.ensembl.org/) | Genes, transcripts, variants and comparative genome annotations. | **Public reference**. Record genome assembly, transcript and release. |
| [GTEx Portal](https://gtexportal.org/) | Tissue expression and genetic regulation reference data. | **Mixed access**. Public summaries differ from controlled individual-level data; tissue composition matters. |

## Imaging and signals

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [OpenNeuro](https://openneuro.org/) | Public BIDS neuroimaging and electrophysiology datasets. | **Mixed access**. Check dataset version, modality, licence, participant overlap and protocol. |
| [PhysioNet](https://physionet.org/) | Physiological and movement-signal datasets including Parkinson gait. | **Mixed access**. Access policies and licences vary by dataset. |
| [NITRC](https://www.nitrc.org/) | Neuroimaging tools, project pages and data-sharing links. | **Mixed access**. Some projects require registration or a separate access agreement. |
| [LONI Image and Data Archive](https://ida.loni.usc.edu/) | Imaging and clinical-data access routes including Parkinson cohorts. | **Application required**. Project-specific permissions and agreements apply. |
| [DANDI Archive](https://dandiarchive.org/) | Neurophysiology and imaging datasets in standard formats. | **Mixed access**. General neuroscience reference; verify Parkinson relevance per Dandiset. |
| [Gait in Parkinson's Disease (PhysioNet)](https://physionet.org/content/gaitpdb/1.0.0/) | Foot-force walking signals from Parkinson and control groups. | **Public download**. Open Data Commons Attribution v1.0; pooled source studies and repeated walks need separate handling. |
| [Gait in Neurodegenerative Disease (PhysioNet)](https://physionet.org/content/gaitndd/1.0.0/) | Comparative gait signals across Parkinson and other neurological conditions. | **Public download**. Check the version-specific licence and condition labels; not a Parkinson-only dataset. |
| [UC San Diego Parkinson resting EEG (ds002778)](https://openneuro.org/datasets/ds002778) | Resting-state EEG with Parkinson and control sessions. | **Public download**. Read the provider's methodological cautions and versioned README before diagnostic classification. |

## Literature

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=Parkinson+Disease) | Biomedical citations and abstracts; search Parkinson Disease and synonyms. | **Public reference**. Full-text access and reuse vary by article. |
| [PubMed Central](https://pmc.ncbi.nlm.nih.gov/) | Archived biomedical articles and supplements. | **Mixed access**. Free reading does not give a blanket reuse licence; check each article. |
| [Europe PMC](https://europepmc.org/) | Life-science publications, preprints, citations and linked datasets. | **Public reference**. Check publication type, version, original source and article licence. |
| [Crossref](https://www.crossref.org/) | DOI metadata and publisher-deposited relationships and updates. | **Public reference**. Metadata completeness and correction links depend on deposits. |
| [OpenAlex](https://openalex.org/) | Scholarly works, authors, institutions and citation discovery. | **Public reference**. Use original records to confirm identifiers and publication status. |
| [Semantic Scholar](https://www.semanticscholar.org/) | Citation discovery and related research across disciplines. | **Public reference**. Ranking and automated recommendations are discovery aids. |
| [bioRxiv](https://www.biorxiv.org/) | Biological preprints relevant to Parkinson mechanisms and models. | **Public reference**. Preprints have not completed journal peer review; check later versions. |
| [medRxiv](https://www.medrxiv.org/) | Health-science preprints and emerging clinical research. | **Public reference**. Preprints must not be used as established clinical evidence. |
| [Cochrane Library](https://www.cochranelibrary.com/) | Systematic reviews, protocols and controlled-trial discovery. | **Mixed access**. Access varies; review dates and included studies need checking. |
| [Epistemonikos](https://www.epistemonikos.org/) | Systematic-review discovery and links between reviews and studies. | **Public reference**. Read the underlying studies and check for overlapping reviews. |
| [LILACS](https://lilacs.bvsalud.org/en/) | Latin American and Caribbean health-science literature. | **Public reference**. Search original-language terms as well as English. |
| [SciELO](https://scielo.org/) | Open scholarly journals including regional Parkinson research. | **Public reference**. Check each publication licence and original-language terminology. |
| [Global Index Medicus](https://www.globalindexmedicus.net/) | WHO regional indexes for research underrepresented in major databases. | **Public reference**. Coverage and full-text access differ across regional indexes. |

## Models and methods

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [ModelDB](https://modeldb.science/) | Published computational neuronal and network models. | **Mixed access**. Check model version, code licence, parameters and experimental validation. |
| [BioModels](https://www.ebi.ac.uk/biomodels/) | Computational biological models linked to publications. | **Mixed access**. Check model assumptions, parameter identifiability and applicability to human Parkinson disease. |
| [Open Source Brain](https://www.opensourcebrain.org/) | Open computational neuroscience models and simulation tools. | **Mixed access**. Check model licence, simulator version and original validation. |
| [EBRAINS](https://www.ebrains.eu/) | Brain atlases, models, data discovery and simulation resources. | **Mixed access**. Account, compute and individual-resource conditions vary. |
| [NeuroMorpho.Org](https://neuromorpho.org/) | Neuronal morphology reconstructions for cell-model research. | **Mixed access**. Check species, brain region, reconstruction method and reuse terms. |
| [NINDS Common Data Elements](https://www.commondataelements.ninds.nih.gov/Parkinson%27s%20Disease) | Standardised research measures and Parkinson data definitions. | **Public reference**. Instrument permissions and versions remain separate from variable definitions. |
| [MDS rating scales](https://www.movementdisorders.org/MDS/MDS-Rating-Scales.htm) | Movement-disorder rating-scale documentation and permissions. | **Mixed access**. Some instruments require permission or licensing; do not republish forms without authorisation. |
| [Protocols.io](https://www.protocols.io/) | Versioned experimental and analysis protocols. | **Mixed access**. Read access and reuse differ by protocol; a protocol alone is not validation. |
| [NCBI MeSH](https://www.ncbi.nlm.nih.gov/mesh/) | Controlled biomedical vocabulary for reproducible Parkinson searches. | **Public reference**. Combine indexed terms with title and abstract synonyms to find unindexed work. |

## Molecules and pathways

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [UniProt](https://www.uniprot.org/) | Protein sequences, function and evidence annotations. | **Public reference**. Separate reviewed annotation from computational prediction. |
| [RCSB PDB](https://www.rcsb.org/) | Experimentally determined molecular structures. | **Public reference**. Record PDB ID, construct, method and experimental resolution. |
| [AlphaFold Protein Structure Database](https://alphafold.ebi.ac.uk/) | Predicted protein structures and model-confidence information. | **Public reference**. Predicted structures are not experimental confirmation of mechanism or binding. |
| [Reactome](https://reactome.org/) | Curated biological pathways and reaction annotations. | **Public reference**. Check species and supporting references; enrichment is not causal proof. |
| [WikiPathways](https://www.wikipathways.org/) | Community-maintained pathway models including disease biology. | **Public reference**. Record pathway revision and examine the underlying evidence. |
| [STRING](https://string-db.org/) | Protein association networks and evidence channels. | **Public reference**. Functional associations need not be direct physical interactions. |
| [BioGRID](https://thebiogrid.org/) | Curated genetic and protein interactions. | **Public reference**. Check organism, assay and interaction type. |

## Parkinson cohorts

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [PPMI](https://www.ppmi-info.org/access-data-specimens/download-data) | Longitudinal clinical, imaging, genetic, sensor and biomarker resources. | **Application required**. Requires application, Data Use Agreement and publication-policy compliance. |
| [AMP-PDRD](https://amp-pdrd.org/) | Harmonised Parkinson and related-disorder clinical and molecular resources. | **Application required**. Check current tier, cohort, cloud-workspace and data-export restrictions. |
| [Fox Insight / Fox DEN](https://www.michaeljfox.org/data-resources) | Patient-reported outcomes and associated research data. | **Application required**. Use the provider's Fox DEN access route; self-reported recruitment differs from clinic cohorts. |
| [PDBP](https://pdbp.ninds.nih.gov/) | Clinical, imaging, biofluid and related-disorder biomarker studies. | **Application required**. Public aggregate dashboards are separate from approved researcher access. |
| [BioFIND](https://www.michaeljfox.org/news/biofind) | Clinical assessments and biospecimens for biomarker discovery. | **Application required**. Cross-sectional cohort; overlaps with harmonised AMP-PDRD resources. |
| [LRRK2 Cohort Consortium](https://www.michaeljfox.org/data-sets) | Clinical, genetic and biospecimen studies of LRRK2-related disease. | **Application required**. Follow the foundation's current access route and distinguish component studies. |

## Population cohorts

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [UK Biobank](https://www.ukbiobank.ac.uk/enable-your-research) | Population health, imaging and genetic data for risk and progression research. | **Application required**. Research approval, agreements and fees may apply; not a Parkinson-only cohort. |
| [All of Us Research Hub](https://www.researchallofus.org/) | Population-scale health and genomic research resources. | **Application required**. Public summaries differ from registered and controlled researcher workspaces. |

## Reference and guidance

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [NINDS Parkinson information](https://www.ninds.nih.gov/health-information/disorders/parkinsons-disease) | NIH disease overview and links to Parkinson research programmes. | **Public reference**. Use primary studies for specific research claims. |
| [NICE Parkinson guideline](https://www.nice.org.uk/guidance/ng71) | Evidence-based UK guidance and linked evidence reviews. | **Public reference**. Check currency, jurisdiction and the distinction between guidance and original trials. |

## Scientific integrity

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [PubPeer](https://pubpeer.com/) | Public methodological comments and links to publication concerns. | **Public reference**. Comments are leads requiring independent verification, not findings of misconduct. |
| [Crossmark](https://www.crossref.org/services/crossmark/) | Publisher-deposited corrections, updates and publication-status information. | **Public reference**. Participation is incomplete; absence of a notice is not proof of an unaffected paper. |
| [Retraction Watch Database](https://www.crossref.org/labs/retraction-watch/) | Retraction and related publication-notice discovery. | **Mixed access**. Confirm notice type and scope with the journal; follow reuse conditions. |

## Therapeutic resources

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [Open Targets Platform](https://platform.opentargets.org/) | Target-disease evidence, genetics and drug-development context. | **Public reference**. Aggregated evidence scores are not clinical efficacy estimates. |
| [ChEMBL](https://www.ebi.ac.uk/chembl/) | Compounds, targets and assay-level bioactivity measurements. | **Public reference**. Compare units, assay conditions, target identity and original publications. |
| [PubChem](https://pubchem.ncbi.nlm.nih.gov/) | Chemical identifiers, properties and source-linked bioassays. | **Public reference**. A bioassay result does not establish clinical benefit or safe use. |
| [BindingDB](https://www.bindingdb.org/) | Measured protein-ligand binding data and source references. | **Public reference**. Check affinity type, assay conditions and primary source. |
| [LINCS / CLUE](https://clue.io/) | Cellular perturbation signatures and connectivity analysis. | **Mixed access**. Account requirements vary; signature similarity is hypothesis-generating. |
| [Drugs@FDA](https://www.accessdata.fda.gov/scripts/cder/daf/) | US approval records, labels and review documents. | **Public reference**. Approval is indication-specific and differs by jurisdiction. |
| [EMA medicines](https://www.ema.europa.eu/en/medicines) | European medicine assessments and public regulatory documents. | **Public reference**. Check indication, decision date and current product information. |

## Trials

| Resource | Purpose | Access and research notes |
| --- | --- | --- |
| [ClinicalTrials.gov](https://clinicaltrials.gov/search?cond=Parkinson%20Disease) | Registered studies, protocols, status, outcomes and submitted results. | **Public reference**. A registration does not establish efficacy or regulatory approval. |
| [WHO ICTRP](https://trialsearch.who.int/) | Cross-registry trial discovery including national registries. | **Public reference**. Deduplicate registrations for the same trial; availability can vary. |
| [EU CTIS](https://euclinicaltrials.eu/) | European clinical-trial public information and documents. | **Public reference**. Check disclosure dates and historical EudraCT records separately. |
| [EU Clinical Trials Register](https://www.clinicaltrialsregister.eu/) | Legacy EudraCT trial records and posted results. | **Public reference**. Search CTIS as well for newer European trials. |
| [ISRCTN](https://www.isrctn.com/) | Registered interventional and observational studies. | **Public reference**. Registry status and publications may need separate searches. |
| [ANZCTR](https://www.anzctr.org.au/) | Australian and New Zealand trial registrations. | **Public reference**. Match primary identifiers and recruitment dates before comparison. |
| [UMIN Clinical Trials Registry](https://www.umin.ac.jp/ctr/) | Japanese clinical-study registrations. | **Public reference**. Check Japanese records and linked publications for full details. |
| [Japan Registry of Clinical Trials](https://jrct.niph.go.jp/) | Japanese registered clinical research and trials. | **Public reference**. Language and public disclosure vary by record. |
| [Clinical Trials Registry India](https://ctri.nic.in/) | Indian clinical-trial registrations. | **Public reference**. Match registrations to publications and record retrieval dates. |
| [Brazilian Clinical Trials Registry](https://ensaiosclinicos.gov.br/) | Brazilian trial registrations including rehabilitation research. | **Public reference**. Search Portuguese and English and check duplicate registrations. |

[Methods, link-check gaps and access definitions](evidence/resources/README.md) · [Back to the project](README.md)


## Imaging and neuron research expansion · 20 December 2026

[Imaging hub](https://osrpc.org/imaging.html) · [Methods and licensed figures](evidence/imaging/README.md) · [Clinic discussion guide](evidence/imaging/CLINIC-DISCUSSION-GUIDE.md). The catalogue now has 158 resources, including 18 additional OpenNeuro descriptions; no raw or controlled patient records were imported.
