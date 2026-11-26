import csv
from pathlib import Path
import unittest

import numpy as np

from phase1 import CELLS, components, estimator, exclude_shared, fixtures, folds, metrics, normalize


class Phase1Tests(unittest.TestCase):
    def setUp(self):
        self.rows = fixtures()

    def test_pairs_and_sources_are_explicit(self):
        self.assertEqual(len(self.rows), 140)
        self.assertEqual(len(set(components(self.rows))), 70)
        self.assertTrue(all(row["english_review"] and row["kanglish_review"] for row in self.rows))

    def test_components_link_metadata_transitively(self):
        rows = [dict(row) for row in self.rows[:5]]
        rows[1]["product_id"] = rows[2]["product_id"] = "same-product"
        rows[3]["writer_id"] = rows[4]["writer_id"] = "same-writer"
        self.assertEqual(len(set(components(rows))), 1)

    def test_exact_english_conflict_and_missing_group_fail(self):
        rows = [dict(row) for row in self.rows[:4]]
        rows[1]["english_review"] = rows[0]["english_review"].upper()
        with self.assertRaisesRegex(ValueError, "Conflicting exact english"):
            components(rows)
        rows[1]["group_id"] = ""
        with self.assertRaisesRegex(ValueError, "Missing group"):
            components(rows)

    def test_near_duplicate_connects_sources(self):
        rows = [dict(self.rows[0]), dict(self.rows[60])]
        rows[0]["english_review"] = "camera battery accessories screen camera battery accessories screen"
        rows[1]["english_review"] = rows[0]["english_review"] + " size"
        self.assertEqual(len(set(components(rows))), 1)

    def test_purge_cross_source_components(self):
        groups = np.array(["shared", "separate", "shared", "test"])
        eligible = exclude_shared(np.array([0, 1]), np.array([2, 3]), groups)
        np.testing.assert_array_equal(eligible, [1])

    def test_folds_disjoint_and_repeatable(self):
        y = np.array([row["label"] for row in self.rows])
        groups = components(self.rows)
        strata = np.array([f'{row["source_dataset"]}:{row["label"]}' for row in self.rows])
        left = list(folds(y, groups, strata, 5))
        right = list(folds(y, groups, strata, 5))
        self.assertEqual(sorted(np.concatenate([b for _, b in left]).tolist()), list(range(len(y))))
        for (train, evaluation), (_, repeat) in zip(left, right):
            self.assertFalse(set(groups[train]) & set(groups[evaluation]))
            np.testing.assert_array_equal(evaluation, repeat)

    def test_transform_does_not_see_evaluation_tokens(self):
        for cell in CELLS[:-2]:
            classifier = estimator(cell, 1.0)
            classifier.fit(["similar good screen", "bad chips", "bad display", "good apple"],
                           [0, 1, 1, 0])
            classifier.predict(["onlyevaluationword"])
            for _, branch in classifier[0].transformer_list:
                self.assertNotIn("onlyevaluationword", branch.vocabulary_)
                self.assertNotIn("yeva", branch.vocabulary_)

    def test_metrics_and_negation(self):
        self.assertEqual(normalize("THUMBA. illa Camera"), "tumba illa camera")
        result = metrics([0, 0, 1, 1], [0, 1, 1, 1], [0.1, 0.2, 0.8, 0.9])
        self.assertEqual([result[k] for k in ("tn", "fp", "fn", "tp")], [1, 1, 0, 2])
        self.assertEqual(result["roc_auc"], 1)
        self.assertEqual(metrics([0, 0], [0, 0], [0.1, 0.2])["roc_auc"], "")

    def test_verified_run_manifest_and_predictions(self):
        path = Path(__file__).resolve().parent / "runs" / "smoke-v2"
        if not path.exists():
            self.skipTest("Generate the reference run with --synthetic --run-id smoke-v2")
        with (path / "partitions.csv").open(newline="") as handle:
            partitions = list(csv.DictReader(handle))
        for key in {(r["experiment"], r["fold"], r["inner_fold"]) for r in partitions}:
            local = [r for r in partitions if (r["experiment"], r["fold"], r["inner_fold"]) == key]
            left = {r["group_id"] for r in local if r["role"] in ("train", "inner_train")}
            right = {r["group_id"] for r in local if r["role"] in ("evaluation", "inner_validation")}
            self.assertFalse(left & right)
            if key[2]:
                outer_ids = {r["review_id"] for r in partitions if
                             (r["experiment"], r["fold"], r["role"]) == (*key[:2], "train")}
                self.assertTrue({r["review_id"] for r in local} <= outer_ids)
            if not key[2] and key[0].startswith("fixture_mixed"):
                self.assertFalse(any(r["review_id"].startswith("fixture_c:") for r in local))
        with (path / "metrics.csv").open(newline="") as handle:
            results = list(csv.DictReader(handle))
        self.assertEqual(sum(r["source"] == "all" for r in results), 180)
        for fold in range(5):
            ids = []
            for experiment in ("fixture_a_cv", "fixture_augmented_on_a"):
                ids.append({r["review_id"] for r in partitions if r["experiment"] == experiment
                            and r["fold"] == str(fold) and r["role"] == "evaluation"})
            self.assertEqual(*ids)
        self.assertFalse(any(r["review_id"].startswith("fixture_c:") for r in partitions
                             if r["role"] in ("train", "inner_train")))
        for r in results:
            self.assertEqual(r["status"], "synthetic_smoke_test")
            self.assertEqual(sum(int(r[k]) for k in ("tn", "fp", "fn", "tp")), int(r["n"]))


if __name__ == "__main__":
    unittest.main()
