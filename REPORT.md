# Kanglish phone-review pilot evaluation

| Check | Status | Evidence |
|---|---|---|
| Prototype trained | Complete | Fit on 100 reviews after evaluation. The reloaded model produced identical labels and margins on all 100. |
| Evaluated on converted GESIS reviews | Complete | One held-out prediction per row in five grouped folds. All reported metrics reproduced from the saved predictions. |
| Evaluated on independently labelled original Kanglish reviews | Pending | No independent test set was supplied. Real-world performance remains unknown. |

## Source and integrity

The input was kanglish_fake_genuine_pilot_100.csv, SHA-256 `2cc5b0de4243d48e13ace37cf45e0d9dae96353813ec60ee945753ff6e6d769e`. All 100 entries identify their conversion method as ChatGPT English-to-Kanglish rewrite. The English sources are GESIS phone reviews. The supplied rewrites are described as language-reviewed. Independent Kannada-speaker review is pending. Labels describe source review veracity.

UTF-8 BOM-aware parsing found 100 unique source review IDs, 50 truthful/genuine (0), 50 deceptive/fake (1), zero empty cells and no schema or parsing discrepancies. All 50 matched pairs had one row per class and equal ratings. All 50 truthful reviews came from owners and all 50 deceptive reviews from non-owners.

## Split and models

Same normalized brand/model and matched-pair ID transitively linked rows into 20 groups. Separately in English and Kanglish, we compared every pair of normalized texts using character sequence similarity (SequenceMatcher). The candidate threshold was 0.80 and the grouping threshold 0.90. Neither language had a candidate. This check can miss paraphrases. Normalization for grouping uses Unicode NFKC, case folding and punctuation removal.

The five validation folds held 18, 28, 20, 18 and 16 rows. Each contained equal numbers from each class. Every training and validation partition contained both classes. Zero groups and zero matched pairs crossed folds. Combined grouping worked, so the fallback was unnecessary. Participant IDs were unavailable and writer overlap is unknown.

Each fold fit its own lowercase character 3–5-gram TF-IDF vocabulary (10,000-feature cap) and logistic regression (C=1, seed 42, 500-iteration cap). Input spelling was preserved. The length baseline fit a scaler and logistic regression to character and whitespace-delimited word counts on the same training partition. The majority baseline resolved every training-fold tie to genuine. Splits used only group and label balance. Metrics pool all 100 held-out predictions.

| Model | Macro F1 | Fake precision | Fake recall | Genuine false-positive rate |
|---|---:|---:|---:|---:|
| Character n-grams | 0.580 | 0.577 | 0.600 | 0.440 |
| Length only | 0.560 | 0.560 | 0.560 | 0.440 |
| Majority | 0.333 | 0.000 | 0.000 | 0.000 |

Majority fake precision uses zero for the undefined case because it predicted zero fakes.

| Actual class | Predicted genuine | Predicted fake |
|---|---:|---:|
| Genuine | 28 | 22 |
| Fake | 20 | 30 |

## What the held-out mistakes show

The text model gained only 0.020 macro F1 over length alone, inside the pilot's descriptive 0.05 warning margin. Missed fakes had median length 115 characters and 17 words. Correctly flagged fakes had medians of 90 characters and 13.5 words. Among genuine reviews, flagged and correctly accepted texts had similar median lengths (107.5 and 104 characters). The length classifier made the same error on 9 of the 22 false positives and 11 of the 20 missed fakes. Length or writing style may explain part of this pilot result.

| Error | Source ID | Review summary and possible cue |
|---|---:|---|
| Genuine flagged | 1053 | Praises screen, camera and performance, then calls everything perfect. The praise is broad and emphatic. |
| Genuine flagged | 1007 | Calls it the best smartphone the writer has bought and praises the camera and speed. An explicit purchase claim coexists with strong praise. |
| Genuine flagged | 385 | Criticizes camera quality, lack of an SD-card option and price. Specific negative feedback also triggered a flag. |
| Fake missed | 1550 | Describes functions failing and glitching, then explains the bad rating. The account reads like firsthand troubleshooting. |
| Fake missed | 1780 | Describes initial doubts followed by enthusiasm about speed and camera quality. A personal narrative accompanies strong praise. |
| Fake missed | 2033 | Describes on-time delivery, display colors, sound and value. Delivery details imply a purchase. |

Of the 22 genuine reviews flagged, 16 carried four or five stars. Of the 20 fakes missed, 13 carried four or five stars. The examples include errors on both positive and negative wording. Ratings were paired and excluded from model input. These are descriptive observations. They do not establish which phrases caused a prediction. Owner/non-owner collection differences and ChatGPT rewrite style could influence the wording the model learns.

## Runtime checks and scope

Training and prediction ran sequentially on local CPU with numerical-library threads limited to one. A repeat run removed API-key environment variables, hid CUDA devices, pointed Ollama to an unused endpoint, and blocked Python socket connections. The prediction CLI rejected both an empty argument and a space/tab-only argument with exit code 2. A nonblank input returned a label and signed screening margin. The example prediction checks CLI behavior only.

The independent test command must be run against original Kanglish reviews with independently established veracity. Any future performance claim should identify that test population, the sample size, and the measured errors.
