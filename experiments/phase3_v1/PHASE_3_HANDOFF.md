# Phase 3 handoff

The five outdated Phase 2 reports now use audited GESIS out-of-fold predictions. Corrected copies are in phase2_reports. The highest observed fixed-cell accuracy was NB at 70.00%. The independently nested model-selection procedure reached 69.90%.

All five MiniLM configurations ran on the approved 980 development reviews using the original partition SHA-256 recorded in minilm/manifest.json. The English MiniLM comparator was available locally. The original, normalized and dual contextual configurations reached macro F1 0.6541. Importantly, the canonicalizer changed zero of the 980 original texts. This dataset offers no original-input contrast for estimating a contextual benefit from those normalization rules. Canonicalizing both sides left 109 text-level differences after the spelling perturbation. The tokenization and classifier can absorb changes that leave the predicted class stable. Normalized MiniLM had 0/680 flips, original had 21, augmented had 20, dual had 8, and character hybrid had 26. Keep the surface forms and compare additional independently validated variants before expanding the normalizer.

Character–MiniLM fusion achieved macro F1 0.6939. The paired difference against character LR was −0.0041, 95% group-bootstrap interval [−0.0272, +0.0189]. At the prespecified 0.80 threshold, the hybrid accepted 13.57% of reviews with 93.98% selective accuracy. Character LR accepted 17.96% with 91.48%. These different accepted subsets do not establish superiority at matched coverage.

MuRIL (google/muril-base-cased, Apache-2.0, 950.2 MB PyTorch weights) and XLM-R (xlm-roberta-base, MIT, 1.11 GB safetensors) checkpoints were downloaded locally to checkpoints/. Both load cleanly with local_files_only=True on torch 2.11.0+cpu / transformers 5.5.4. All ten multilingual configurations executed on CPU with batch 12, 128 tokens, attention-mask mean pooling then L2 normalization, using the exact Phase 2 partitions and nested group-aware protocol.

MuRIL results (980 reviews, 5 outer folds × 3 inner folds):
- muril_original: accuracy 0.6408, macro F1 0.6399, ROC-AUC 0.6785
- muril_normalized: identical to original (canonicalizer changed zero texts)
- muril_dual: identical to original
- muril_char_hybrid: accuracy 0.7010, macro F1 0.7010, ROC-AUC 0.7740 — best MuRIL cell
- muril_augmented: accuracy 0.6316, macro F1 0.6309

XLM-R results (980 reviews, 5 outer folds × 3 inner folds):
- xlmr_original: accuracy 0.5786, macro F1 0.5777, ROC-AUC 0.5982
- xlmr_normalized: identical to original (canonicalizer changed zero texts)
- xlmr_dual: identical to original
- xlmr_char_hybrid: accuracy 0.7000, macro F1 0.7000, ROC-AUC 0.7734 — best XLM-R cell
- xlmr_augmented: accuracy 0.5776, macro F1 0.5768

Key findings:
1. The canonicalizer changed zero of the 980 original texts for both MuRIL and XLM-R, confirming insufficient normalization rules for Kanglish text — normalization provides no original-input contrast.
2. Character–contextual fusion (char_hybrid) is the strongest approach for both encoders, outperforming raw contextual embeddings by ~0.06–0.12 macro F1.
3. MuRIL char_hybrid (macro F1 0.7010) and XLM-R char_hybrid (macro F1 0.7000) are comparable to character LR (macro F1 0.6980) with paired differences within the bootstrap interval including zero — no statistically established superiority.
4. Spelling augmentation (training-fold perturbation with weight 0.5) did not improve either encoder.
5. Neither encoder's raw frozen embeddings alone capture the Kanglish deception signal effectively without character-level features.

The CPU run took ~1,197 seconds combined (MuRIL 603s + XLM-R 593s) with peak process working set 1,030 MiB (MuRIL) and 1,167 MiB (XLM-R). Six automated tests passed. No Amazon A, Restaurant C, D, STAR-IL or reserved GESIS records entered any training partition. Reserved GESIS 100 holdout remained locked and untouched.

The package is the experiments/phase3_v1 directory for use within the existing project. Its code uses the existing Phase 2 approved loader, text transformations, metrics and partition files. Included predictions contain development IDs and derived scores only. Retain this as a private research artifact.
