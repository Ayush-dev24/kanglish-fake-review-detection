# Natural Kanglish Evaluation Protocol — Phase 5

## Purpose

Establish evaluation procedures for independently authored Kanglish reviews (natural language written by Kannada speakers, not translated/converted). Distinguish natural-language quality validation from deception-label validation.

## Core principle

**Do not automatically label naturally written reviews as genuine or AI-written reviews as fake.** Natural-language quality and deception label are separate validations. A naturally written review can be deceptive; an AI-written review can be genuine.

## Two separate validation tracks

### Track 1: Natural-language quality validation

**Question:** Is this Kanglish text natural, fluent, and representative of how Kannada speakers actually write in Roman script?

**Procedure:**
1. Native Kannada speakers read each review.
2. Judgment: `natural`, `unnatural`, or `unsure`
3. Rationale: code-switching quality, spelling consistency, grammar, idiomatic usage
4. No deception label is assigned or inferred

**Output:** Natural-language quality score (proportion judged natural) per review or per batch.

### Track 2: Deception-label validation (separate, requires independent ground truth)

**Question:** Is this review deceptive or genuine?

**Procedure:**
1. Independent ground truth must come from the review author or a verified source — NOT inferred from writing style.
2. Native Kannada speakers judge deception only if provided with authoritative ground truth.
3. Never infer deception from "AI-like" or "unnatural" writing.

**Output:** Deception accuracy only when independent ground truth exists.

## Data requirements

- Independently authored Kanglish reviews (not GESIS conversions, not translated)
- Author or source attestation of genuine/deceptive status (for Track 2 only)
- Native Kannada speaker reviewers (independent of model development team)
- No reserved GESIS 100 holdout used for this protocol

## Evaluation metrics (when ground truth exists)

| Metric | Definition |
|--------|------------|
| Natural language quality | % of reviews judged natural by native speakers |
| Deception accuracy | % correct deception labels (only with independent ground truth) |
| Inter-reviewer agreement | Cohen's kappa or percent agreement between reviewers |
| Natural vs converted comparison | Quality scores for natural vs GESIS-converted reviews |

## Prohibited practices

- Automatically labeling natural Kanglish as genuine
- Automatically labeling AI/Kanglish-converted text as fake
- Inferring deception from spelling, code-switching, or "unnaturalness"
- Using GESIS-converted reviews as natural Kanglish
- Using reserved GESIS 100 holdout
- Using model predictions as ground truth for human validation

## Relation to existing results

- Phase 2–4 results are on 980 GESIS-converted reviews (English→Kanglish via ChatGPT rewrite). These are NOT natural Kanglish.
- Character LR macro F1 0.7000 applies to converted reviews only. It does not generalize to natural Kanglish without separate validation.
- Independent human evaluation remains a separate requirement for claims about naturally written Kanglish.

## Deliverable (when natural Kanglish data is available)

- `experiments/phase5_natural_kanglish/` — evaluation results
- Natural-language quality report
- Deception-label validation report (only with independent ground truth)
- Reviewer agreement statistics
