# Reviewer Instructions — Kanglish Normalization Validation

## Purpose

You are being asked to review proposed spelling normalizations for Kanglish (Kannada written in Roman script) phone reviews. Your judgments will determine whether the normalization rules preserve meaning before they are used in any research model. No model predictions or labels depend on your answers.

## What you are reviewing

The review package `HUMAN_LINGUISTIC_VALIDATION_PACKAGE.csv` contains:

| Category | What it is | How many |
|----------|-----------|----------|
| Normalization edits | Tokens the system proposed to change (e.g., `aagutte` → `agutte`) | 24 edits across 16 reviews |
| Retained edits | Tokens the system considered but left unchanged | 5 |
| Held-out perturbations | Spelling variants not used in training (e.g., `tumba` → `tumbaa`) | 3 |
| Sensitivity probe | A meaning-reversal pair (`illa` → `ide`) | 1 |
| Dictionary rule candidates | Rule dictionary entries awaiting validation | 7 |
| Ambiguous tokens | Words usable in both Kannada and English (e.g., `super`, `fit`) | 16 |
| Unclassified tokens | Tokens the system could not identify (e.g., `parvagilla`, `aa`) | 12 |
| Protected tokens | Numbers, model names, battery capacities (e.g., `3000mAh`, `4GB`) | 7 |
| Aspiration candidates | Unvalidated phonetic variants (e.g., `hotthu` → `hottu`) | 5 |
| Consonant length candidates | Unvalidated doubled-consonant variants (e.g., `madidde` → `madide`) | 5 |
| Segmentation candidates | Unvalidated split/merge variants (e.g., `smartphone` → `smart phone`) | 5 |
| Vowel length candidates | Unvalidated long-vowel variants (e.g., `aagutte` → `agutte`) | 5 |

## What to do for each row

For every row, answer these questions. Leave any field blank if you are unsure — do not guess.

1. **Equivalent?** (`equivalent_yes_no_unsure`)
   - Does the candidate normalized spelling represent the same Kannada word as the original?
   - Answer: `yes`, `no`, or `unsure`

2. **Preserves negation, quantity, and sentiment?** (`preserves_negation_quantity_sentiment`)
   - Does changing this spelling change the meaning — especially negation (e.g., `illa` vs `ide`), quantity, or sentiment?
   - Answer: `yes` (preserves meaning) or `no` (changes meaning)

3. **Preferred spelling** (`preferred_spelling`)
   - If you disagree with both the original and candidate, write the spelling you consider correct. Leave blank if neither needs correction.

4. **Reviewer ID** (`reviewer_id`)
   - Your identifier (e.g., `reviewer_01`, `reviewer_A`). Do not use your real name.

5. **Native Kannada speaker?** (`reviewer_native_kannada_speaker`)
   - Answer: `yes` or `no`

6. **Comments** (`comments`)
   - Any explanation for your judgment. Blank is acceptable.

7. **Meaning preserved?** (`meaning_preserved`)
   - `yes`, `no`, or `unsure`

8. **Normalization appropriate?** (`normalization_appropriate`)
   - Should this normalization be applied in the pipeline? `yes`, `no`, or `unsure`

9. **Suggested correction** (`suggested_correction`)
   - If neither spelling is correct, propose an alternative. Blank if none.

## How to use the context

Each row includes a `context_sentence` showing the original review text surrounding the token. Read the full sentence before judging — many Kanglish words only make sense in context (e.g., `super` can be English praise or Kannada-influenced emphasis).

## Important rules

- **Do not populate fields automatically.** Every judgment must come from your own reading.
- **Leave blank if unsure.** Blank is a valid answer and is better than a guess.
- **No technical knowledge required.** You only need to read Kanglish and judge whether two spellings mean the same thing.
- **Do not share your reviewer ID with other reviewers.** Judgments should be independent.
- **Do not infer labels.** Your task is spelling/meaning equivalence only. You are not judging whether a review is fake or genuine.

## Files

- `HUMAN_LINGUISTIC_VALIDATION_PACKAGE.csv` — the items to review
- This file — instructions only

## Output

Return the completed CSV with your judgments in the blank fields. Do not modify any pre-filled column (review_id, tokens, context, category). Only fill the reviewer-facing columns.
