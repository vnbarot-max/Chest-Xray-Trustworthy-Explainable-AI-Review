# Search strategy and eligibility criteria

Search executed: **27 November 2026**.

## Information sources

| Source | Access method | Role |
|---|---|---|
| PubMed | NCBI E-utilities API | Primary biomedical index |
| Crossref | REST API | IEEE Xplore, SpringerLink, Elsevier, ACM, ACL Anthology records |
| arXiv | DataCite DOI resolution | Vision–language and foundation-model preprints |

No date restriction was applied. The retrieved literature is concentrated between
2017 and 2026 because the task as currently formulated did not exist before the
release of ChestX-ray14.

## PubMed query

```
("chest radiograph"[tiab] OR "chest x-ray"[tiab] OR "chest radiography"[tiab] OR "chest radiographs"[tiab]) AND ("multi-label"[tiab] OR "multilabel"[tiab])
OR
("chest radiograph"[tiab] OR "chest x-ray"[tiab] OR "chest radiography"[tiab]) AND ("vision-language"[tiab] OR "vision language"[tiab] OR "contrastive"[tiab] OR "foundation model"[tiab] OR "large language model"[tiab])
OR
("chest radiograph"[tiab] OR "chest x-ray"[tiab] OR "chest radiography"[tiab]) AND ("deep learning"[tiab] OR "convolutional"[tiab] OR transformer[tiab]) AND (diagnos*[tiab] OR classif*[tiab])
```

The query returned **2,008** records. Complementary Crossref and arXiv searches plus
backward/forward citation snowballing identified **53** further records, of which
**4** were duplicates of PubMed records.

## Screening flow (PRISMA 2020)

| Stage | n |
|---|---|
| Records identified (PubMed 2,008 + other sources 53) | 2,061 |
| Duplicates removed | 4 |
| Records screened (title/abstract) | 2,057 |
| Records excluded | 1,849 |
| — out of scope (no multi-label, report-labelling or multimodal contribution) | 1,241 |
| — not specific to chest radiography | 494 |
| — reviews, editorials or case reports | 79 |
| — single disease in binary formulation | 35 |
| Records assessed for eligibility (full text) | 208 |
| Studies included in qualitative synthesis | 40 |
| Eligible but retained only for bibliometric mapping (Fig. 4a) | 168 |

Synthesis composition: image-based 15 · text-based 4 · multimodal 11 · datasets,
benchmarks and other methodological studies 10 (total 40).

The 53 references comprise 40 included studies plus 13 technical and methodological
references: PRISMA 2020, a multi-label learning survey, the ResNet and DenseNet
backbones, focal and asymmetric loss, the vision transformer, Grad-CAM, a multimodal
learning survey, and the generalist biomedical foundation models that frame the
future-directions discussion.

## Eligibility criteria

**Inclusion**

1. Concerns chest radiographs rather than other modalities.
2. Addresses multi-label classification of findings, or a task directly supporting
   it (report labelling, structured report extraction, vision–language pretraining
   evaluated on multi-label classification).
3. Reports a quantitative evaluation on at least one CXR dataset.
4. Written in English.
5. Dataset/benchmark papers are eligible when they define a multi-label task or
   release labels used for one.

**Exclusion**

1. Single binary disease task (e.g. COVID-19 or tuberculosis detection) without a
   multi-label component.
2. Non-radiographic modalities, acquisition or post-processing without a
   classification contribution.
3. Editorials, commentaries, case reports or corrections.
4. No quantitative evaluation.

Narrative and systematic reviews were not included as primary evidence but were
used to cross-check search completeness.

## Quality appraisal

Three criteria, reported separately rather than as a composite score:

- evaluation beyond a single in-distribution split;
- release of code, weights or labels sufficient for reproduction;
- reporting beyond a single AUROC (calibration, AUPRC, subgroup performance).

Summary evidence levels:

| Level | Definition |
|---|---|
| A | External or multi-institutional validation, or a benchmark contribution with released labels and reproducible protocol |
| B | Public benchmark with comparison to published baselines, no external validation |
| C | Private or single-centre cohort, or preprint without reproducible artefacts |

## Limitations

- Screening performed by a single reviewer (no duplicate screening).
- English-language, PubMed-centric search.
- Preprints included where central to the field.
- No formal risk-of-bias instrument; evidence-level grading is a pragmatic
  substitute, not a validated tool.
