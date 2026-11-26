# Transliteration ablation report

The frozen GESIS experiment compared the same combined word/character LR setup on original Kanglish, conservative normalization and dual feature branches. Original text means the supplied converted Kanglish with spelling variation retained, not independently collected natural Kanglish.

| Representation | Historical macro F1 | Paired difference from original | 95% group-bootstrap interval |
|---|---:|---:|---|
| Original | 0.6949 | Reference | |
| Normalized | 0.6765 | −0.01839 | [−0.03245, −0.00408] |
| Dual | 0.6867 | −0.00815 | [−0.02031, 0.00211] |
| Original char-only baseline | 0.6826 | Different feature family | |

These historical results do not establish a normalization improvement. The smoke fixtures exercised the encoding branches with deliberately seeded spelling signals and are excluded from that interpretation.

Next, pin the existing normalizer and character TF-IDF hyperparameters before the approved run. Compare original, normalized and dual on identical grouped outer rows, bootstrap paired prediction differences by component, and show label-blind subgroup results for spelling variation and negation. Log token-change rates, English product-identifiers changed, collisions and human-reviewed meaning changes. Add paired English as a diagnostic reference on those same IDs. Independent original Kanglish and a label-blind spelling-variant stress set are needed to assess robustness beyond the conversion pipeline.
