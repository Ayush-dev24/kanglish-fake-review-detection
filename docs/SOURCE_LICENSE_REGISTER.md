# Source License Register — Phase 1B

## GESIS — human-ai-review-deception

| Field | Value |
|-------|-------|
| Upstream URL | https://huggingface.co/datasets/gesis/human-ai-review-deception |
| Declared license on dataset card | MIT (downstream GESIS distribution) |
| Original paper DOI | https://doi.org/10.1371/journal.pone.0277869 |
| Original OSF dataset | https://osf.io/29euc/ — declares CC BY 4.0 (upstream Soldner et al. dataset) |
| GitHub repository | https://github.com/gesiscss/human-ai-review-deception |
| License file | https://raw.githubusercontent.com/gesiscss/human-ai-review-deception/main/LICENSE |
| License text | MIT License, Copyright (c) 2026 GESIS – Leibniz Institute for the Social Sciences |
| HF commit SHA (pinned revision) | bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5 |
| HF last modified | 2026-07-31T09:01:02.000Z |
| HF API SHA | bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5 |
| HF gated | false (publicly accessible) |
| HF downloads | 90 |
| Local file | `fake_review_detection/research_package/kanglish_fake_genuine_980.csv` |
| Local SHA-256 | 0D000386EDD376AAAAEFD755FFAACD3BCDB4E926E2F576DD7A50D5D2CA3ACD6F |
| Upstream file | `reviews_extracted_features.csv` (~40.6 MB) |
| Upstream file SHA-256 | NOT COMPUTED — 40.6 MB file not downloaded; manual download required |
| Upstream file download URL | https://huggingface.co/datasets/gesis/human-ai-review-deception/resolve/main/reviews_extracted_features.csv |
| Source snapshot | `reviews_extracted_features.csv` upload (citation in catalog) |
| Conversion method | ChatGPT English-to-Kanglish rewrite (all 980 rows) |
| Label column mapping | source_veracity: truthful→0, deceptive→1 |
| Upstream schema | review_id, strategy, source, label, veracity_label, review, scores, predictions, + linguistic features (elfen) |
| Local→upstream matching fields | source_review_id ↔ review_id; english_review ↔ review; source_veracity ↔ veracity_label |
| Row matching status | INCOMPLETE — 40.6 MB upstream file exceeds available download limits; manual download required for row-by-row verification of 980 dev records |
| Rights status | **PARTIALLY RESOLVED (NOT UNCONDITIONAL)** — Downstream GESIS distribution declares MIT; upstream OSF dataset declares CC BY 4.0. Co-author Maximilian Maurer confirms GESIS inherits licensing from the original Soldner et al. dataset. He considers properly documented non-commercial academic use likely permissible but explicitly states he cannot provide a legal guarantee. He requests MIT licensing for published derivatives. No unconditional legal authorization has been granted. Custodian certification still required for redistribution rights, derivative-model obligations, and exact local snapshot governance. |
| Training eligibility | LOCAL_TRAINING_APPROVED for private local academic training only (see TRAINING_GATE_STATUS.json). Redistribution and publication remain blocked pending custodian certification and independent speaker validation. |
| Independent speaker validation | 0/980 rows completed (all conversion_status variants end in `pending_speaker_validation`) |
| Blank metadata | 880/980 rows blank phone_model, brand, review_rating, source_ownership, matched_pair_id (100 rows complete); all metadata excluded from model input |
| Human-review provenance | Paper: "Comparing Human and AI Deception in Online Reviews" (KONVENS 2026) by Linus Netze, Maximilian Maurer, Felix Soldner, Claudia Wagner. Dataset contains human-written AND LLM-generated reviews. All 980 local dev records have source_authorship=human. Classification models NOT provided (~250GB, available upon request). |
| Author correspondence | GESIS_AUTHOR_CORRESPONDENCE.md — records findings from Maximilian Maurer including licensing inheritance, non-commercial academic use assessment (no legal guarantee), MIT licensing request for published derivatives, and warning about AI-assisted translation producing unnatural Kanglish. |
| Explicit upstream restrictions on local academic training | NONE identified in downstream MIT declaration. Upstream CC BY 4.0 (OSF) requires attribution. Author correspondence: non-commercial academic use likely permissible but not legally guaranteed. |
| Explicit upstream restrictions on derivative text processing | NONE identified in downstream MIT declaration. Upstream CC BY 4.0 permits derivative works with attribution. The Kanglish conversion (ChatGPT English-to-Kanglish rewrite) is a derivative text processing artifact. Author warns automatic/AI-assisted translation may produce unnatural Kanglish and limit real-world applicability claims. |

## Amazon A — Deception Detection on Amazon reviews

| Field | Value |
|-------|-------|
| Upstream URL | https://github.com/aayush210789/Deception-Detection-on-Amazon-reviews-dataset |
| Declared license | NONE identified in the examined repository |
| Local upstream audit file | `restore/amazon_A_2000.csv` |
| Local upstream SHA-256 | 4E6471AB78D9C011C1686D0AF17AB340D8A0B1B6188E4AC3C1F5CB69E9CC83B0 |
| Local conversion output | `restore/kanglish_A_complete/amazon_new_1780.csv` |
| Local conversion output SHA-256 | 98C3A96E9D88F6A202983809294D6C3FCCD78814BFD97C36013D3F454FBD7152 |
| Upstream row count | 21,000 |
| Local conversion row count | 1,780 |
| Label mapping | __label1__→1 (fake), __label2__→0 (genuine) — verified 0/2000 mismatches against provenance crosswalk |
| Original label-assignment methodology | Requires confirmation — secondary literature attributes assignment to Amazon's customer team; row-level evidence missing from reviewed release |
| Provenance crosswalk | `restore/AC_private_custodian_package/source_provenance_private.csv` — 2,000 Amazon A rows with old_id→review_id mapping, original_label, original_english, product metadata; all rights_status=unverified, label_evidence="repository label; annotation unknown" |
| Rights status | **UNRESOLVED** — no explicit license; exact mirror usage rights and derivative permissions not verified |
| Training eligibility | BLOCKED pending license verification and label-methodology confirmation |

## Restaurant C — FakeReviews-RestaurantDataset

| Field | Value |
|-------|-------|
| Upstream URL | https://github.com/asiamina/FakeReviews-RestaurantDataset |
| Declared license | NONE identified in the examined repository listing |
| Local file | `restore/AC_private_custodian_package/source_provenance_private.csv` (combined A/C provenance) |
| Original corpus size | 108 reviews (verified against combined CSV and provenance) |
| Local row count | 108 |
| Label mapping | Real=0→1 (fake), Real=1→0 (genuine) — verified against provenance |
| Fabricated-review authors | Four identified contributors |
| Restaurant groups | Rose (40), Gloria (38), Jasmin (32) |
| Reviewer distribution | Reviewer 0: 55 (all fake), Reviewer 1: 12, Reviewer 2: 20, Reviewer 3: 12, Reviewer 4: 11 |
| Provenance fields | conversion_status=legacy_not_certified_blind, rights_status=unverified, label_evidence="fabricated by known contributors vs online reviews; actual truth not verified" |
| Rights status | **UNRESOLVED** — no explicit license; paper's license and public URL do not establish exact subset permissions |
| Training eligibility | EXPLORATORY EVALUATION ONLY — no training, hyperparameter, normalization, calibration, or threshold role |

## Dataset D — Excluded

| Field | Value |
|-------|-------|
| Status | EXCLUDED per task instructions |
| Location | `hug/D_out/`, `hug/D_out2/`, `hug/D_out3/`, `hug/D_out4/`, `hug/temp/` |
| Reason | Task instruction: exclude Dataset D from every intake, similarity pass, fit, and evaluation |

## STAR-IL — Excluded

| Field | Value |
|-------|-------|
| Status | EXCLUDED per task instructions |
| Location | `star_il/` |
| Reason | Task instruction: keep STAR-IL discussion independent of classifier training |

## Reserved GESIS 100 holdout — Locked

| Field | Value |
|-------|-------|
| Local IDs file | `fake_review_detection/research_package/kanglish_reserved_holdout_100_ids.csv` |
| Local IDs SHA-256 | FD07F65E4AD50F2485941EE27F2C83A81FECE3F78F39B7BD2DBA07624D3A2ED7 |
| Local source-body file | `fake_review_detection/research_package/kanglish_reserved_holdout_100_source.csv` |
| Local source-body SHA-256 | 7AD9917A3A486E5586C9B4E4FEC50BDF37AF9D9DA12E6967337C55C50288CE59 |
| Source-body access during Phase 1B | NOT OPENED, NOT HASHED |
| Status | Locked — separate custodian required for label-blind conversion |
| Development/reserved overlap | 0 (verified: no source_review_id overlap) |

## Combined export kanglish_combined_3088.csv

| Field | Value |
|-------|-------|
| Local location | `restore/kanglish_combined_3088.csv` |
| Status | FOUND and VERIFIED |
| SHA-256 | 63F7804C18E1032CD6257D184983A7154391B863AA717135C606558C99AFC45D (matches MERGED_HASH in audit_inputs.py) |
| Total rows | 3,088 (gesis: 980, amazon_deception: 2,000, indian_restaurant: 108) |
| Columns | review_id, kanglish_review, label, english_review, source_dataset, category, group_id |
| Missing English reviews | 0 |
| Missing group_ids | 0 |
| Provenance cross-reference | All 2,108 Amazon A + Restaurant C review_ids present in `restore/AC_private_custodian_package/source_provenance_private.csv`; 0 label mismatches |
