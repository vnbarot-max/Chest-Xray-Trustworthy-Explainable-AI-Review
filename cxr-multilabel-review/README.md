# Multi-Label Classification of Chest X-Ray Findings: A Comprehensive Review of Image-Based, Text-Based and Multimodal Approaches

**Review article** · 24 pages · 10 sections · 4 tables · 5 figures · 53 references (IEEE style)

**Vishakha Barot**¹ · *Ph.D. Research Scholar* · Department of Computer Science &
Engineering, Karnavati University, Gandhinagar, Gujarat, India ·
[1202406020001@karnavatiuniversity.ac.in](mailto:1202406020001@karnavatiuniversity.ac.in)

A structured review that reconciles three literatures that address the same clinical
problem from different starting points: image-based models trained on weak image-level
labels, text-based systems that convert free-text radiology reports into structured
supervision, and multimodal vision–language models that learn directly from
image–report pairs.

---

## Deliverables

| File | Description |
|---|---|
| [`paper/Multi-Label_CXR_Review.pdf`](paper/Multi-Label_CXR_Review.pdf) | Formatted article (A4, 24 pages) |
| [`paper/Multi-Label_CXR_Review.docx`](paper/Multi-Label_CXR_Review.docx) | Editable Word source |

---

## Abstract

Chest radiography remains the most frequently performed diagnostic imaging examination
worldwide, and its interpretation requires the simultaneous assessment of multiple,
frequently co-occurring findings. Automated multi-label classification has therefore
become a central problem in medical computer vision, yet the field is fragmented across
three largely separate literatures: image-based models trained on weak image-level
labels, text-based systems that convert free-text radiology reports into structured
supervision, and multimodal approaches that learn a shared image–text representation.
This review synthesises 40 studies published between 2016 and 2026, identified through a
structured search of PubMed, Crossref and arXiv in which 2,057 records were screened and
208 assessed for eligibility. We propose a four-layer analytical framework spanning data
and supervision, label construction, modelling families and evaluation, and apply it to
compare architectures, loss functions, report-labelling pipelines, pretraining
objectives and benchmark datasets. The evidence indicates that progress has been driven
less by architectural novelty than by the quality and scale of supervision:
report-derived labels and vision–language pretraining now surpass fully supervised
baselines in zero-shot and low-label regimes, while label noise, long-tailed prevalence,
shortcut learning and cross-site domain shift remain unresolved. Reported areas under the
receiver operating characteristic curve are not directly comparable because splits,
thresholds and label definitions differ across studies. The review contributes a unified
taxonomy, a comparative synthesis of 40 studies, a structured gap analysis and a
six-stage research agenda intended to guide clinically meaningful progress in multi-label
chest radiograph interpretation.

**Keywords:** chest radiography; multi-label classification; deep learning;
vision–language models; report labelling; label noise

---

## Key findings

- **Supervision dominates architecture.** The step change associated with
  vision–language pretraining is larger than the cumulative gains from several
  generations of architectural refinement on the same labels.
- **Report-mined labels set the ceiling.** Because supervision is extracted from clinical
  prose written for communication rather than annotation, no model can be meaningfully
  better than the labels it is trained on.
- **The field has optimised the metric rather than the task.** Mean AUROC over fourteen
  findings rewards performance on the head of the distribution and is insensitive to
  calibration, rare findings and subgroup performance.
- **Evidence for clinical benefit is thinner than evidence for technical performance.**
  Reader studies and prospective evaluations are rare; the few that exist show that
  benefit depends on integration and trust, not standalone accuracy.
- **Equity is not peripheral.** Underdiagnosis in under-served populations and the
  encoding of race in radiographs are properties of the evidence base that propagate
  into deployed systems unless addressed deliberately.

---

## Structure of the paper

| Section | Content |
|---|---|
| 1. Introduction | Background, importance, current developments, motivation, organisation |
| 2. Research Background | History, formal definition, data characteristics, evaluation conventions, five-stage evolution |
| 3. Literature Review | Image-based (§3.1), text-based (§3.2), multimodal (§3.3), datasets (§3.4), reproducibility (§3.5) |
| 4. Review Methodology | Design, information sources, search string, eligibility, screening, quality appraisal |
| 5. Tables and Figures | Table 1 study comparison · Table 2 technique families · Table 3 datasets · Table 4 gap analysis; Figures 1–5 |
| 6. Comparative Analysis | Cross-family comparison, performance, advantages and disadvantages, strengths of the evidence base |
| 7. Research Gaps and Challenges | Gaps in data and labels, modelling, evaluation and translation; cross-cutting challenges |
| 8. Future Research Directions | Six-stage agenda (§8.1–§8.7) |
| 9. Discussion | Four observations, implications by audience, limitations |
| 10. Conclusion | Principal findings, contributions, outlook |
| References | 53 entries, IEEE style, numbered by first appearance |

---

## Figures

**Figure 1 — Four-layer analytical framework** used to make the three literatures
commensurable (data and supervision → label construction → modelling families →
evaluation).

![Figure 1: four-layer analytical framework](figs/fig1_framework.png)

**Figure 2 — PRISMA 2020 flow diagram** of identification, screening, eligibility and
inclusion (2,008 + 53 records → 2,057 screened → 208 eligible → 40 included).

![Figure 2: PRISMA 2020 flow diagram](figs/fig2_prisma.png)

**Figure 3 — Taxonomy** of existing techniques organised by the three approach families.

![Figure 3: taxonomy of existing techniques](figs/fig3_taxonomy.png)

**Figure 4 — Comparative analysis.** (a) Annual volume of records retrieved by the
search; (b) indicative ranges of reported mean AUROC by approach family.

![Figure 4: comparative analysis](figs/fig4_comparative.png)

**Figure 5 — Proposed six-stage research framework**, with cross-cutting enablers and a
feedback loop from deployment evidence to model refinement.

![Figure 5: proposed six-stage research framework](figs/fig5_future.png)

---

## Repository layout

```
.
├── paper/
│   ├── Multi-Label_CXR_Review.pdf      # formatted article (24 pp., A4)
│   └── Multi-Label_CXR_Review.docx     # editable Word source
├── figs/
│   ├── fig1_framework.png              # 300 dpi
│   ├── fig2_prisma.png
│   ├── fig3_taxonomy.png
│   ├── fig4_comparative.png
│   ├── fig5_future.png
│   └── generate_figures.py             # regenerates all five figures
├── src/
│   ├── build.py                        # assembles the .docx (python-docx)
│   ├── content1.py                     # title, abstract, §1–2
│   ├── content2.py                     # §3 literature review
│   ├── content3.py                     # §4–10
│   ├── tables.py                       # Tables 1–4 (caption, widths, rows)
│   └── refs.py                         # 53 IEEE reference strings
├── data/
│   ├── references.csv                  # all 53 references with DOI links
│   ├── table1_study_comparison.csv     # 25 representative studies (Table 1)
│   ├── prisma_flow.json                # PRISMA counts
│   ├── year_counts.csv                 # Fig. 4(a) data
│   └── search_strategy.md              # query, sources, eligibility, appraisal
├── requirements.txt
├── Makefile
├── CITATION.cff
├── LICENSE                             # CC BY 4.0 (text)
└── LICENSE-CODE                        # MIT (build scripts)
```

---

## Reproducibility

### Rebuild the article

Requires Python 3.10+ and LibreOffice (for the PDF step).

```bash
pip install -r requirements.txt
make paper        # python src/build.py && soffice --convert-to pdf
```

`src/build.py` performs citation numbering in document order (including table cells),
compresses citation runs (`[5]–[7]`), lays out the tables with fixed column widths and
embeds the figures. The build fails loudly if a citation key is missing from `refs.py`
or if a reference is never cited, so the reference list cannot silently drift.

### Regenerate the figures

```bash
make figs         # python figs/generate_figures.py
```

All figures are generated at 300 dpi from hard-coded data in the script — no external
plotting data files are required.

---

## Data provenance

- **Reference DOIs** were verified against the Crossref and DataCite REST APIs before
  inclusion. 51 of the 53 references carry a DOI; the two exceptions are conference
  papers that were never assigned one (Dosovitskiy et al., ICLR 2021; Vaswani et al.,
  NeurIPS 2017). See [`data/references.csv`](data/references.csv).
- **PRISMA counts and the year distribution** in Figure 4(a) come from the actual search
  executed on 27 November 2026, not from estimates. See
  [`data/prisma_flow.json`](data/prisma_flow.json) and
  [`data/search_strategy.md`](data/search_strategy.md).
- **Performance values** in the manuscript are reported only where they are
  well established in the primary literature (e.g. 0.748 mean AUROC for Wang et al.;
  0.841 pneumonia AUROC for CheXNet). Figure 4(b) ranges are explicitly labelled
  *indicative*: they aggregate heterogeneous datasets and splits and are not directly
  comparable.

---

## Citation

If you use this review, please cite it as:

```bibtex
@article{barot2026cxr,
  title   = {Multi-Label Classification of Chest X-Ray Findings: A Comprehensive
             Review of Image-Based, Text-Based and Multimodal Approaches},
  author  = {Barot, Vishakha},
  year    = {2026},
  note    = {Review article, 53 references},
  url     = {https://github.com/<your-username>/cxr-multilabel-review}
}
```

A machine-readable [`CITATION.cff`](CITATION.cff) is included.

---

## License

- **Text, tables and figures** (`paper/`, `figs/`, `data/`) — CC BY 4.0, see
  [`LICENSE`](LICENSE).
- **Build scripts** (`src/`, `figs/generate_figures.py`) — MIT, see
  [`LICENSE-CODE`](LICENSE-CODE).

## Contact

Vishakha Barot, Ph.D. Research Scholar — [1202406020001@karnavatiuniversity.ac.in](mailto:1202406020001@karnavatiuniversity.ac.in)

Department of Computer Science & Engineering, Karnavati University,
Gandhinagar, Gujarat, India
