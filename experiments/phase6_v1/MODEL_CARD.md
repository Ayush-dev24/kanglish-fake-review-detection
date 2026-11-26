# GESIS-980 application candidate

Version gesis980-charlr-1.0.0 screens source-designated review veracity in translated Romanized Kannada-English smartphone reviews. The model combines three original character 3–5-gram TF-IDF and LR pipelines with grouped sigmoid calibration. Label 1 means fake and label 0 means genuine under GESIS source definitions. The numerical outputs are complementary research diagnostics. Independent decision validity remains pending. Operational status is insufficient_evidence for every input.

The full-development freeze uses C=0.25, liblinear, 500 iterations and seed 42. The vectorizers lowercase internally, keep punctuation and use sublinear TF, L2 normalization and up to 10,000 features per branch. Pass the original review directly. There is no linguistic rewrite before prediction.

Phase 2 out-of-fold character LR obtained macro F1 0.6980, ROC-AUC 0.7763 and average precision 0.7652. At confidence ≥0.80, 176/980 met the diagnostic threshold and 161/176 agreed with source labels. The API's stricter input eligibility rules were not evaluated in those coverage counts. See metrics.json, RESEARCH_LIMITATIONS.md and INFERENCE_CONTRACT.md.

## Licensing and Attribution

The GESIS-980 development dataset derives from two licensing layers:

- **Upstream (OSF, osf.io/29euc/):** CC BY 4.0 — the original Soldner et al. dataset (paper: https://doi.org/10.1371/journal.pone.0277869). Requires attribution to the original authors.
- **Downstream (Hugging Face, gesis/human-ai-review-deception; GitHub, gesiscss/human-ai-review-deception):** MIT — Copyright (c) 2026 GESIS – Leibniz Institute for the Social Sciences. Permits use, copy, modify, merge, publish, distribute, sublicense with attribution.

Co-author Maximilian Maurer confirms GESIS inherits licensing from the original Soldner et al. dataset. He considers properly documented non-commercial academic use likely permissible but explicitly states he cannot provide a legal guarantee. He requests MIT licensing for published derivatives. This correspondence is not unconditional legal authorization. See GESIS_AUTHOR_CORRESPONDENCE.md for full findings.

Attribution requirement: All published derivatives must attribute the original Soldner et al. dataset (CC BY 4.0 upstream) and the GESIS distribution (MIT downstream), per author request.

## Limitations

All 980 Kanglish inputs are AI-assisted conversions of English smartphone reviews. Co-author Maximilian Maurer warns that automatic and AI-assisted translation may produce unnatural Kanglish and limit real-world applicability claims. Independent speaker validation remains pending. Performance on naturally authored Kanglish and the reliability of individual diagnostic scores in other populations remain unestablished. Code mixing, dialect, unusual spelling and missing writer/product links may affect generalization. Phase 2–4 development cross-validation reuses this development population and provides no independent external validation. Normalization benefits remain unestablished. The reserved GESIS 100 remains locked.

