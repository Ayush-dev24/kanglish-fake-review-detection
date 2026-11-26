# Final experimental selection

Freeze the existing original-text character TF-IDF logistic regression ensemble from Phase 2 as gesis980-charlr-1.0.0. The choice balances scoring quality, calibration, spelling sensitivity, low CPU cost and an existing reproducible full-development artifact.

| Evaluated configuration | Macro F1 | ROC-AUC | Interpretation |
|---|---:|---:|---|
| Phase 2 character LR | 0.6980 | 0.7763 | Closest evaluated training procedure to the application candidate. Brier 0.1933, ECE 0.0381. |
| Phase 4 character LR A | 0.7000 | 0.7734 | Regularized sigmoid implementation differs from Phase 2. |
| Phase 2 multinomial NB | 0.7000 | 0.7734 | Word and character features. Numerical lead alone provides no selection advantage. |
| MuRIL + character LR D | 0.7010 | 0.7740 | Paired macro-F1 difference from saved Phase 2 character LR +0.0031, 95% interval [−0.0010,+0.0077]. |
| XLM-R + character LR | 0.7000 | 0.7734 | Corresponding difference +0.0020, interval [−0.0019,+0.0063]. |

On the Phase 2 spelling test character LR changed 9/680 decisions, compared with word LR's 24/680. On the distinct Phase 4 stress set, A changed 17/620 and D changed 15/620. Canonicalization changed 16/980 originals. No established normalization or augmentation improvement justifies adding another dependency to inference. MuRIL adds a tokenizer, ~950 MB checkpoint and contextual forward pass. Direct character inference uses sparse local transforms. See latency.json for measured application cost on this machine; no same-device transformer latency comparison was run in Phase 6.

Reviewed the root pilot and Tkinter implementation, veracity_research historical artifact, Phase 2 fitting and prediction code, Phase 3 contextual and Phase 4 normalization implementations and reports, and the Phase 5 candidate selection, validation package and handoff in temp2. The historical full-data combined-feature pipeline and the root 100-row model serve different protocols. The Phase 2 GESIS manifest explicitly selects char_lr; the Phase 4 deliverables are out-of-fold outputs. Reusing the Phase 2 artifact preserves exact learned parameters and avoids another optimization pass.
