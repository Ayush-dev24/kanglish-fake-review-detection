# Phase 2 fixture model

Version phase2_v1. The local artifact contains a calibrated word TF-IDF logistic regression selected by inner grouped CV. Its training material consists of 60 synthetic examples. The intended use is exercising the research pipeline, including offline batch prediction, artifact validation and score reporting.

The interface returns complementary fake-like and genuine-like scores and a status. Empty input yields insufficient_evidence with null scores. The fixture artifact always emits insufficient_evidence for substantive screening. The scores reflect an engineered spelling cue and provide no evidence of individual fraud. Independent natural Kanglish testing remains pending. The manifest identifies the corpus, chosen cell, threshold, version and artifact SHA-256.

Only load trusted local artifacts. Verify integrity against a trusted manifest before deserialization. The archived fixture model was built using Python 3.14.4 and scikit-learn 1.8.0.
