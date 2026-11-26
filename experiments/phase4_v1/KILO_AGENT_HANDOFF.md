# Execution handoff

Kilo Auto Free started a test-design request and returned no completed contribution before it was stopped. Local execution and verification were completed with Codex.

For reproduction, use a clean versioned copy at the same depth in the existing project. Retain Phase 2 and Phase 3 modules, approved loader, exact GESIS partitions, checkpoint and temp2 reference predictions. From that directory run python -B audit.py, python -B embed.py, python -B training.py, python -B summarize.py and python -B -m unittest discover -v. Use a fresh output directory to preserve previous runs. The model configuration and grid live in training.py, language rules in KANGLISH_NORMALIZATION_RULES.json and observed hashes in the manifests. The cache is private and reproducible from approved inputs. A changed rule, input or checkpoint requires rebuilding and validating the cache.
