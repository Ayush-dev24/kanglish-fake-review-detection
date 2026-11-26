"""Local Phase 1 scaffold. The executable intentionally accepts synthetic fixtures only."""
import argparse
import csv
import ctypes
import hashlib
import json
import os
from pathlib import Path
import re
from time import perf_counter, process_time
import unicodedata

for variable in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, balanced_accuracy_score, confusion_matrix,
                             f1_score, precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import FeatureUnion, make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC

VERSION = "phase1_fixture_v1"
SEED = 42
TOKEN = re.compile(r"[^\W_]+", re.UNICODE)
CELLS = ("word_lr", "char_lr", "combined_lr", "linear_svm", "multinomial_nb",
         "normalized_lr", "dual_lr", "length_only", "sentiment_only")
SETTINGS = {cell: (0.25, 1.0, 4.0) for cell in CELLS}
SETTINGS["multinomial_nb"] = (0.1, 0.5, 1.0)
SETTINGS["length_only"] = SETTINGS["sentiment_only"] = (1.0,)


def terms(text):
    return TOKEN.findall(unicodedata.normalize("NFKC", text).casefold())


def normalize(text):
    variants = {"thumba": "tumba", "chenagide": "chennagide",
                "chennagidhe": "chennagide", "ilaa": "illa"}
    return " ".join(variants.get(token, token) for token in terms(text))


def fixtures():
    rows = []
    for source, count in (("fixture_a", 30), ("fixture_b", 30), ("fixture_c", 10)):
        for pair in range(count):
            for label, word in ((0, "tumba"), (1, "thumba")):
                stamp = hashlib.sha256(f"{source}/{pair}/{label}".encode()).hexdigest()[:10]
                sentiment = ("good" if (pair + label) % 2 else "bad")
                rows.append({
                    "review_id": f"{source}:{pair}:{label}", "source_dataset": source,
                    "group_id": f"{source}:{pair}", "label": label,
                    "category": ("product" if source != "fixture_c" else "restaurant"),
                    "english_review": f"Fixture entry {stamp} with {sentiment} remarks.",
                    "kanglish_review": f"{stamp} {word} {sentiment} impression ide.",
                })
    return rows


def near_pairs(texts, threshold=0.85):
    vectors = TfidfVectorizer(analyzer="char", ngram_range=(3, 5)).fit_transform(texts)
    for start in range(0, len(texts), 128):
        similarities = (vectors[start:start + 128] @ vectors.T).tocoo()
        for i, j, similarity in zip(similarities.row, similarities.col, similarities.data):
            if start + i < j and similarity >= threshold:
                yield start + i, j, float(similarity)


def components(rows, threshold=0.85):
    # Link in both views and all documented relationships before partitioning.
    ids = [row["review_id"] for row in rows]
    if len(set(ids)) != len(ids) or any(not str(item).strip() for item in ids):
        raise ValueError("Missing or duplicate review IDs")
    parent = list(range(len(rows)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def link(i, j):
        parent[max(root(i), root(j))] = min(root(i), root(j))

    for field in ("group_id", "pair_id", "product_id", "writer_id", "reviewer_id", "session_id"):
        seen = {}
        for i, row in enumerate(rows):
            value = row.get(field)
            if field == "group_id" and (value is None or not str(value).strip()):
                raise ValueError("Missing group ID")
            if value is not None and str(value).strip():
                key = (row["source_dataset"], value)
                link(i, seen.setdefault(key, i))
    for field in ("english_review", "kanglish_review"):
        texts = [" ".join(terms(row[field])) for row in rows]
        seen = {}
        for i, value in enumerate(texts):
            if not value:
                raise ValueError(f"Missing usable {field}")
            previous = seen.setdefault(value, i)
            if rows[i]["label"] != rows[previous]["label"]:
                raise ValueError(f"Conflicting exact {field} labels")
            link(i, previous)
        for i, j, _ in near_pairs(texts, threshold):
            link(i, j)
    members = {}
    for i, item in enumerate(ids):
        group = root(i)
        members[group] = min(members.get(group, item), item)
    return np.array([members[root(i)] for i in range(len(rows))])


def folds(labels, groups, strata, count):
    splitter = StratifiedGroupKFold(count, shuffle=True, random_state=SEED)
    for train, test in splitter.split(labels, strata, groups):
        if set(groups[train]) & set(groups[test]) or any(
            len(set(labels[index])) != 2 for index in (train, test)
        ) or set(strata[test]) != set(strata):
            raise ValueError("Grouped fold infeasible with requested stratification")
        yield train, test


def exclude_shared(train, evaluation, groups):
    """Return training indices that share no connected component with evaluation."""
    return train[~np.isin(groups[train], groups[evaluation])]


def vectorizer(kind, normalized=False):
    return TfidfVectorizer(
        analyzer=kind, ngram_range=(1, 2) if kind == "word" else (3, 5),
        max_features=10000, sublinear_tf=True,
        preprocessor=normalize if normalized else None,
    )


def estimator(cell, setting):
    lr = LogisticRegression(C=setting, solver="liblinear", random_state=SEED, max_iter=500)
    if cell in ("length_only", "sentiment_only"):
        return make_pipeline(StandardScaler(), lr)
    branches = []
    for kind in ("word", "char"):
        if cell not in ("word_lr", "char_lr") or cell == f"{kind}_lr":
            branches.append((kind, vectorizer(kind, cell == "normalized_lr")))
        if cell == "dual_lr":
            branches.append((f"{kind}_normalized", vectorizer(kind, True)))
    classifier = lr
    if cell == "linear_svm":
        classifier = LinearSVC(C=setting, random_state=SEED, dual="auto")
    if cell == "multinomial_nb":
        classifier = MultinomialNB(alpha=setting)
    return make_pipeline(FeatureUnion(branches), classifier)


def features(cell, text):
    if cell == "length_only":
        return [[len(item), len(item.split())] for item in text]
    if cell == "sentiment_only":
        positive = {"good", "great", "olle", "chennagide"}
        negative = {"bad", "poor", "ketta", "worst"}
        return [[sum(token in lexicon for token in terms(item)) / max(1, len(terms(item)))
                 for lexicon in (positive, negative)] for item in text]
    return text


def metrics(actual, predicted, score):
    tn, fp, fn, tp = confusion_matrix(actual, predicted, labels=[0, 1]).ravel()
    return dict(
        accuracy=accuracy_score(actual, predicted),
        balanced_accuracy=balanced_accuracy_score(actual, predicted) if len(set(actual)) == 2 else "",
        precision_fake=precision_score(actual, predicted, zero_division=0),
        recall_fake=recall_score(actual, predicted, zero_division=0),
        macro_f1=f1_score(actual, predicted, average="macro", labels=[0, 1], zero_division=0),
        roc_auc=roc_auc_score(actual, score) if len(set(actual)) == 2 else "",
        tn=int(tn), fp=int(fp), fn=int(fn), tp=int(tp),
    )


def working_set():
    if os.name != "nt":
        return ""
    counters = (ctypes.c_size_t * 9)()
    ctypes.cast(counters, ctypes.POINTER(ctypes.c_ulong))[0] = ctypes.sizeof(counters)
    kernel = ctypes.WinDLL("kernel32")
    kernel.GetCurrentProcess.restype = ctypes.c_void_p
    if not kernel.K32GetProcessMemoryInfo(ctypes.c_void_p(kernel.GetCurrentProcess()),
                                         ctypes.byref(counters), ctypes.sizeof(counters)):
        return ""
    return round(counters[1] / 2**20, 2)


def train(cell, setting, text, y, train_index, test_index):
    model = estimator(cell, setting)
    start, cpu_start = perf_counter(), process_time()
    model.fit(features(cell, text[train_index]), y[train_index])
    elapsed, cpu_time = perf_counter() - start, process_time() - cpu_start
    test_features = features(cell, text[test_index])
    prediction = model.predict(test_features)
    score = (model.decision_function(test_features) if hasattr(model, "decision_function")
             else model.predict_proba(test_features)[:, 1])
    return prediction, score, elapsed, cpu_time


def write_csv(path, rows):
    with path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def run(output):
    output.mkdir(exist_ok=False)
    rows = fixtures()
    groups = components(rows)
    y = np.array([row["label"] for row in rows])
    source = np.array([row["source_dataset"] for row in rows])
    strata = np.array([f"{s}:{label}" for s, label in zip(source, y)])
    text = np.array([row["kanglish_review"] for row in rows])
    results, predictions, manifest, purges = [], [], [], []

    def record(experiment, cell, fold, setting, test, result):
        predicted, score, seconds, cpu_seconds = result
        for subset in ["all", *sorted(set(source[test]))]:
            mask = np.ones(len(test), dtype=bool) if subset == "all" else source[test] == subset
            results.append(dict(status="synthetic_smoke_test", experiment=experiment, model=cell,
                                fold=fold, setting=setting, source=subset, n=int(mask.sum()),
                                **metrics(y[test][mask], predicted[mask], score[mask]),
                                fit_wall_seconds=seconds, fit_cpu_seconds=cpu_seconds,
                                process_peak_working_set_mib=working_set()))
        for index, pred, margin in zip(test, predicted, score):
            predictions.append(dict(experiment=experiment, model=cell, fold=fold,
                                    review_id=rows[index]["review_id"], group_id=groups[index],
                                    source=source[index], actual=y[index], predicted=pred,
                                    score=margin))

    def select(train_ids, cells, experiment, fold):
        inner = [(train_ids[a], train_ids[b]) for a, b in
                 folds(y[train_ids], groups[train_ids], strata[train_ids], 3)]
        for inner_fold, (fit, validation) in enumerate(inner):
            for role, indices in (("inner_train", fit), ("inner_validation", validation)):
                manifest.extend(dict(experiment=experiment, fold=fold, inner_fold=inner_fold,
                                     role=role, review_id=rows[i]["review_id"], group_id=groups[i])
                                for i in indices)
        choices = {}
        for cell in cells:
            averages = {}
            for setting in SETTINGS[cell]:
                scores = []
                for a, b in inner:
                    pred, *_ = train(cell, setting, text, y, a, b)
                    scores.append(f1_score(y[b], pred, average="macro", zero_division=0))
                averages[setting] = float(np.mean(scores))
            setting = max(averages, key=averages.get)
            choices[cell] = setting, averages[setting]
        return choices

    def assess(experiment, fold, train_ids, test_ids):
        allowed = exclude_shared(train_ids, test_ids, groups)
        purges.append({"experiment": experiment, "fold": fold,
                       "removed_train_rows": int(len(train_ids) - len(allowed))})
        train_ids = allowed
        for role, indices in (("train", train_ids), ("evaluation", test_ids)):
            manifest.extend(dict(experiment=experiment, fold=fold, inner_fold="", role=role,
                                 review_id=rows[i]["review_id"], group_id=groups[i])
                            for i in indices)
        choices = select(train_ids, CELLS, experiment, fold)
        for cell, (setting, _) in choices.items():
            record(experiment, cell, fold, setting, test_ids,
                   train(cell, setting, text, y, train_ids, test_ids))
        candidates = CELLS[:-2]
        best = max(candidates, key=lambda cell: choices[cell][1])
        setting = choices[best][0]
        record(experiment, f"nested_selected:{best}", fold, setting, test_ids,
               train(best, setting, text, y, train_ids, test_ids))

    for name, indices in (("fixture_a_cv", np.flatnonzero(source == "fixture_a")),
                          ("fixture_mixed_cv", np.flatnonzero(source != "fixture_c"))):
        for fold, (a, b) in enumerate(folds(y[indices], groups[indices], strata[indices], 5)):
            assess(name, fold, indices[a], indices[b])
            if name == "fixture_a_cv":
                pooled = np.concatenate([indices[a], np.flatnonzero(source == "fixture_b")])
                assess("fixture_augmented_on_a", fold, pooled, indices[b])
    for left, right in (("fixture_a", "fixture_b"), ("fixture_b", "fixture_a"),
                        ("fixture_a", "fixture_c")):
        assess(f"{left}_to_{right}", 0, np.flatnonzero(source == left),
               np.flatnonzero(source == right))

    write_csv(output / "fixtures.csv", rows)
    write_csv(output / "partitions.csv", manifest)
    write_csv(output / "metrics.csv", results)
    write_csv(output / "predictions.csv", predictions)
    (output / "run.json").write_text(json.dumps({
        "version": VERSION, "seed": SEED, "status": "synthetic_smoke_test",
        "rows": len(rows), "groups": len(set(groups)), "threads": 1,
        "purges": purges,
    }, indent=2), encoding="utf-8")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--synthetic", action="store_true", required=True)
    cli.add_argument("--run-id", required=True)
    args = cli.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,60}", args.run_id):
        cli.error("Choose a simple run ID")
    destination = Path(__file__).resolve().parent / "runs"
    destination.mkdir(exist_ok=True)
    if destination.is_symlink() or destination.resolve() != destination:
        cli.error("Run directory must be physically inside the experiment")
    run(destination / args.run_id)
