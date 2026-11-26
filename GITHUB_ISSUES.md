# GitHub Issues — Kanglish Fake-Review Detection

The following issues should be created in the repository for team tracking:

## Issue 1: Complete both 50-review human-validation packages
**Type:** task  
**Priority:** high  
**Description:** Complete the two 50-review human-validation packages with native Kannada speaker reviewers. All reviewer judgment fields must be completed manually — no auto-population.  
**Blocking:** Normalization rule promotion, research claims/publication

## Issue 2: Collect naturally authored Kanglish reviews
**Type:** task  
**Priority:** high  
**Description:** Collect independently authored Kanglish reviews (not GESIS conversions) across multiple Amazon product categories and Indian restaurants.  
**Blocking:** Natural-Kanglish evaluation Track 1 and Track 2

## Issue 3: Validate linguistic normalization rules
**Type:** task  
**Priority:** high  
**Description:** Native Kannada speakers review normalization edits, dictionary rules, ambiguous tokens, unclassified tokens, and protected tokens. Record context-dependent judgments.  
**Blocking:** KANGLISH_NORMALIZATION_RULES.json revision

## Issue 4: Collect 15–20 relevant research papers
**Type:** task  
**Priority:** medium  
**Description:** Collect research papers on fake review detection, code-mixed text, transliteration, and Kannada NLP.  
**Blocking:** Literature survey

## Issue 5: Conduct literature survey and prepare comparison table
**Type:** task  
**Priority:** medium  
**Description:** Review collected papers, prepare comparison table, and document findings.  
**Blocking:** Research gap verification

## Issue 6: Verify the research gap
**Type:** task  
**Priority:** medium  
**Description:** Verify and document the research gap based on literature survey results.  
**Blocking:** Final scientific evaluation planning

## Issue 7: Resolve Amazon A permissions
**Type:** task  
**Priority:** high  
**Description:** Obtain custodian certification of Amazon A license terms, document original label-assignment methodology, and assess construct equivalence vs GESIS veracity.  
**Blocking:** Expanded model development with Amazon A data

## Issue 8: Resolve STAR-IL permissions
**Type:** task  
**Priority:** high  
**Description:** Obtain STAR-IL license terms and custodian authorization for activity-specific use. Verify isolation from training/evaluation code paths.  
**Blocking:** STAR-IL integration

## Issue 9: Develop independent expanded model (after authorization)
**Type:** epic  
**Priority:** high  
**Description:** Develop expanded model on `research/expanded-model` branch after all permissions are resolved. Do not merge with GESIS-980.  
**Blocking:** All permissions (Amazon A, STAR-IL, GESIS 100 custodian)

## Issue 10: Prepare final scientific evaluation
**Type:** task  
**Priority:** high  
**Description:** Prepare final scientific evaluation report after all validation items are complete.  
**Blocking:** IEEE paper preparation

## Issue 11: IEEE paper preparation
**Type:** task  
**Priority:** high  
**Description:** Prepare IEEE paper for submission based on final scientific evaluation.  
**Blocking:** All previous issues
