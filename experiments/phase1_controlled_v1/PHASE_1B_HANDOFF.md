# Phase 1B Handoff — Dataset Readiness and Training Gate Verification

## Scope

Phase 1B verified dataset readiness, source rights, label compatibility, and leakage controls for the Kanglish fake/genuine review detection research. No real-data training was performed because GESIS usage rights remain unresolved.

## Files located

| File | Path | Rows | SHA-256 |
|------|------|------|---------|
| GESIS development | `fake_review_detection/research_package/kanglish_fake_genuine_980.csv` | 980 | `0D000386EDD376AAAAEFD755FFAACD3BCDB4E926E2F576DD7A50D5D2CA3ACD6F` |
| GESIS upstream revision | HF commit `bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5` (2026-07-31) | N/A | Upstream file `reviews_extracted_features.csv` (~40.6 MB, SHA-256 not computed) |
| GESIS upstream URL | https://huggingface.co/datasets/gesis/human-ai-review-deception | N/A | MIT license |
| Amazon A upstream audit | `restore/amazon_A_2000.csv` | 2,000 | `4E6471AB78D9C011C1686D0AF17AB340D8A0B1B6188E4AC3C1F5CB69E9CC83B0` |
| Amazon A conversion output | `restore/kanglish_A_complete/amazon_new_1780.csv` | 1,780 | `98C3A96E9D88F6A202983809294D6C3FCCD78814BFD97C36013D3F454FBD7152` |
| Restaurant C provenance | `restore/AC_private_custodian_package/source_provenance_private.csv` | 108 | (in combined provenance file) |
| Combined dataset | `restore/kanglish_combined_3088.csv` | 3,088 | `63F7804C18E1032CD6257D184983A7154391B863AA717135C606558C99AFC45D` (VERIFIED against audit_inputs.py MERGED_HASH) |
| Reserved GESIS 100 IDs | `fake_review_detection/research_package/kanglish_reserved_holdout_100_ids.csv` | 100 | `FD07F65E4AD50F2485941EE27F2C83A81FECE3F78F39B7BD2DBA07624D3A2ED7` |
| Reserved GESIS 100 source body | `fake_review_detection/research_package/kanglish_reserved_holdout_100_source.csv` | 100 | `7AD9917A3A486E5586C9B4E4FEC50BDF37AF9D9DA12E6967337C55C50288CE59` |

## Provenance packages (restored)

| Package | Path | Contents |
|---------|------|----------|
| Amazon A custodian | `restore/kanglish_A_custodian_PRIVATE/` | `source_provenance_PRIVATE.csv` (old_id→review_id crosswalk), `speaker_key_PRIVATE.csv` (50 validation IDs) |
| A/C custodian package | `restore/AC_private_custodian_package/` | `source_provenance_private.csv` (combined A/C provenance, 2,108 rows), `pending_label_key_PRIVATE.csv` (1,820 pending labels), `correction_log.csv`, `near_duplicate_candidates.csv` (0 candidates), `source_ambiguities.csv` (21 items), `speaker_sample_key_PRIVATE.csv` (50 validation IDs) |
| Amazon A complete | `restore/kanglish_A_complete/` | `audit_summary.json`, `amazon_new_1780.csv`, `speaker_validation_50.csv`, `targeted_corrections.csv` (4 corrections), `automated_quality_flags.csv` (60 flag rows) |

## GESIS source revision verification

| Field | Value |
|-------|-------|
| HF Dataset | gesis/human-ai-review-deception |
| HF Commit SHA | bd37e9021b0126cb4429131ec4a6dc2adbe9a7f5 |
| HF Last Modified | 2026-07-31T09:01:02.000Z |
| GitHub Repo | https://github.com/gesiscss/human-ai-review-deception |
| License | MIT (Copyright 2026 GESIS – Leibniz Institute for the Social Sciences) |
| Upstream file | reviews_extracted_features.csv (~40.6 MB) |
| Upstream file SHA-256 | NOT COMPUTED — 40.6 MB file not downloaded; manual download required |
| Local file SHA-256 | 0D000386EDD376AAAAEFD755FFAACD3BCDB4E926E2F576DD7A50D5D2CA3ACD6F |
| 980 dev record verification | 0 label/veracity mismatches; source_review_ids 249-2080, all unique |
| Upstream row matching | INCOMPLETE — manual download of 40.6 MB file required |
| Explicit restrictions on local academic training | NONE identified (MIT license) |
| Explicit restrictions on derivative text processing | NONE identified (MIT license) |

## Verification results

### GESIS 980 development corpus

- Label vs source_veracity agreement: 100% (0 mismatches)
- Label mapping: truthful→0, deceptive→1
- All source reviews human-authored; all Kanglish views are ChatGPT English-to-Kanglish rewrites
- 980 unique source_review_ids; 980 unique row_ids
- Metadata blank for 880 rows (phone_model, brand, review_rating, source_ownership, matched_pair_id); all metadata excluded from model input
- Independent speaker validation: 0/980 rows completed
- Conversion status: all variants pending_speaker_validation

### Duplicate, near-duplicate and group leakage

- Exact normalized Kanglish duplicate groups: 0
- Conflicting exact duplicate groups: 0
- Near-duplicate candidates at cosine >= 0.85: 0
- Leakage groups: 930 (50 pairs + 880 singletons)
- Largest group size: 2
- Development/reserved source-ID overlap: 0
- Frozen-pilot/source-ID overlap: 100 (pilot fully contained, not independent evidence)

### Amazon A

- 2,000-row audit subset verified against provenance crosswalk: 0/2,000 label mismatches
- 1,000 fake (label=1), 1,000 genuine (label=0)
- All provenance rights_status=unverified, label_evidence="repository label; annotation unknown"
- Original label-assignment methodology unconfirmed

### Restaurant C

- 108 rows verified against provenance: 0 label mismatches
- 55 fake (label=1), 53 genuine (label=0)
- Label inversion: Real=0→1, Real=1→0
- Reviewer 0 authored all 55 fake reviews (writer confound)
- Three restaurants: Rose (40), Gloria (38), Jasmin (32)
- All provenance rights_status=unverified

### Combined dataset (3,088 records)

- All 3,088 records verified: non-empty kanglish_review, label, english_review, source_dataset, category, group_id
- 0 missing English reviews, 0 missing group_ids
- All 2,108 Amazon A + Restaurant C review_ids cross-reference to provenance
- SHA-256 verified against MERGED_HASH in audit_inputs.py

## Training gate decision

**REAL-DATA TRAINING: STOPPED.**

GESIS usage rights are unresolved. The MIT declaration on the Hugging Face dataset card does not establish redistribution rights for the exact local snapshot, conversion derivative rights, attribution requirements, or downstream model/artifact obligations. The original GESIS dataset custodian must certify:
1. The exact upstream revision and source hash
2. Activity-specific determination for local fitting, translation derivatives, retention, and publication
3. Redistribution rights for derived models and artifacts

Amazon A and Restaurant C are independently blocked (no explicit license, label methodology unconfirmed). GESIS is not dependent on Amazon A clearance.

## Existing results preserved

All veracity_research artifacts are unchanged, including:
- Frozen model SHA-256: `FA0B510488B652563D643B7365CD80D7F232E769AD14A4590D8FE85A0B337516`
- Historical baseline: accuracy 0.694898, macro F1 0.694882
- Nested selection: accuracy 0.687755, macro F1 0.687734, ROC-AUC 0.770287
- Transliteration ablation: no improvement supported (normalized −0.01839, dual −0.00815 macro F1)

## Generated files

| File | Purpose |
|------|---------|
| `DATASET_READINESS_FINAL.md` | Dataset readiness summary and verification findings |
| `SOURCE_LICENSE_REGISTER.md` | Source revisions, SHA-256 hashes, license evidence, provenance |
| `LABEL_VERIFICATION_REPORT.md` | Label mapping verification for GESIS, Amazon A, Restaurant C |
| `DEVELOPMENT_LEAKAGE_AUDIT.json` | Machine-readable leakage audit results |
| `TRAINING_GATE_STATUS.json` | Training gate status and per-source eligibility decisions |
| `PHASE_1B_HANDOFF.md` | This document |

## Human actions required

1. Restore Git repository and create `research/fake-genuine-detection` branch for module transfer
2. Ask project guide or institutional rights reviewer to record exact GESIS upstream revision and terms
3. Obtain activity-specific rights determination for GESIS local fitting, translation derivatives, retention, and publication
4. Obtain equivalent exact-source permissions for Amazon A and Restaurant C
5. Complete blinded Kannada-speaker validation (0/980 rows completed to date)
6. Assign separate custodian for reserved GESIS 100 holdout
7. Verify Amazon A label-assignment methodology and complete keyed join on 2,000-row subset
8. Collect independently authored natural Kanglish across Amazon products and Indian restaurants
9. Pre-register and fund GPU transformer comparison if still required

## Reserved holdout

The reserved GESIS 100 source body was NOT opened, NOT hashed, and NOT accessed during Phase 1B. No held-out conversion or scoring was performed.
