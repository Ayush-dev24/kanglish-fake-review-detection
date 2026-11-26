# Inference contract

POST /screen accepts {"text":"..."} as JSON. POST /screen-batch accepts {"reviews":[{"text":"..."}]} and returns results in input order. Preserve the submitted string, including spelling, numbers, punctuation and negation. No English translation, normalization, history, per-review logging or external inference is needed.

Each result includes model_version, status, input_validation.eligible_for_diagnostic_score, abstention_reasons, fake_like, genuine_like, calibrated_confidence and diagnostic_direction. Blocked items return null numerical fields. For eligible items the two scores sum to one; confidence is their maximum. The diagnostic direction appears at ≥0.80. Below that threshold it is null. In both cases status is insufficient_evidence because independent validation is pending. Explanations are omitted to avoid attributing causality to character n-grams.

| Condition | Behavior |
|---|---|
| Empty/whitespace | empty reason. |
| Fewer than eight Latin word tokens or 40 trimmed characters | short_input. |
| Non-Latin script containing letters | unsupported_script. |
| No allowlisted Kannada marker | insufficient_kanglish_evidence, including typical English-only text. |
| No recognized smartphone/product term | outside_known_product_domain. |
| Fewer than 60% of within-word trigrams occur in the first fitted vocabulary | low_character_coverage; engineering guard with no validated operating characteristics. |
| Eligible but confidence below 0.80 | diagnostic scores, below_development_threshold and independent_validation_pending. |
| Wrong request type, extra fields, over 8,000 characters, empty batch, or more than 32 items | HTTP 422 with generic invalid_request. |
| Body over 262,144 bytes | HTTP 413 with generic payload_too_large. |

The Python helper reports invalid_type or too_long when invoked directly. The HTTP layer validates those cases before scoring. Blank or unsupported items are successful responses with per-item abstention. A malformed item invalidates its HTTP batch. GET /health, /model-info and /research-metrics expose readiness, policy and aggregate historical metrics only.
