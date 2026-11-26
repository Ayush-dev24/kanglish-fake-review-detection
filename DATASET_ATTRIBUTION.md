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
| Authors | Linus Netze, Maximilian Maurer, Felix Soldner, Claudia Wagner |
| Venue | KONVENS 2026 |
| Requirement | Attribution to original authors; CC BY 4.0 applies to derivatives |

Attribution text (upstream):
> Netze, L., Maurer, M., Soldner, F., & Wagner, C. (2026). Comparing Human and AI Deception in Online Reviews. Proceedings of the 22nd Conference on Natural Language Processing (KONVENS 2026). https://doi.org/10.1371/journal.pone.0277869

### Downstream layer — GESIS distribution

| Field | Value |
|-------|-------|
| Source | Hugging Face: https://huggingface.co/datasets/gesis/human-ai-review-deception |
| Source | GitHub: https://github.com/gesiscss/human-ai-review-deception |
| License | MIT — Copyright (c) 2026 GESIS – Leibniz Institute for the Social Sciences |
| Commit SHA | bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5 |
| Requirement | Attribution to GESIS; MIT applies to derivatives |

Attribution text (downstream):
> GESIS – Leibniz Institute for the Social Sciences. human-ai-review-deception dataset. MIT License, Copyright (c) 2026. https://huggingface.co/datasets/gesis/human-ai-review-deception

### Derivative works

All 980 local development reviews are derivative text processing artifacts (ChatGPT English-to-Kanglish rewrite). Published derivatives must:
- Attribute the original Soldner et al. dataset (CC BY 4.0 upstream)
- Attribute the GESIS distribution (MIT downstream)
- Use MIT licensing for published derivatives (per author request)

## Chain of custody

| Stage | Description | Status |
|-------|-------------|--------|
| Original data collection | Smartphone reviews collected per paper methodology | Complete (per paper) |
| OSF publication | Upstream dataset declared CC BY 4.0 | Complete |
| GESIS HF/GitHub publication | Downstream distribution declared MIT | Complete |
| Local snapshot | 980-row Kanglish conversion (ChatGPT rewrite) | SHA-256: 0D000386EDD376AAAAEFD755FFAACD3BCDB4E926E2F576DD7A50D5D2CA3ACD6F |
| Model training | Character LR on 980 GESIS reviews | Complete |
| Model freeze | gesis980-charlr-1.0.0 | SHA-256: fd27b7bdd88053b0b5ac9edca30059d7d9b277d5f1e27fee9227110bc47286ac |

## Author correspondence

Co-author Maximilian Maurer confirms GESIS inherits licensing from the original Soldner et al. dataset. He considers properly documented non-commercial academic use likely permissible but cannot provide a legal guarantee. He requests MIT licensing for published derivatives. He warns that automatic and AI-assisted translation may produce unnatural Kanglish and limit real-world applicability claims.

This correspondence is not unconditional legal authorization. See GESIS_AUTHOR_CORRESPONDENCE.md.

## What is NOT covered

- Amazon A dataset: no explicit license identified; training blocked
- Restaurant C dataset: no explicit license identified; evaluation-only
- Reserved GESIS 100 holdout: locked, never opened, never used
- Dataset D: excluded per task instructions
- STAR-IL: excluded from training per task instructions

## Redistribution and publication

Public redistribution and research claims/publication remain blocked pending:
- Custodian certification
- Independent speaker validation (0/980 rows completed)
- Completion of all human action checklist items
