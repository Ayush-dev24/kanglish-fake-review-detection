# Next phase plan

## Research team actions

1. Download the exact existing `kanglish_combined_3088.csv` and place a copy in an explicitly named development input folder, with the expected digest. Provide the restricted Amazon A opaque-ID→original DOC_ID, product, raw label and source revision crosswalk and Restaurant C 108→110 selection ledger. Do not include reserved GESIS identifiers or review text.
2. Ask the project guide or institutional rights reviewer to record the exact GESIS upstream revision and terms, and an activity-specific determination for local fitting, translation derivatives, retention and publication. Obtain equivalent exact-source permissions for Amazon A and any exploratory Restaurant C evaluation. Keep STAR-IL discussion independent of classifier training.
3. Get primary documentation for Amazon A's label assignment and certify the mapping on the specific sample. Confirm the Restaurant C label inversion and retained IDs. A primary pooling decision belongs to the scientific review.
4. Arrange independent, label-blind Kannada-speaking review of source fidelity and naturalness. Start with the existing speaker-review queue and a stratified source sample. Retain reviewer agreement and corrections outside experiment evaluation data.
5. Assign a separate custodian to keep the reserved GESIS 100 locked. Seek applicable study approval and collect original Kanglish with independently established veracity for a future frozen-protocol audit.

## Execution after clearance

Codex verifies the full source crosswalks, labels and group construction and records the final eligibility decision. Run the approved GESIS-only traditional baselines first. Run the matched GESIS plus Amazon A and transfer experiments only if their respective gates pass. Schedule Restaurant C scoring once after model selection and freeze. Keep conclusions provisional until independent validation.

## Transformer feasibility

The local check observed an AMD Ryzen 5 7520U, eight logical CPUs, 15.24 GiB OS-visible RAM, AMD Radeon branding and no `nvidia-smi` on PATH. Windows CIM verification was denied, so GPU runtime capabilities remain unverified. Sparse CPU baselines fit the available environment. The fixture run used one numerical thread. No transformer was downloaded or trained.

| Candidate | Model-card license | Feasibility |
|---|---|---|
| XLM-RoBERTa base | MIT | About 270M parameters, roughly 1.0 GiB FP32 weights alone. A multilingual reference. Benchmark corpus tokenization before fitting and use a verified GPU for full nested tuning. |
| MuRIL base cased | Apache-2.0 | About 237M parameters, around 0.88 GiB FP32 weights alone. Indic and transliteration pretraining makes it a candidate for a controlled comparison. |
| Multilingual MiniLM sentence encoder | Apache-2.0 | Candidate for frozen embeddings plus linear classification. Do a small tokenizer/forward-pass benchmark after approval; representation quality on informal Kanglish is unmeasured. |

Weight estimates exclude optimizer state, activation memory, checkpoint overhead and framework costs. If approved later, start with a 128-token CPU tokenizer/forward feasibility probe, then budget a single GPU pilot with group-safe folds, max length fixed by training coverage, and logged peak GPU/host memory and time. Compare original and normalized text under the same partitions. Pin checkpoint revisions and license notices independently of corpus permissions. [XLM-RoBERTa](https://huggingface.co/FacebookAI/xlm-roberta-base) · [MuRIL](https://huggingface.co/google/muril-base-cased) · [Multilingual MiniLM](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2).
