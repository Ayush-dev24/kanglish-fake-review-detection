# Licensing Evidence Summary — GESIS-980

**Dataset:** GESIS human-ai-review-deception
**Application:** GESIS980_Research_Application_v1.0.0
**Frozen model:** gesis980-charlr-1.0.0 (SHA-256: fd27b7bdd88053b0b5ac9edca30059d7d9b277d5f1e27fee9227110bc47286ac)

## Evidence Inventory

| Evidence | Source | License declared | URL |
|----------|--------|------------------|-----|
| Upstream OSF dataset | https://osf.io/29euc/ | CC BY 4.0 | https://osf.io/29euc/ |
| Original paper | PLOS ONE | N/A (paper) | https://doi.org/10.1371/journal.pone.0277869 |
| Downstream HF dataset | https://huggingface.co/datasets/gesis/human-ai-review-deception | MIT | https://huggingface.co/datasets/gesis/human-ai-review-deception |
| Downstream GitHub repo | https://github.com/gesiscss/human-ai-review-deception | MIT | https://github.com/gesiscss/human-ai-review-deception |
| HF LICENSE file | https://raw.githubusercontent.com/gesiscss/human-ai-review-deception/main/LICENSE | MIT | GitHub raw LICENSE |
| Author correspondence | Maximilian Maurer (co-author) | N/A (correspondence) | GESIS_AUTHOR_CORRESPONDENCE.md |

## Upstream vs Downstream Distinction

### Upstream (CC BY 4.0 — OSF)

The original Soldner et al. dataset is hosted on OSF and declares CC BY 4.0. This license:
- Requires attribution to original authors
- Permits sharing and adaptation (derivatives)
- Applies to the underlying participant texts

### Downstream (MIT — Hugging Face / GitHub)

The GESIS distribution on Hugging Face and GitHub declares MIT (Copyright 2026 GESIS – Leibniz Institute for the Social Sciences). This license:
- Permits use, copy, modify, merge, publish, distribute, sublicense
- Requires attribution (copyright notice + license)
- Applies to the GESIS distribution as published

### Relationship

Co-author Maximilian Maurer confirms GESIS inherits licensing from the original Soldner et al. dataset. The two layers are complementary: upstream CC BY 4.0 governs the original data, downstream MIT governs the GESIS distribution. Published derivatives must satisfy both: attribute the original authors (CC BY 4.0) and use MIT licensing (per author request).

## Author Correspondence Findings

Correspondent: Maximilian Maurer (co-author)

1. **Licensing inheritance confirmed:** GESIS inherits licensing from the original Soldner et al. dataset.
2. **Non-commercial academic use:** Likely permissible with proper documentation, but no legal guarantee can be provided.
3. **MIT for derivatives:** Requested for published derivatives.
4. **Translation warning:** Automatic and AI-assisted translation may produce unnatural Kanglish and limit real-world applicability claims.

## Status: Not Unconditional Legal Authorization

This evidence summary does not constitute unconditional legal authorization. The author explicitly states he cannot provide a legal guarantee. Custodian certification is still required for:
- Redistribution rights for the exact local snapshot
- Derivative-model obligations
- Exact terms governing underlying participant texts and Kanglish conversions

## Training and Use Status

| Activity | Status | Basis |
|----------|--------|-------|
| Private local academic training | Approved | Downstream MIT; author correspondence (likely permissible, no guarantee) |
| Derivative text processing | Approved | Downstream MIT permits modify/merge |
| Model weight distribution | Approved | Downstream MIT permits sublicense |
| Dataset redistribution | Blocked | Pending custodian certification; attribution required |
| Research claims / publication | Blocked | Independent speaker validation 0/980 pending |
| Amazon A training | Blocked | No explicit license identified |
| Restaurant C training | Blocked | Evaluation-only; no explicit license |
| Reserved GESIS 100 | Locked | Never opened, never used |

## Preserved Artifacts (byte-for-byte)

- GESIS980_Research_Application_v1.0.0 release (`app/` directory) — not modified
- Frozen model `candidate.joblib` — SHA-256: fd27b7bdd88053b0b5ac9edca30059d7d9b277d5f1e27fee9227110bc47286ac
- Reserved GESIS 100 holdout — locked, never accessed

## Related Documents

- SOURCE_LICENSE_REGISTER.md — detailed source register
- TRAINING_GATE_STATUS.json — machine-readable gate decision
- DATASET_USAGE_DECISIONS.md — per-source usage decisions
- MODEL_CARD.md — model card with licensing section
- RESEARCH_LIMITATIONS.md — research limitations including translation warning
- HUMAN_ACTION_CHECKLIST.md — human action items including licensing documentation
- GESIS_AUTHOR_CORRESPONDENCE.md — full author correspondence findings
- DATASET_ATTRIBUTION.md — attribution requirements and chain of custody
