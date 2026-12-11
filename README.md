# Kanglish Fake-Review Detection

### Transliteration-Aware Review Veracity Analysis in Kannada-English Code-Mixed Text

![Research](https://img.shields.io/badge/Project-Academic_Research-1E3A5F?style=flat-square)
![Version](https://img.shields.io/badge/Release-v1.0.0-2563EB?style=flat-square)
![Model](https://img.shields.io/badge/Model-Frozen-15803D?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?style=flat-square&logo=fastapi)
![Tests](https://img.shields.io/badge/Tests-40%2F40_Passed-15803D?style=flat-square)
![Validation](https://img.shields.io/badge/Scientific_Validation-Pending-D97706?style=flat-square)
![Visibility](https://img.shields.io/badge/Repository-Private-475569?style=flat-square)

**Department of Computer Science and Engineering (Artificial Intelligence & Machine Learning)**  
Global Academy of Technology, Bengaluru

**Research Prototype · Machine Learning · Natural Language Processing · Code-Mixed Text Analysis**

---

## Contents

- [Project Overview](#project-overview)
- [Research Motivation](#research-motivation)
- [Key Contributions](#key-contributions)
- [Dataset](#dataset)
- [Model Architecture](#model-architecture)
- [Experimental Results](#experimental-results)
- [Application](#application)
- [Installation](#installation)
- [Project Roadmap](#project-roadmap)
- [Research Limitations](#research-limitations)
- [Research Team](#research-team)
- [References and Attribution](#references-and-attribution)

---

## Project Overview

Kanglish Fake-Review Detection is an academic research project investigating review deception in Kannada-English code-mixed text, commonly known as **Kanglish**.

The project explores character-level machine learning, multilingual language models, linguistic normalization, transliteration-aware representations and confidence-calibrated screening for source-designated review veracity.

The current reference implementation is a fully developed, locally runnable research application built around a frozen character TF-IDF and calibrated logistic regression model.

| Project Information | Details |
|---|---|
| Research domain | Natural Language Processing |
| Target language | Romanized Kannada-English |
| Classification objective | Truthful versus deceptive reviews |
| Current application model | `gesis980-charlr-1.0.0` |
| Development dataset | 980 reviews |
| Application release | `v1.0.0` |
| Technical development | Completed |
| Independent scientific validation | Pending |

> **Research-use notice:** This application provides diagnostic scores only. Each successful screening response has the operational status `insufficient_evidence`. Scores do not establish that an individual review is fraudulent.

---

## Research Motivation

Online review deception has been extensively investigated in monolingual English. Informal Kannada-English code-mixed text introduces additional linguistic challenges, including inconsistent Romanized spelling, mixed-language vocabulary, abbreviations and phonetic variation.

This research investigates four central questions:

| ID | Research Question |
|---|---|
| RQ1 | How effectively can traditional machine learning models classify source-designated review veracity in AI-converted Kanglish? |
| RQ2 | Does linguistic normalization improve classification performance or spelling robustness? |
| RQ3 | Do multilingual contextual representations offer measurable advantages over character-level features? |
| RQ4 | How well do models trained on converted reviews generalize to independently authored Kanglish reviews? |

The broader research gap is being verified through an ongoing literature survey. Claims of novelty will be finalized after systematic examination of related work.

---

## Key Contributions

- Construction of a provenance-tracked, balanced Kanglish development corpus from GESIS source reviews.
- Controlled comparison of traditional machine learning classifiers and multilingual contextual representations.
- Evaluation of linguistic normalization and spelling-variation robustness.
- Group-aware model evaluation, calibration and uncertainty analysis.
- Development of a reproducible, offline research application with single-review and batch-screening capabilities.
- Preparation of independent linguistic validation and naturally authored Kanglish evaluation protocols.

Both positive and negative experimental findings are preserved to support transparent scientific reporting.

---

## Dataset

### GESIS-980 Development Corpus

The reference model uses human-authored English source reviews from the GESIS Human-AI Review Deception dataset, subsequently converted into Romanized Kannada-English through AI-assisted rewriting.

| Dataset Attribute | Specification |
|---|---|
| Source | GESIS Human-AI Review Deception |
| Development records | 980 |
| Source-truthful records | 490 |
| Source-deceptive records | 490 |
| Class distribution | Balanced — 50:50 |
| Product domain | Smartphones |
| Original language | English |
| Target representation | Kanglish |
| Conversion | AI-assisted English-to-Kanglish rewriting |
| Original source authorship | Human |
| Classification labels | Inherited source veracity |
| Reserved holdout | 100 reviews — locked |
| Independent speaker validation | Pending |

### Dataset Allocation

| Partition | Records | Role | Status |
|---|---:|---|---|
| GESIS Development | 980 | Training and grouped evaluation | Completed |
| GESIS Reserved Holdout | 100 | Independent converted-data evaluation | Locked |
| Natural Kanglish | Collection ongoing | Target-language evaluation | Pending |

The reserved holdout is maintained separately under custodian control and is not used for model development, hyperparameter tuning or model selection.

### Research Scope

GESIS-980 is the reference model for this application. The separate dataset expansion feasibility study is closed; it did not train or evaluate an expanded classifier. The earlier 100-review pilot is not the reserved GESIS holdout, which remains locked.

The bilingual snapshot documents source lineage, but some Kanglish wording differs from the frozen training input. The two versions are not interchangeable.

---

## Model Architecture

### Frozen Reference Model

**Model ID:** `gesis980-charlr-1.0.0`

The selected reference model combines character-level TF-IDF features with logistic regression and grouped sigmoid calibration.

Character-level features were retained because more complex contextual and normalized representations did not demonstrate a statistically established advantage sufficient to justify replacing the reference architecture.

```mermaid
flowchart TD
    A["Original Kanglish Review"] --> B["Input Validation"]
    B --> C["Character TF-IDF"]
    C --> D["Logistic Regression"]
    D --> E["Grouped Sigmoid Calibration"]
    E --> F["Diagnostic Probabilities"]
    F --> G["Research Screening Policy"]
    G --> H["Insufficient Evidence"]
```

### Technical Specification

| Component | Configuration |
|---|---|
| Feature representation | Character TF-IDF |
| N-gram range | 3–5 characters |
| Term frequency | Sublinear |
| Feature normalization | L2 |
| Maximum features | 10,000 per branch |
| Case handling | Lowercase |
| Punctuation | Retained |
| Classifier | Logistic Regression |
| Solver | `liblinear` |
| Regularization parameter | `C = 0.25` |
| Maximum iterations | 500 |
| Random seed | 42 |
| Calibration | Three group-disjoint sigmoid calibration components |
| Model input | Original Kanglish text |
| Model artifact | `candidate.joblib` |
| Operational status | `insufficient_evidence` |

The frozen reference artifact does not apply experimental linguistic spelling normalization before prediction.

### Experimental Methodology

The development protocol uses five-fold outer stratified-group cross-validation with group-disjoint inner folds.

The evaluation framework includes:

- Group-aware partitioning.
- Training-fold-only feature extraction and fitting.
- Nested hyperparameter selection.
- Group-disjoint probability calibration.
- Transliteration and normalization ablation.
- Controlled spelling perturbations.
- Shortcut and bias diagnostics.
- Paired statistical comparisons.

Development evaluation results are reported separately from independent test performance.

---

## Experimental Results

### Frozen Reference Performance

![Accuracy](https://img.shields.io/badge/Accuracy-69.80%25-2563EB?style=for-the-badge)
![Macro F1](https://img.shields.io/badge/Macro_F1-0.6980-2563EB?style=for-the-badge)
![ROC AUC](https://img.shields.io/badge/ROC--AUC-0.7763-2563EB?style=for-the-badge)

| Evaluation Metric | Result |
|---|---:|
| Accuracy | **69.80%** |
| Macro F1-score | **0.6980** |
| ROC-AUC | **0.7763** |
| Average precision | 0.7652 |
| Brier score | 0.1933 |
| Selective accuracy | 91.48% |
| Selective coverage | 17.96% |
| Median warm inference latency | 5.59 ms |

*Results correspond to the Phase 2 grouped development evaluation associated with the frozen Character LR reference model. Inference latency was measured on the development laptop.*

### Confidence-Based Evaluation

At a confidence threshold of 0.80, the development evaluation recorded:

| Attribute | Result |
|---|---:|
| Total evaluated reviews | 980 |
| Reviews meeting the confidence threshold | 176 |
| Correct predictions within that subset | 161 |
| Selective accuracy | 91.48% |
| Development coverage | 17.96% |

> **Interpretation:** The 91.48% selective accuracy applies only to the high-confidence subset before application input guards. It is not the overall accuracy of the model.

The current application conservatively retains `insufficient_evidence` as its operational screening status.

### Comparative Model Experiments

| Experimental Architecture | Macro F1 |
|---|---:|
| MuRIL + Character TF-IDF | 0.7010 |
| XLM-R + Character TF-IDF | 0.7000 |
| Multinomial Naive Bayes | 0.7000 |
| Phase 4 Character LR | 0.7000 |
| **Frozen Character LR — Phase 2** | **0.6980** |
| MiniLM + Character TF-IDF | 0.6939 |
| MiniLM | 0.6541 |
| MuRIL | 0.6399 |
| XLM-R | 0.5777 |

*Selected experimental results from Phases 2–4. Higher observed scores do not establish statistical superiority.*

### Research Findings

The experiments established the following preliminary observations:

- Character-level representations remain competitive with substantially more complex multilingual models.
- Contextual embeddings alone underperformed character-based methods.
- Hybrid contextual and character representations produced small observed improvements without statistically established superiority.
- Linguistic normalization did not demonstrate a reliable macro-F1 improvement.
- Independent linguistic validation is necessary before drawing broader conclusions about spelling robustness.

---

## Application

### KangLens local research interface

KangLens is the default interface for the frozen GESIS-980 model. It runs on loopback without paid APIs or external AI services. The model and its diagnostic-only policy are unchanged.

OCR extracts Latin-script text from images in the browser. CSV selection previews rows locally; **Screen reviews** sends the selected review column to the local API. CSV export omits original review text. Spelling normalization is a separate diagnostic and does not rewrite screening input.

### Application Modules

| Module | Functionality |
|---|---|
| Home and Dashboard | Research scope, methodology and frozen model information |
| Analyze | Typed reviews, browser OCR and diagnostic scores |
| Batch | Local CSV preview, explicit screening and diagnostics export |
| Dataset and Experiments | Provenance, limitations and archived development results |

### Previous interface screenshots

The screenshots below show the earlier GESIS-980 v1.0.0 interface, not KangLens.

![Earlier application dashboard](app/screenshots/01-dashboard.png)

| Review Screening | Batch Screening |
|---|---|
| ![Review Screening](app/screenshots/02-screening.png) | ![Batch Screening](app/screenshots/03-batch.png) |

| Model Evaluation | Dataset & Research |
|---|---|
| ![Model Evaluation](app/screenshots/04-evaluation.png) | ![Dataset and Research](app/screenshots/05-dataset.png) |

| Methodology | Dark Theme |
|---|---|
| ![Methodology](app/screenshots/06-methodology.png) | ![Dark Theme](app/screenshots/08-dark-theme.png) |

### Screening Result Interface

![Screening Result](app/screenshots/07-screening-result.png)

### Application Capabilities

- Single-review and batch screening.
- Calibrated diagnostic probabilities.
- Input validation and conservative abstention.
- Normalization diagnostics.
- CSV result export.
- Responsive desktop, tablet and mobile layouts.
- Light and dark themes.
- Offline model inference.
- Windows-compatible startup launchers.

---

## Technology Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![HTML](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-Browser_Testing-2EAD33?style=flat-square)

| Layer | Technology |
|---|---|
| Machine learning | Scikit-learn |
| Experimental contextual models | PyTorch, Transformers, MuRIL, XLM-R, MiniLM |
| Backend | Python, FastAPI, Uvicorn |
| Frontend | HTML, CSS, JavaScript |
| Model serialization | Joblib |
| Browser automation | Playwright |
| Local execution | Windows PowerShell and Batch |

---

## Installation

### Prerequisites

- Windows 10 or Windows 11, x64.
- Python 3.14.4 — independently tested release environment.
- Access to the authorized frozen model artifact.
- Sufficient storage for the application, dependencies and virtual environment.

Private datasets are not required for application inference.

### Option 1: Start KangLens

From the repository root, install the pinned app dependencies in a local environment and start the app:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\app\backend\requirements.txt
.\app\start_app.bat
```

The launcher opens `http://127.0.0.1:8000/`. Press Ctrl+C to stop, use `--port 8002` if needed, or add `--no-browser` for an automated run. The archived views and OCR work without the model; live screening requires the separately authorized model at `app/backend/candidate.joblib`. Never commit that file.

### Option 2 — Verified Offline Release

Obtain the authorized release package from the research team:

```text
GESIS980_Research_Application_v1.0.0.zip
```

Extract the archive and open PowerShell in the extracted directory.

Verify the release:

```powershell
py -3.14 verify_release.py
```

Create an isolated Python environment:

```powershell
py -3.14 -m venv .venv
```

Install the bundled dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install --no-index --find-links wheels -r backend/requirements.txt
```

Start the application:

```powershell
.\start_app.bat
```

Open the local application at:

**http://127.0.0.1:8000/**

The collaboration repository does not ship the frozen model or the offline archive. Obtain them only through the research team's approved internal distribution process. Without the frozen model, `/health` and screening endpoints return HTTP 503.

---

## Protected Render Deployment

`render.yaml` defines one password-protected Docker web service that serves both the KangLens UI and API. It selects a paid service with a 1 GB persistent disk, generates `KANGLENS_ACCESS_PASSWORD`, and disables automatic service deployments.

1. Use a dedicated private deployment repository approved for third-party hosting and the included aggregate research views. Only include the reviewed runtime files in the Docker build allowlist plus `render.yaml`. `.dockerignore` limits the build context, not the files a hosting provider can read from a connected Git repository. Do not publish or connect the full research history without clearance.
2. In the [Render Dashboard](https://dashboard.render.com/), choose **New > Blueprint**, connect the approved repository, and review the paid resources before selecting **Deploy Blueprint**. Sign in over HTTPS as `kanglens` using the generated password from the service's Environment page.
3. Separately authorize and provision the checksum-verified model at `/var/data/candidate.joblib`, readable by user `10001`, then restart the service. Do not add the model to Git or the Docker image. `/healthz` reports server liveness; the authenticated `/health` reports whether the model is ready. Without an approved model the UI loads but screening returns HTTP 503.

See Render's [Blueprint setup](https://render.com/docs/infrastructure-as-code#setup) and [persistent disk documentation](https://render.com/docs/disks).

## API Reference

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Application health and availability |
| GET | `/model-info` | Frozen model metadata |
| GET | `/research-metrics` | Archived grouped development metrics |
| POST | `/screen` | Individual review screening |
| POST | `/screen-batch` | Batch review screening |
| POST | `/normalization-diagnostic` | Token-level normalization analysis |

This contract applies to KangLens and the verified offline release. Interactive FastAPI documentation is disabled. Send review text in a JSON request body, not a URL query. See the [release README](release/README.md) for input limits and response behavior.

---

## Quality Assurance

KangLens includes source-only API tests and a Chromium workflow using synthetic inputs. With the app dependencies installed:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s app/tests -p test_kanglens.py
```

With Playwright, its Chromium build, and the authorized local model available, run `app/tests/kanglens_browser.py` while the app is serving. See the [third-party asset notices](app/kanglens/licenses/NOTICE.md) for bundled OCR and fonts.

![Tests](https://img.shields.io/badge/Automated_Tests-40%2F40_Passed-15803D?style=for-the-badge)
![Audit](https://img.shields.io/badge/Technical_Audit-Completed-15803D?style=for-the-badge)

The released application completed an independent technical audit covering:

- Model artifact integrity and probability reproducibility.
- Backend API validation and error handling.
- Frontend functionality and actual backend integration.
- Batch processing and CSV downloads.
- Responsive layouts and keyboard navigation.
- Offline dependency installation.
- Windows launcher behaviour.
- Security and privacy safeguards.
- Preservation of the research abstention policy.

### Release Integrity

| Artifact | Verification |
|---|---|
| Frozen model | SHA-256 verified |
| Application release | SHA-256 verified |
| Manifest-listed release files | 60 verified |
| Named automated tests and scenarios | 40 passed |
| Independent browser regression workflow | Passed |
| Offline installation | Verified |
| Reserved holdout | Untouched |

### Frozen Model SHA-256

```text
fd27b7bdd88053b0b5ac9edca30059d7d9b277d5f1e27fee9227110bc47286ac
```

### Release Archive SHA-256

```text
09d38d7c006a460d284d76f3589cf48f95588ea488bb5755d7828a3d93ffb393
```

The GESIS-980 reference is preserved independently of all future expanded-dataset experiments.

---

## Project Roadmap

### Completed Development

- [x] Dataset collection and conversion
- [x] Source-label and provenance verification
- [x] Traditional machine learning experiments
- [x] Multilingual contextual model experiments
- [x] Linguistic normalization experiments
- [x] Human-validation protocol preparation
- [x] Reference model selection and freeze
- [x] Backend API development
- [x] Frontend and UI development
- [x] End-to-end testing
- [x] Independent technical audit
- [x] Offline application release
- [x] GESIS licensing documentation
- [x] Independent project backup and integrity verification

### Ongoing Research

- [ ] Complete the prepared two-reader linguistic assessment on the same frozen development pairs
- [ ] Linguistic normalization and spelling-rule validation
- [ ] Naturally authored Kanglish review collection
- [ ] Independent truthful/deceptive label validation
- [ ] Systematic literature survey
- [ ] Research gap and novelty verification

### Final Scientific Validation

- [ ] Finalize independent evaluation protocol
- [ ] Evaluate naturally authored Kanglish reviews
- [ ] Complete statistical analysis
- [ ] Review the local manuscript draft and obtain required approvals before any submission

---

## Research Limitations

The project explicitly acknowledges the following limitations:

1. The 980 development reviews are AI-assisted conversions of English reviews, not naturally authored Kanglish.
2. Classification labels are inherited from the source corpus.
3. Independent Kannada-speaker validation remains incomplete.
4. Performance on naturally authored Kanglish has not yet been established.
5. Transliteration-aware normalization has not demonstrated a statistically reliable classification advantage.
6. Missing source metadata limits complete verification of product-level and reviewer-level relationships.
7. Development cross-validation does not constitute independent external validation.
8. Experimental fabricated reviews should not be equated with verified real-world fraudulent reviews.

Earlier linguistic feedback does not establish paired agreement, classifier accuracy, or generalization. See [project status](PROJECT_STATUS.md) for the pending validation work.

These limitations motivate the ongoing independent validation and natural Kanglish collection work.

---

## Research Ethics and Data Governance

This repository follows a research-first data governance policy.

- Participant involvement must be voluntary and appropriately consented.
- Private participant information must not be committed to GitHub.
- Restricted datasets and original private correspondence must remain outside the collaboration repository.
- The reserved holdout must remain inaccessible during model development.
- Experimentally fabricated reviews must remain private research samples.
- Dataset usage must comply with applicable permissions and attribution requirements.
- Experimental scores must not be used as evidence against individual reviewers.

Repository visibility is private. Private repository access does not independently establish permission to redistribute research data.

---

## Research Team

**Global Academy of Technology, Bengaluru**  
Department of Computer Science and Engineering (Artificial Intelligence & Machine Learning)

**Team members:** Ayush, Ganesh B R, Churni A, and Harshitha Reddy

**Research Guide:** Prof. Chaitra R

---

## References and Attribution

### GESIS Human-AI Review Deception

Netze, L., Maurer, M., Soldner, F., and Wagner, C.  
*Comparing Human and AI Deception in Online Reviews.*  
KONVENS 2026.

- [GESIS Dataset — Hugging Face](https://huggingface.co/datasets/gesis/human-ai-review-deception)
- [GESIS Research Repository](https://github.com/gesiscss/human-ai-review-deception)

### Original Upstream Research

Soldner, F., Kleinberg, B., and Johnson, S. D. (2022). *Confounds and overestimations in fake review detection: Experimentally controlling for product-ownership and data-origin.* PLOS ONE, 17(12), e0277869.

- [Original PLOS ONE Research Article](https://doi.org/10.1371/journal.pone.0277869)
- [Original Dataset — OSF](https://osf.io/29euc/)

### Licensing

| Resource | Declared License |
|---|---|
| Original Soldner et al. dataset | CC BY 4.0 |
| GESIS downstream dataset | MIT |
| Project source code | To be finalized by the research team |

Applicable upstream attribution, copyright notices and downstream licensing conditions must be retained.

These declarations do not by themselves authorize redistribution of project artifacts. See [dataset attribution](DATASET_ATTRIBUTION.md) and the [data access policy](DATA_ACCESS_POLICY.md).

---

## Acknowledgments

We acknowledge the contributions of the original dataset authors, the GESIS research team, our research guide, independent Kannada-speaking reviewers and the Department of Computer Science and Engineering (AI & ML), Global Academy of Technology.

---

**Kanglish Fake-Review Detection Research**

Global Academy of Technology · CSE (AI & ML)

*Technical development completed. Independent scientific validation ongoing.*

**Frozen Reference: `gesis980-charlr-1.0.0` | Release: `v1.0.0`**
