# Dataset Attribution — GESIS-980 Research Application

**Dataset:** GESIS human-ai-review-deception (980 Kanglish development reviews)
**Model:** gesis980-charlr-1.0.0 (frozen Character TF-IDF + Logistic Regression)
**Application:** GESIS980_Research_Application_v1.0.0

## Attribution Chain

The GESIS-980 development dataset has two licensing layers requiring separate attribution:

### Upstream layer — Original Soldner et al. dataset

| Field | Value |
|-------|-------|
| Source | OSF dataset: https://osf.io/29euc/ |
| License | CC BY 4.0 |
| Paper | https://doi.org/10.1371/journal.pone.0277869 |
| Authors | Felix Soldner, Bennett Kleinberg, Shane D. Johnson |
| Venue | PLOS ONE 17(12), e0277869 (2022) |
| Requirement | Credit the original authors and identify modifications under CC BY 4.0 |

Attribution text (upstream):
> Soldner, F., Kleinberg, B., & Johnson, S. D. (2022). Confounds and overestimations in fake review detection: Experimentally controlling for product-ownership and data-origin. PLOS ONE, 17(12), e0277869. https://doi.org/10.1371/journal.pone.0277869

### Downstream layer — GESIS distribution

| Field | Value |
|-------|-------|
| Source | Hugging Face: https://huggingface.co/datasets/gesis/human-ai-review-deception |
| Source | GitHub: https://github.com/gesiscss/human-ai-review-deception |
| License | MIT — Copyright (c) 2026 GESIS – Leibniz Institute for the Social Sciences |
| Commit SHA | bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5 |
| Requirement | Retain the applicable GESIS copyright and MIT license notice |

Attribution text (downstream):
> GESIS – Leibniz Institute for the Social Sciences. human-ai-review-deception dataset. MIT License, Copyright (c) 2026. https://huggingface.co/datasets/gesis/human-ai-review-deception

Related paper: Netze, L., Maurer, M., Soldner, F., & Wagner, C. (2026). [Comparing Human and AI Deception in Online Reviews](https://www.korpuslab.uni-hamburg.de/en/konvens2026/57.pdf). KONVENS 2026.

### Derivative works

The local development reviews are AI-assisted English-to-Kanglish conversions. For any approved redistribution, credit the upstream source, identify the changes, and retain the applicable downstream notices. The published dataset licenses are distinct from any license for this project's source code.

## Chain of custody

| Stage | Description | Status |
|-------|-------------|--------|
| Original data collection | Smartphone reviews collected per paper methodology | Complete (per paper) |
| OSF publication | Upstream dataset declared CC BY 4.0 | Complete |
| GESIS HF/GitHub publication | Downstream distribution declared MIT | Complete |
| Local snapshots | Bilingual provenance and frozen model inputs | Private; the Kanglish wording is not identical across versions |
| Model training | Character LR on 980 GESIS reviews | Complete |
| Model freeze | gesis980-charlr-1.0.0 | SHA-256: fd27b7bdd88053b0b5ac9edca30059d7d9b277d5f1e27fee9227110bc47286ac |

The reserved GESIS holdout remains locked and is not part of this development corpus.

## Redistribution and publication

The declarations above are not clearance to upload local datasets, weights, reviewer materials, or draft reports. Keep those items outside GitHub. Public redistribution and publication of research claims remain subject to custodian and guide approval, validation requirements, and the [data access policy](DATA_ACCESS_POLICY.md).
