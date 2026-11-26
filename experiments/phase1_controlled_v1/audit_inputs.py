"""Read-only audit of explicitly named development and source snapshots."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
from statistics import median

from phase1 import near_pairs, terms

ROOT = Path(__file__).resolve().parents[2]
SOURCES = {
    "gesis_development": ("fake_review_detection/research_package/kanglish_fake_genuine_980.csv",
                          ",", "source_review_id", "label", "english_review",
                          "kanglish_review", "development_group", "source_veracity"),
    "amazon_upstream_candidate": ("hug/amazon_reviews.txt", "\t", "DOC_ID", "LABEL",
                                  "REVIEW_TEXT", None, "PRODUCT_ID", "PRODUCT_CATEGORY"),
    "restaurant_upstream_candidate": ("hug/restaurant_reviews_anonymized.csv", ",", None, "Real",
                                      "Review", None, "Restaurant", "Reviewer"),
    "amazon_conversion_only": ("hug/A_kanglish_final_audited_1780.csv", ",", "review_id",
                               None, None, "kanglish_review", None, None),
}
MERGED_HASH = "63f7804c18e1032cd6257d184983a7154391b863aa717135c606558c99afc45d"


def describe(rows, fields):
    identifier, label, english, kanglish, group, metadata = fields
    named_fields = [field for field in fields if field]
    values = lambda field: Counter(row[field].strip() for row in rows) if field else Counter()
    id_counts, group_counts = values(identifier), values(group)
    result = {
        "rows": len(rows), "labels": dict(values(label)),
        "missing": {field: sum(not row[field].strip() for row in rows) for field in named_fields},
        "duplicate_id_excess": sum(count - 1 for key, count in id_counts.items() if key),
        "distinct_nonempty_groups": len(group_counts) - int("" in group_counts),
        "max_group_rows": max((count for key, count in group_counts.items() if key), default=0),
    }
    if metadata:
        result["metadata_values"] = dict(values(metadata))
    for field in (english, kanglish):
        if not field:
            continue
        texts = defaultdict(list)
        by_label = defaultdict(list)
        for row in rows:
            text = row[field]
            value = " ".join(terms(text))
            if value:
                texts[value].append(row[label] if label else None)
            by_label[row[label] if label else "unlabelled"].append((len(text), len(terms(text))))
        result[field] = {
            "exact_duplicate_groups": sum(len(labels) > 1 for labels in texts.values()),
            "conflicting_groups": sum(len(set(labels)) > 1 for labels in texts.values()),
            "median_characters_and_tokens": {key: [median(chars), median(tokens)]
                                            for key, pairs in by_label.items()
                                            for chars, tokens in [zip(*pairs)]},
            "empty_after_normalization": sum(not terms(row[field]) for row in rows),
        }
    return result


def read(path, delimiter, named_fields, allow_trailing=False, encoding="utf-8-sig"):
    with path.open(encoding=encoding, newline="") as handle:
        reader = csv.DictReader(handle, delimiter=delimiter)
        if not set(filter(None, named_fields)).issubset(reader.fieldnames or []):
            raise ValueError(f"Required columns absent in {path.name}")
        rows = list(reader)
    if any((None in row and not allow_trailing) or
           any(row[field] is None for field in filter(None, named_fields)) for row in rows):
        raise ValueError(f"Malformed selected fields in {path.name}")
    return rows


def audit(path):
    output = {}
    for source, (name, delimiter, *fields) in SOURCES.items():
        local = ROOT / name
        encoding = "cp1252" if source.startswith("restaurant") else "utf-8-sig"
        data = read(local, delimiter, fields, allow_trailing=source.endswith("upstream_candidate"),
                    encoding=encoding)
        entry = describe(data, fields)
        with local.open("rb") as handle:
            entry["sha256"] = hashlib.file_digest(handle, "sha256").hexdigest()
        if source == "gesis_development":
            entry["source_authorship_by_target"] = {
                label: dict(Counter(row["source_authorship"] for row in data if row["label"] == label))
                for label in ("0", "1")
            }
            entry["label_mapping_mismatches"] = sum(
                {"truthful": "0", "deceptive": "1"}.get(row["source_veracity"]) != row["label"]
                for row in data)
            entry["conversion_methods"] = dict(Counter(row["conversion_method"] for row in data))
            entry["metadata_missing"] = {field: sum(not row[field].strip() for row in data)
                                         for field in ("phone_model", "brand", "source_ownership",
                                                       "matched_pair_id", "review_rating")}
        output[source] = entry
    output["merged"] = {"status": "input_unavailable"}
    if path:
        if path.name != "kanglish_combined_3088.csv" or path.is_symlink():
            raise ValueError("Expected the explicitly named combined development export")
        with path.open("rb") as handle:
            if hashlib.file_digest(handle, "sha256").hexdigest() != MERGED_HASH:
                raise ValueError("Combined development export digest differs")
        fields = ("review_id", "label", "english_review", "kanglish_review", "group_id", "category")
        rows = read(path, ",", (*fields, "source_dataset", "index"))
        sources = Counter(row["source_dataset"] for row in rows)
        if sources != {"gesis": 980, "amazon_deception": 2000, "indian_restaurant": 108}:
            raise ValueError("Unexpected combined development source counts")
        if any(row["label"] not in ("0", "1") for row in rows):
            raise ValueError("Unexpected target label in combined development export")
        if sorted(int(row["index"]) for row in rows) != list(range(len(rows))):
            raise ValueError("Unexpected merged index")
        summary = describe(rows, fields)
        if summary["duplicate_id_excess"] or any(summary["missing"].values()):
            raise ValueError("Unexpected duplicate review IDs or missing required values")
        near = {}
        for field in ("english_review", "kanglish_review"):
            views = [" ".join(terms(row[field])) for row in rows]
            near[field] = dict(Counter(
                ("cross_source" if rows[i]["source_dataset"] != rows[j]["source_dataset"] else "within_source")
                + ("_opposite_label" if rows[i]["label"] != rows[j]["label"] else "_same_label")
                for i, j, _ in near_pairs(views)
            ))
        output["merged"] = {
            "status": "audited_structural", "sha256": MERGED_HASH,
            "overall": summary, "near_pairs_at_0_85": near,
            "by_source": {source: describe([row for row in rows if row["source_dataset"] == source], fields)
                          for source in sources},
        }
    return output


if __name__ == "__main__":
    command = argparse.ArgumentParser(description=__doc__)
    command.add_argument("--combined", type=Path)
    arguments = command.parse_args()
    print(json.dumps(audit(arguments.combined), indent=2))
