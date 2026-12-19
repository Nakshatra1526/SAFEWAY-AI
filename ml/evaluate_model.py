"""Assess whether a supervised ML evaluation is defensible for current pilot data.

This intentionally refuses to report accuracy when independent labelled samples are insufficient.
"""
from pathlib import Path
import csv, json
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "actual_pilot_segments.csv"
OUT = ROOT / "ml" / "model_evaluation.json"
with DATA.open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
labels = [r.get("pavement_condition_2014_15", "").strip() for r in rows if r.get("pavement_condition_2014_15", "").strip()]
classes = sorted(set(labels))
# Threshold is deliberately conservative for a first model benchmark; the current three rows
# are chainage bands from one report, not independent contemporary road surveys.
ready = len(rows) >= 30 and len(classes) >= 2 and min((labels.count(c) for c in classes), default=0) >= 10
report = {
  "status": "READY_FOR_MODEL_EVALUATION" if ready else "NOT_EVALUABLE_YET",
  "candidate_model": "RandomForestClassifier (baseline) compared with DummyClassifier",
  "candidate_target": "pavement_condition_2014_15",
  "rows_available": len(rows),
  "distinct_target_classes": classes,
  "class_counts": {c: labels.count(c) for c in classes},
  "minimum_independent_rows_required": 30,
  "minimum_rows_per_class_required": 10,
  "metrics": None,
  "reason": "Only three chainage-derived historical condition bands are available. They are not 30 independent, current segment observations, and no segment-level crash outcome labels are available. Training/testing now would produce misleading metrics and would not validate crash prediction.",
  "next_data_needed": ["At least 30 independently surveyed road segments", "Consistent, dated pavement/geometry/traffic features", "A clearly defined target label from verified inspection or crash records", "A held-out corridor or time-based test set"],
  "safety_note": "No crash-risk prediction or safe-speed recommendation is produced by this evaluation."
}
OUT.write_text(json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
