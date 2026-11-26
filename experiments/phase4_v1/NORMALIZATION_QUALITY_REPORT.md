# Linguistic quality on the development inputs

| Check | Result |
|---|---:|
| Reviews modified | 16/980 (1.63%) |
| Tokens modified among dictionary-tagged Kannada | 18/4,214 (0.43%) |
| Tokens modified among protected English vocabulary | 0/3,465 |
| Explicit ambiguous-list tokens | 214/29,849 (0.72%) |
| Unclassified tokens | 21,258/29,849 (71.22%) |
| Distinct case-folded token types | 3,180 original, 3,179 normalized |
| Reviews changing on a second pass | 0/980 |
| Recorded negation, number/unit and protected vocabulary preservation failures | 0/980 for each check |
| Known brand/model mention checks | 7 present field/review combinations, zero failures |

Changed tokens comprised 13 aagutte→agutte, four aagide→agide and one maadbeku→madbeku. Five additional candidates lacked sufficient context. The traces retain the original token and offset. A lexicon tag is a heuristic; the English and Kannada rates are conditional on recognition. Limited lexical coverage leaves potential missed variants. Long-vowel shortening may remove a meaningful distinction even when all mechanical checks pass.

Semantic preservation, sentiment preservation, over-normalization and under-normalization rates await independent judgments. The blank reviewer fields in HUMAN_NORMALIZATION_VALIDATION.csv are intentional. Include every changed example, a sample of retained and unclassified tokens and the held-out perturbations in independent review. The supplied review sheet is a starting sample; NORMALIZATION_CHANGE_LOG.csv gives every edit. Estimate false edits among changed tokens and missed necessary edits among sampled retained tokens, with separate denominators.
