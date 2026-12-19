# Methodology and current limitations

The live user-entered screening form still uses a transparent heuristic. It is not a trained model, validated crash-risk estimate, or speed-limit engineering method.

The documented pilot dataset contains three historical NH-33 pavement-condition chainage bands extracted from NHAI's 2015 Mahulia–Chichra DPR. Traffic, pedestrian and speed-delay observations are stored separately because they refer to specific survey stations/periods and should not be imputed to every subsegment. The 2014/2010 measurements must not be represented as current conditions.

## ML evaluation decision
A supervised ML model is not trained or scored in this release. There are only three chainage-derived condition bands, all from one historical report, and no segment-level crash outcome labels. Random train/test splits would leak spatial/temporal structure and produce misleading metrics. `ml/evaluate_model.py` records this decision as `NOT_EVALUABLE_YET`.

Recommended next step: conduct a fresh, independent survey of at least 30 segments with consistent features, then obtain verified outcome labels (for example, independently inspected pavement condition or geocoded crash records with exposure denominators). Compare a simple baseline (DummyClassifier/logistic regression) with RandomForest using grouped or corridor-held-out validation. Report class balance, confusion matrix, precision, recall, F1, ROC-AUC only when appropriate, calibration, and limitations.

Do not use the current data to predict crashes or prescribe a legal safe speed.
