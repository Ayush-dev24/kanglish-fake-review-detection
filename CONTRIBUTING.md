# Contributing Guidelines

## Project Overview

Kanglish Fake-Review Detection is a private research project. All contributions must respect the frozen model policy, data access policy, and research limitations documented in this repository.

## How to Contribute

### 1. Fork and Branch

- All work is done on feature branches off `main`
- Branch naming: `research/<topic>`, `fix/<topic>`, `doc/<topic>`
- Never commit directly to `main`

### 2. Pull Request Process

1. Create a feature branch from `main`
2. Implement your changes
3. Run all automated tests: `python -m unittest discover app/tests -v`
4. Open a pull request against `main`
5. At least one reviewer must approve before merging
6. Branch protection is required for `main`

### 3. Code Standards

- Python: PEP 8, type hints where applicable
- JavaScript: Standard ES6+ conventions
- HTML/CSS: Responsive, mobile-first design
- No comments in code unless explicitly required
- All changes must preserve existing behavior unless part of an approved experiment

### 4. Model and Data Restrictions

- **Do not** modify or replace `candidate.joblib` (frozen model)
- **Do not** add model weights to the repository
- **Do not** add raw review datasets without clearance
- **Do not** add private participant information
- **Do not** add API keys, tokens, or credentials
- All data additions require review against `DATA_ACCESS_POLICY.md`

### 5. Testing

- Backend tests: `cd app/backend && python -m unittest test_candidate -v`
- Extended tests: `cd app/tests && python -m unittest test_backend -v`
- Browser tests: `python app/tests/test_browser.py` (requires backend on port 8000)
- Target: 40/40 tests passing

### 6. Communication

- Use GitHub Issues for task tracking
- Use Pull Requests for code review
- Tag relevant team members in PRs
- Document all experimental decisions in the PR description

## License

All contributions are subject to the licensing terms in `LICENSING_EVIDENCE_SUMMARY.md` and `DATASET_ATTRIBUTION.md`.
