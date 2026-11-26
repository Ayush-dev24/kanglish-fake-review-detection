# Data Access Policy

## Scope

This policy governs all data access within the Kanglish Fake-Review Detection research project.

## Permitted Data

| Data | Access Level | Conditions |
|------|-------------|------------|
| GESIS-980 development documentation | Read-only | Attribution required (CC BY 4.0 + MIT) |
| Application source code | Read/write | Preserve frozen model policy |
| Experimental reports (Phases 1–6) | Read-only | Historical reference |
| Model manifests and configurations | Read-only | No modification |
| Test suites | Read/write | Maintain 40/40 pass rate |

## Restricted Data (NOT in this repository)

| Data | Reason | Location |
|------|--------|----------|
| Reserved GESIS 100 holdout | Locked, separate custodian | Original project only |
| Raw GESIS-980 review texts | Sharing clearance not established | Original project only |
| kanglish_fake_genuine_980.csv | Raw dataset without clearance | Original project only |
| Human validation records | Private, completed reviews | Original project only |
| Author correspondence | Private communication | Original project only |
| Amazon A data | No explicit license | Original project only |
| Restaurant C data | No explicit license | Original project only |
| STAR-IL data | Excluded from training | Original project only |
| Dataset D | Excluded per task instructions | Original project only |

## Prohibited Actions

- Do not access the reserved GESIS 100 holdout
- Do not copy raw review datasets without sharing clearance
- Do not add private participant information
- Do not add original private author correspondence
- Do not add API keys, tokens, or credentials
- Do not add `.env` files
- Do not add virtual environments or dependency wheels
- Do not add model caches or weights

## Data Sharing

Public redistribution of GESIS-980-derived artifacts requires:
1. Custodian certification
2. Independent speaker validation completion
3. Attribution to original Soldner et al. dataset (CC BY 4.0) and GESIS distribution (MIT)
4. MIT licensing for published derivatives (per author request)

## Violations

Policy violations invalidate research integrity. Corrections require custodian approval.
