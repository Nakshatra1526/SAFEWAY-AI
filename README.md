# SAFEWAY AI

### Intelligent Safe-Speed Assessment & Dynamic Highway Risk Management System

**Tagline:** The right speed. For the right road. Under the right conditions.
## 1. Overview

SAFEWAY AI is a road-safety innovation prototype developed for the **IIT Madras Road Safety Innovation Challenge 2027**, under the theme **Safer Speeds on Rural Roads and Highways**.

It aims to support road-safety assessment by screening road segments using road characteristics, roadside activity, pedestrian exposure, visibility, pavement condition, weather context and intersections.

The system generates an explainable screening score, identifies potential concerns and suggests possible interventions for further assessment by road authorities.

## 2. Problem Statement

Posted speed limits may not always reflect the actual characteristics and surrounding conditions of a road. Curves, poor pavement, limited visibility, intersections and pedestrian activity can create additional safety concerns.

There is a need for transparent, data-informed tools that help identify road segments requiring closer safety assessment.

## 3. Our Solution

SAFEWAY AI combines road-segment information with an explainable assessment engine to support preliminary road-safety screening.

Its approach is organised around three pillars:

- **ASSESS:** Examine road characteristics and potential safety concerns.
- **PREDICT:** Explore data-driven risk analysis as more reliable labelled data becomes available.
- **IMPROVE:** Suggest potential road-safety interventions for professional review.

## 4. Key Features

- Road-segment assessment dashboard.
- Road-condition and roadside-risk inputs.
- Explainable heuristic screening score.
- Risk categories and review priorities.
- Factor-wise explanations.
- Suggested safety interventions.
- Interactive road map.
- Historical NH-33 pilot observations.
- Machine-learning evaluation framework.

## 5. Technology Stack

- **Backend:** Python, FastAPI
- **Frontend:** HTML, CSS, JavaScript
- **Mapping:** Leaflet and OpenStreetMap
- **Data:** CSV and JSON
- **Testing:** Pytest

## 6. Pilot Data

The repository includes historical observations from the NHAI Detailed Project Report for the Mahulia–Chichra NH-33 corridor.

The included material covers:
- Historical pavement-condition observations.
- Traffic observations.
- Pedestrian observations.
- Speed-delay observations.
- Dataset source and attribution records.

**Data limitation:** These are historical published observations, mainly from 2010 and 2014, documented in a 2015 report. They should not be interpreted as current road conditions.

Jharkhand-wide accident statistics are maintained separately as background context, not as corridor-specific crash records.

Refer to `docs/data_sources.md` for source details and limitations.

## 7. Machine-Learning Evaluation

The repository includes an ML evaluation script at:

`ml/evaluate_model.py`

Current status: **NOT_EVALUABLE_YET**

The available labelled observations are insufficient to train and independently evaluate a reliable crash-prediction model. The project therefore does not claim predictive accuracy or fabricate performance metrics.

Additional independent road surveys and verified crash-outcome labels are required before meaningful ML training and validation.

## 8. Installation and Execution

### Requirements
- Python 3.10 or later
- pip

### Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open the application:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

Run automated tests:

```bash
pytest -q
```

## 9. Project Structure

```text
SAFEWAY-AI/
├── app/
│   ├── main.py
│   ├── models.py
│   ├── storage.py
│   ├── services/
│   └── static/
├── data/
├── docs/
├── ml/
├── tests/
├── requirements.txt
├── requirements-dev.txt
├── README.md
└── LICENSE
```

## 10. Limitations and Future Scope

Current limitations:
- No validated crash-prediction ML model.
- No live traffic or weather integration.
- No computer-vision road inspection.
- No validated engineering method for calculating safe speed limits.
- Historical pilot data requires current field verification.

Future scope:
- Collect current road-condition and traffic observations.
- Integrate verified geocoded accident records.
- Develop and validate machine-learning models.
- Explore real-time weather integration.
- Extend the system to additional rural highways.
- Collaborate with qualified road-safety professionals and relevant authorities.

## 11. Safety Disclaimer

SAFEWAY AI is an early-stage research and hackathon prototype. Its screening score is an illustrative heuristic, not a validated crash-risk prediction or an approved engineering speed-setting method.

It must not be used to change legal speed limits or direct drivers. Actual speed-limit decisions require qualified engineering assessment, field measurements, applicable Indian standards and approval from competent authorities.

## 12. Licence and Attribution

The prototype code is released under the MIT Licence. External datasets, libraries, mapping services and third-party resources remain subject to their respective licences and terms.

Please refer to the repository documentation for detailed source attribution.

---

**SAFEWAY AI – Towards safer roads through transparent, data-informed assessment.**
