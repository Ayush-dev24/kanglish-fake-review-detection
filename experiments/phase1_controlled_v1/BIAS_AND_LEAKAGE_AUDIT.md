# Bias and leakage audit

The local GESIS set is smartphone-only. The upstream Amazon candidate spans 30 product categories and the restaurant upstream has three restaurant groups. Category is tied to source. Report source/label support and category distributions separately. Even a stronger cross-source score could arise from shared translation style or domain words.

| Diagnostic | Real evidence available | Implication |
|---|---|---|
| GESIS Kanglish length | Fake median 171 characters / 26 tokens, genuine 161.5 / 25 using Unicode alphanumeric tokens. | Compare the grouped length-only model on the same folds. Historical means and results use their own tokenization. |
| GESIS English length | Fake 183.5 / 35; genuine 170.5 / 32 with the same counting method. | Conversion may change lengths differently by source and class. |
| Sentiment | Existing GESIS lexical audit estimated 3.46 vs 3.41 positive and 1.79 vs 2.16 negative tokens per 100 words for genuine vs fake. | This is a fixed lexical proxy, with limited ability to handle negation and code-mixing. No new real sentiment-only result. |
| GESIS source ID and ownership | Existing source ID is label-predictive, and ownership is label-pure where present. Role metadata is absent in 880 reviews. | Keep every metadata identifier, source label, title, rating, ownership field and conversion tag out of model features. |
| Duplicates | No normalized exact English or Kanglish duplicate groups in local GESIS. The local Amazon source candidate has six normalized exact English groups; restaurant upstream has two. | Audit exact, near and cross-source overlaps on the actual merged export before any split. |
| Conversion provenance | ChatGPT recorded for all GESIS conversions. The merge audit has 60 quality flags, uncertain blindness and zero confirmed independent language reviews. | Audit by source/batch and validate meaning, tone and naturalness with independent speakers. |

Group by documented product, writer, pair, session and duplicate links, and quantify missing metadata. Report group-size distribution, component source mixes, threshold sensitivity and evaluation rows removed for source overlap. Author absence limits claims about writer independence. False positives are particularly consequential if translated reviews differ in language or tone by collection provenance.

Hard exclusion applies to the reserved set, Dataset D and STAR-IL. No similarity index, fit, held-out score or label check from this phase uses them. Real combined cross-source leakage, Amazon group provenance and source-specific sentiment results remain unverified.
