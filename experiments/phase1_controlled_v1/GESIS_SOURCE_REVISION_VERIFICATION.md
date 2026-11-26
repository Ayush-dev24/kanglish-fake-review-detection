# GESIS Source Revision Verification — Institutional Review Evidence Package

**Prepared:** 2026-11-26  
**Dataset:** Kanglish fake/genuine review detection (Phase 1B)  
**Gate:** TRAINING_GATE_STATUS.json — GESIS eligibility: BLOCKED  
**Gate decision:** STOPPED_BEFORE_REAL_DATA_TRAINING  
**Gate NOT overridden:** No real-data training permitted until custodian certification

---

## 1. Source Revision Identification

| Field | Verified Value | Evidence Source |
|-------|---------------|-----------------|
| HF Dataset | `gesis/human-ai-review-deception` | HF API: https://huggingface.co/api/datasets/gesis/human-ai-review-deception |
| HF Commit SHA (pinned revision) | `bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5` | HF commit page + HF API `sha` field |
| HF Last Modified | 2026-07-31T09:01:02.000Z | HF API `lastModified` field |
| HF API SHA match | `bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5` | HF API response `sha` field |
| GitHub Repository | https://github.com/gesiscss/human-ai-review-deception | GitHub repo page |
| Upstream file | `reviews_extracted_features.csv` | HF dataset files listing |
| Upstream file size | ~40.6 MB (40,613,957 bytes) | HF API `usedStorage` field |
| Upstream file SHA-256 | NOT COMPUTED | 40.6 MB file exceeds available download limits |
| Upstream file download URL | https://huggingface.co/datasets/gesis/human-ai-review-deception/resolve/main/reviews_extracted_features.csv | HF resolve URL |
| HF gated | false (publicly accessible) | HF API `gated` field |
| HF downloads | 90 | HF API `downloads` field |

**Commit message:** "Update README.md" by mmmaurer (verified), parent: 1f060d3  
**HF tags:** `license:mit`, `region:us`

---

## 2. License Evidence

| Field | Value |
|-------|-------|
| Declared license | MIT |
| License copyright | Copyright (c) 2026 GESIS – Leibniz Institute for the Social Sciences |
| License URL | https://raw.githubusercontent.com/gesiscss/human-ai-review-deception/main/LICENSE |
| License permissions | Use, copy, modify, merge, publish, distribute, sublicense, sell (with attribution) |
| License disclaimer | "AS IS" without warranty; no liability for claims/damages |
| Attribution requirement | Copyright notice and permission notice must be included in all copies |

**Full MIT license text** was retrieved from the GitHub raw LICENSE file and confirms standard MIT terms.

---

## 3. Human-Review Provenance

| Field | Value |
|-------|-------|
| Paper | "Comparing Human and AI Deception in Online Reviews" |
| Venue | KONVENS 2026 (22nd Conference on Natural Language Processing) |
| Status | Accepted for publication (to appear) |
| Authors | Linus Netze, Maximilian Maurer, Felix Soldner, Claudia Wagner |
| Citation | @inproceedings{netze2026human, ...} |
| Affiliation | GESIS – Leibniz Institute for the Social Sciences |
| Dataset content | Human-written AND LLM-generated reviews + classification model results |
| Classification models | NOT provided (~250GB, available upon request) |
| Local dev records source_authorship | human (all 980 rows) |

**GitHub data folder structure:**
- `data/human/`: batch_definitions.csv, review_batch_map.csv, review_data.csv, review_data_preprocessed.csv, review_data_sanitized_phone_models.csv
- `data/generated/`: json_fixes.jsonl, reviews.jsonl
- `data/classification/`: classification results

---

## 4. Local Dev Record Verification (980 records)

| Field | Verified Value |
|-------|---------------|
| Local file | `fake_review_detection/research_package/kanglish_fake_genuine_980.csv` |
| Local SHA-256 | 0D000386EDD376AAAAEFD755FFAACD3BCDB4E926E2F576DD7A50D5D2CA3ACD6F |
| Total rows | 980 |
| source_review_id range | 249–2080 |
| All source_review_ids unique | Yes |
| source_veracity distribution | truthful: 490, deceptive: 490 |
| label distribution | 0: 490, 1: 490 |
| Label↔veracity mismatches | 0 |
| All source_authorship | human |
| Conversion method | ChatGPT English-to-Kanglish rewrite |
| Conversion status | All variants pending_speaker_validation |
| Independent speaker validation | 0/980 rows completed |
| Blank metadata (880 rows) | phone_model, brand, review_rating, source_ownership, matched_pair_id |
| Complete metadata (100 rows) | All fields populated |
| All metadata excluded from model input | Yes |

---

## 5. Upstream Row Matching Status

**Status: INCOMPLETE**

The 980 local dev records have NOT been matched row-by-row against the upstream `reviews_extracted_features.csv` because:

- The upstream file is 40.6 MB, exceeding available download tool size limits (5 MB)
- Manual download is required for row-by-row verification

**Matching fields to verify:**
- `source_review_id` ↔ `review_id`
- `english_review` ↔ `review`
- `source_veracity` ↔ `veracity_label`

**Manual download URL:**
https://huggingface.co/datasets/gesis/human-ai-review-deception/resolve/main/reviews_extracted_features.csv

---

## 6. Explicit Upstream Restrictions

### Local Academic Training

**No explicit restrictions identified.** The MIT license permits:
- Use (including local academic training)
- Copy, modify, merge
- No restrictions on derivative text processing found in README, LICENSE, or dataset card

### Derivative Text Processing

**No explicit restrictions identified.** The MIT license permits derivative works. The Kanglish conversion (ChatGPT English-to-Kanglish rewrite) is a derivative text processing artifact.

### Public Redistribution

**MIT permits redistribution with attribution.** The copyright notice and permission notice must be included in all copies or substantial portions.

---

## 7. Permission Separation

| Permission Type | MIT Status | Institutional Decision Required |
|-----------------|-----------|-------------------------------|
| Local academic training | Permitted by MIT | YES — custodian certification for activity-specific determination |
| Derivative text processing | Permitted by MIT | YES — custodian certification for conversion derivative rights |
| Public redistribution | Permitted by MIT (with attribution) | YES — custodian certification for redistribution rights |

**Local training permission and public redistribution permission are separate decisions.** MIT permits both, but institutional review must make activity-specific determinations for each.

---

## 8. Evidence Required for TRAINING_GATE_STATUS.json

The following evidence has been compiled for institutional review:

1. ✅ Exact upstream revision identified: `bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5`
2. ✅ License evidence: MIT (Copyright 2026 GESIS – Leibniz Institute for the Social Sciences)
3. ✅ Human-review provenance: KONVENS 2026 paper, all 980 dev records source_authorship=human
4. ✅ Local dev record verification: 0 label/veracity mismatches, 980 unique source_review_ids
5. ✅ Upstream file location and download URL identified
6. ❌ Row-by-row upstream matching: INCOMPLETE (manual download of 40.6 MB file required)
7. ❌ Custodian certification: PENDING (activity-specific rights determination not obtained)
8. ❌ Independent speaker validation: 0/980 rows completed

---

## 9. Manual Download Links (if network access fails)

| File | URL |
|------|-----|
| Upstream `reviews_extracted_features.csv` | https://huggingface.co/datasets/gesis/human-ai-review-deception/resolve/main/reviews_extracted_features.csv |
| HF dataset page | https://huggingface.co/datasets/gesis/human-ai-review-deception |
| HF commit page | https://huggingface.co/datasets/gesis/human-ai-review-deception/commit/bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5 |
| GitHub repository | https://github.com/gesiscss/human-ai-review-deception |
| GitHub LICENSE | https://raw.githubusercontent.com/gesiscss/human-ai-review-deception/main/LICENSE |
| HF README | https://huggingface.co/datasets/gesis/human-ai-review-deception/raw/main/README.md |

---

## 10. Gate Status

**GESIS eligibility: BLOCKED**  
**Overall gate: STOPPED_BEFORE_REAL_DATA_TRAINING**  
**Real-data training permitted: false**  
**Gate NOT overridden**

No real-data training (including GESIS-only baseline experiments) is permitted until:
1. Custodian certifies exact upstream revision and source hash
2. Activity-specific determination for local fitting, translation derivatives, retention, and publication
3. Redistribution rights verification for derived models and artifacts
4. Row-by-row matching of 980 dev records against upstream `reviews_extracted_features.csv` is completed
5. Independent Kannada-speaker validation is completed (0/980 rows)

Existing frozen model and all prior results are preserved unchanged at `fake_review_detection/veracity_research/artifacts/`.
