# Project Status

**Project:** Kanglish Fake-Review Detection  
**Model:** gesis980-charlr-1.0.0  
**Last updated:** 2026-12-04

**Branch:** main (stable reference)

## Current Status

| Dimension | Status | Details |
|-----------|--------|---------|
| Technical implementation | Complete | GESIS-980 local research application |
| Application | Complete | 6-page SPA, backend API, responsive UI |
| Release testing | Complete | Archived audit reports 40 named checks plus a separate browser workflow |
| Documentation | Complete | README, API docs, user guide, setup guide, limitations |
| Frozen model | Locked | gesis980-charlr-1.0.0, SHA-256 verified |
| Scientific validation | Pending | Dedicated two-reader linguistic assessment prepared; results pending |
| Natural-Kanglish evaluation | Pending | Not yet performed |
| External validation | Pending | Grouped development results do not establish performance on an independent population |

The separate dataset expansion feasibility study is closed. No expanded classifier was trained or evaluated. The frozen reference remains unchanged, and no access to the reserved GESIS holdout is authorized.

## Completed Milestones

- [x] Phase 1B: Training gate authorization
- [x] Phase 2: GESIS-only training (Character LR, 0.6980 macro F1)
- [x] Phase 3: MuRIL/XLM-R experiments (no established improvement)
- [x] Phase 4: Normalization pipeline and ablation
- [x] Phase 5: Linguistic validation package and expansion plan
- [x] Phase 6: Model candidate selection and API
- [x] Phase 7: Backend implementation (6 endpoints)
- [x] Phase 8: Frontend implementation (6 pages, responsive, dark theme)
- [x] Phase 9: Testing and deliverable reports

## Blocking Items (Scientific Validation)

- [ ] Complete the dedicated Kannada-speaker assessment; earlier feedback is not paired validation of the frozen development text
- [ ] Natural-Kanglish data collection and evaluation
- [ ] Literature survey and research gap verification
- [ ] Guide and custodian review before releasing research reports or manuscript materials

## Next Release

No new model release is planned. The local institutional report and manuscript drafts are review materials, not repository deliverables. Research data, model binaries, reviewer records, and drafts are not part of this documentation update.
