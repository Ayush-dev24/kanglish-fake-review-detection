# GESIS shortcut diagnostics

| model | accuracy | macro_f1 | roc_auc | fp | fn |
|---|---|---|---|---|---|
| dummy | 0.5000 | 0.3333 | 0.5000 | 490 | 0 |
| length_only | 0.4602 | 0.4601 | 0.4573 | 271 | 258 |
| sentiment_only | 0.5327 | 0.4392 | 0.5244 | 29 | 429 |
| char_lr | 0.6980 | 0.6980 | 0.7763 | 147 | 149 |

Sentiment uses a limited lexicon. Product, rating, ownership and pair metadata are missing for 880/980 reviews. Writer generalization remains unverified.
