# Kanglish Fake-Review Detection

**Repository:** `kanglish-fake-review-detection`  
**Model:** `gesis980-charlr-1.0.0` (frozen reference)  
**Status:** Technical completion — scientific validation pending  
**Visibility:** Private

---

## Project Title and Objective

**Kanglish Fake-Review Detection** is a research application for transliteration-aware fake-review detection in Kannada-English code-mixed text. The project screens smartphone reviews written in Kanglish (Romanized Kannada-English) for source-designated review veracity using a frozen character TF-IDF + logistic regression model trained on 980 GESIS development reviews.

**Objective:** Provide a locally runnable, open research prototype for evaluating source-designated review veracity in Kanglish text, with full documentation, reproducible experimental results, and a clear path toward independent scientific validation.

---

## Research Problem

Online review deception is a well-studied problem, but most work focuses on monolingual English text. Kannada-English code-mixed text ("Kanglish") — common in Indian e-commerce reviews — lacks:

1. **Labeled datasets:** No established public corpus of naturally authored Kanglish reviews with veracity ground truth.
2. **Validated models:** No experimentally validated deception detection models for Kanglish.
3. **Normalization understanding:** The effect of Kannada transliteration normalization on deception detection performance is unestablished.
4. **Cross-lingual generalization:** Whether models trained on AI-converted Kanglish generalize to naturally authored Kanglish is unknown.

This project addresses gaps 1–3 using the GESIS-980 development corpus (980 AI-converted English smartphone reviews translated to Kanglish) and establishes a foundation for gap 4.

---

## GESIS-980 Model Architecture

The frozen reference model `gesis980-charlr-1.0.0` combines three original character 3–5-gram TF-IDF pipelines with logistic regression and grouped sigmoid calibration.

| Component | Specification |
|-----------|---------------|
| Model type | Character TF-IDF + Logistic Regression |
| N-gram range | Character 3–5 grams |
| Vectorizer | Sublinear TF, L2 normalization, lowercase, punctuation kept |
| Max features | 10,000 per branch |
| Classifier | Logistic Regression, `liblinear`, `C=0.25`, 500 iterations, seed 42 |
| Calibration | Grouped sigmoid calibration (3 group-disjoint folds) |
| Input | Original Kanglish review text (no linguistic rewrite before prediction) |
| Output | Fake-like probability, Genuine-like probability, Calibrated confidence |
| Decision | `insufficient_evidence` for every input (abstention by default) |
| Model artifact | `candidate.joblib` (frozen, SHA-256 verified) |

**Training protocol:** 5-fold outer stratified-group cross-validation with group-disjoint inner folds for cell selection and `C` tuning. Vocabulary, IDF, normalization, fitting, and calibration are learned inside training folds only.

---

## Dataset Summary

| Attribute | Value |
|-----------|-------|
| Dataset | GESIS human-ai-review-deception |
| Source paper | "Comparing Human and AI Deception in Online Reviews" (KONVENS 2026) |
| Paper DOI | https://doi.org/10.1371/journal.pone.0277869 |
| Authors | Linus Netze, Maximilian Maurer, Felix Soldner, Claudia Wagner |
| Upstream license | CC BY 4.0 (OSF: https://osf.io/29euc/) |
| Downstream license | MIT (Hugging Face: gesis/human-ai-review-deception) |
| Development reviews | 980 (490 source-truthful, 490 source-deceptive) |
| Text type | AI-converted English smartphone reviews → Kanglish (Roman script) |
| Conversion method | ChatGPT English-to-Kanglish rewrite |
| Source authorship | All human (no LLM-generated dev records used) |
| Groups | 930 development groups |
| Reserved holdout | 100 reviews (locked, separate custodian, never accessed) |

**Important:** All 980 development reviews are AI-assisted conversions of English smartphone reviews. Performance on naturally authored Kanglish is unestablished.

---

## Verified Development Metrics

Results are from Phase 2 out-of-fold cross-validation on the 980-review GESIS development population. These are **development estimates**, not independent test results.

| Metric | Value |
|--------|-------|
| Accuracy | 69.80% |
| Macro F1 | 0.6980 |
| ROC-AUC | 0.7763 |
| Brier score | 0.1933 |
| Selective accuracy | 91.48% at 17.96% development coverage (confidence ≥ 0.80) |
| Average precision | 0.7652 |

**Best cell:** Character LR (`char_lr`) at 0.6979 macro F1.

---

## Application Screenshots

| Page | Screenshot |
|------|------------|
| Dashboard | `app/screenshots/01-dashboard.png` |
| Review Screening | `app/screenshots/02-screening.png` |
| Batch Screening | `app/screenshots/03-batch.png` |
| Model Evaluation | `app/screenshots/04-evaluation.png` |
| Dataset & Research | `app/screenshots/05-dataset.png` |
| Methodology | `app/screenshots/06-methodology.png` |
| Screening Result | `app/screenshots/07-screening-result.png` |
| Dark Theme | `app/screenshots/08-dark-theme.png` |

---

## Local Installation and Startup Instructions

### Prerequisites

- Python 3.8 or later (Python 3.14 tested)
- Windows 10 or 11
- ~250 MB free disk space

### Option 1: Windows Batch Launcher (Recommended)

```cmd
cd app
start_app.bat
```

### Option 2: PowerShell Launcher

```powershell
cd app
.\start_app.ps1
```

### Option 3: Manual Setup

```cmd
cd app\backend
pip install -r requirements.txt
python -m uvicorn api:app --host 127.0.0.1 --port 8000
```

Then open: http://127.0.0.1:8000

### Verification

1. Backend health: http://127.0.0.1:8000/health → `{"status":"ready","model_version":"gesis980-charlr-1.0.0"}`
2. Frontend loads: http://127.0.0.1:8000/ → Dashboard page
3. All 6 navigation buttons work
4. Screening produces results for valid Kanglish input

---

## Completed Work

| Phase | Description | Status |
|-------|-------------|--------|
| Phase 1B | Training gate authorization, license verification, source revision validation | Complete |
| Phase 2 | GESIS-only training, Character LR best cell (0.6980 macro F1) | Complete |
| Phase 3 | MuRIL and XLM-R checkpoint experiments (no statistically established improvement) | Complete |
| Phase 4 | Normalization pipeline, transliteration ablation, spelling robustness | Complete |
| Phase 5 | Linguistic validation package, dataset expansion plan, human action checklist | Complete |
| Phase 6 | Model candidate selection, API specification, inference contract | Complete |
| Phase 7 | Backend: FastAPI with 6 endpoints, normalization diagnostic | Complete |
| Phase 8 | Frontend: 6-page SPA, responsive design, dark/light theme, accessibility | Complete |
| Phase 9 | Testing: 40/40 tests passed, screenshots, deliverable reports | Complete |

**Automated tests: 40/40 passed**
- 8 Phase 6 backend tests
- 18 extended backend tests
- 9 Playwright browser tests (all 6 pages, screening flow, responsive, dark theme, accessibility)
- 5 additional integration/e2e tests

---

## Remaining Research Tasks

The following items require human action and are **blocking** for research claims and publication:

1. **Independent Kannada-speaker validation** — 0/980 rows completed (blocking for normalization rule promotion and research claims)
2. **Natural-Kanglish evaluation** — Collect independently authored Kanglish reviews with independent ground truth
3. **Amazon A permissions** — License verification, label-assignment methodology, construct equivalence assessment
4. **STAR-IL permissions** — License terms and custodian authorization
5. **Reserved GESIS 100 holdout** — Assign separate custodian; keep locked until authorized evaluation
6. **Literature survey** — Collect 15–20 relevant research papers, prepare comparison table, verify research gap
7. **Final scientific evaluation** — IEEE paper preparation

---

## Licensing and Attribution

### Licensing Layers

| Layer | Source | License | URL |
|-------|--------|---------|-----|
| Upstream | Original Soldner et al. dataset (OSF) | CC BY 4.0 | https://osf.io/29euc/ |
| Downstream | GESIS distribution (Hugging Face / GitHub) | MIT | https://huggingface.co/datasets/gesis/human-ai-review-deception |

**Attribution requirement:** All published derivatives must attribute:
1. The original Soldner et al. dataset (CC BY 4.0 upstream)
2. The GESIS distribution (MIT downstream)

**Author correspondence:** Co-author Maximilian Maurer confirms GESIS inherits licensing from the original Soldner et al. dataset. He considers properly documented non-commercial academic use likely permissible but explicitly states he cannot provide a legal guarantee. He requests MIT licensing for published derivatives. This correspondence is not unconditional legal authorization.

See `LICENSING_EVIDENCE_SUMMARY.md`, `DATASET_ATTRIBUTION.md`, and `SOURCE_LICENSE_REGISTER.md` for full details.

---

## Research Limitations

### Model Limitations
- Frozen model trained on 980 GESIS development reviews (AI-converted English smartphone reviews)
- Performance on naturally authored Kanglish is unestablished
- Code mixing, dialect, unusual spelling and missing writer/product links may affect generalization
- No statistically established normalization benefit
- Phase 2–4 development cross-validation reuses the development population (no independent external validation)

### Data Limitations
- All 980 inputs are AI-assisted conversions of English smartphone reviews
- Independent speaker validation: 0/980 rows completed
- Product metadata missing for 880/980 rows
- Corpus is balanced and smartphone-only
- No reserved holdout or independently authored natural-Kanglish result exists

### Application Limitations
- Localhost-only deployment (127.0.0.1)
- No authentication or authorization
- Every input defaults to `insufficient_evidence` status
- Null scores are never rendered as zero
- Cannot substantiate accusations, account actions, or purchase decisions

**Technical completion is distinct from pending scientific validation.** The application is technically complete (all features implemented, all tests passing) but scientific validation (independent speaker validation, natural-Kanglish evaluation, external validation) remains pending.

---

## Repository Structure

```
kanglish-fake-review-detection/
├── README.md                      # This file
├── CONTRIBUTING.md                # Contribution guidelines
├── PROJECT_STATUS.md              # Current project status
├── RESEARCH_ROADMAP.md            # Research roadmap
├── TEAM_TASKS.md                  # Team task assignments
├── FROZEN_MODEL_POLICY.md         # Frozen model restrictions
├── DATA_ACCESS_POLICY.md          # Data access and privacy policy
├── .gitignore                     # Git ignore rules
├── app/                           # GESIS980 Research Application v1.0.0
│   ├── backend/                   # FastAPI backend (no model weights)
│   ├── frontend/                  # Vanilla HTML/CSS/JS frontend
│   ├── tests/                     # Automated test suites
│   ├── screenshots/               # Application screenshots
│   ├── deliverables/              # Phase 7–9 reports
│   ├── start_app.bat              # Windows batch launcher
│   └── start_app.ps1              # PowerShell launcher
├── experiments/                   # Phases 1–6 experimental reports
│   ├── phase1_controlled_v1/
│   ├── phase2_v1/
│   ├── phase3_v1/
│   ├── phase4_v1/
│   └── phase6_v1/
├── release/                       # Release documentation (no ZIP/wheels)
├── artifacts/                     # Historical model artifacts (no weights)
├── docs/                          # Research documentation
│   ├── DATASET_ATTRIBUTION.md
│   ├── LICENSING_EVIDENCE_SUMMARY.md
│   ├── SOURCE_LICENSE_REGISTER.md
│   ├── TRAINING_GATE_STATUS.json
│   ├── MODEL_CARD.md
│   ├── RESEARCH_LIMITATIONS.md
│   └── HUMAN_ACTION_CHECKLIST.md
└── expanded-model/                # Separate directory for expanded-model development (empty)
```

---

## Privacy and Security

This repository contains **no**:
- Reserved GESIS 100 holdout data
- Raw review datasets without sharing clearance
- Private participant information
- Completed private human-validation records
- Original private author correspondence
- Amazon A, Restaurant C, or STAR-IL private data
- Dataset D artifacts
- API keys, tokens, or credentials
- `.env` files
- Virtual environments
- Dependency wheels
- Model caches
- Frozen model weights (`candidate.joblib` is excluded — sharing permissions not established)

All private data remains in the original project workspace and the encrypted backup, outside this repository.

---

**Built for research. Not for production use. Do not use to prove deception or make moderation decisions.**
