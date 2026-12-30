# Sleep Cycle Prediction

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Vijaymax55/VitalSense-Sleep-Stage-Prediction/blob/main/sc_model_v2.ipynb)

**Sleep stage prediction from piezoelectric sensors, validated against Apple Watch ground truth.**

Part of the BluSim contactless vital prediction system. See [contactless-vital-predictor](https://github.com/Vijaymax55/contactless-vital-predictor) for the full story.

- Author: [Vijay Prakash](https://github.com/Vijaymax55)

---

> First-generation sleep stage classification model using piezoelectric sensor data and Apple Watch ground truth - part of the Blusim contactless vital prediction system.

---

## What It Does

Predicts sleep stages (Wake, REM, Light Sleep, Deep Sleep) from raw piezoelectric sensor readings captured by a sensor placed under the mattress. Apple Watch sleep data provides ground truth labels.

The pipeline:
1. Extracts sleep stage labels from Apple Watch dashboard screenshots by reading pixel colours
2. Preprocesses and aligns piezo sensor data with the sleep stage timeline
3. Trains a Gradient Boosting Classifier to predict sleep stages from sensor features

---

## Sleep Stages

| Stage | Description |
|---|---|
| Wake | Person is awake or briefly aroused |
| REM | Rapid Eye Movement - dreaming, cognitive consolidation |
| Light Sleep | Transitional sleep - easier to wake, slower brain waves |
| Deep Sleep | Restorative sleep - physical repair and growth |

---

## Files

| File | Role |
|---|---|
| `SC_to_csv.py` | Reads Apple Watch sleep dashboard screenshots, maps pixel colours → sleep stage labels, outputs CSV |
| `SC_preprocessing.py` | Merges piezo sensor CSV with sleep stage labels; PCHIP interpolation to 490 Hz |
| `SC_model.py` | Trains Gradient Boosting Classifier on piezo features; evaluates accuracy |
| `sc_model_v2.ipynb` | Experimental notebook: Butterworth filter, HealthKit CSV parsing, Altair visualisations |

---

## How to Run

### Step 1 - Extract sleep stage labels from Apple Watch screenshots

```bash
python SC_to_csv.py
```

Reads sleep dashboard images and writes a CSV with columns: `start_time`, `end_time`, `sleep_stage`.

### Step 2 - Preprocess and align sensor data

```bash
python SC_preprocessing.py
```

Merges piezo sensor readings with sleep stage labels and resamples to a uniform 490 Hz grid.

### Step 3 - Train and evaluate the model

```bash
python SC_model.py
```

Trains a Gradient Boosting Classifier and prints accuracy on the held-out test set.

---

## Dependencies

```bash
pip install numpy pandas scipy scikit-learn xgboost matplotlib
```

---

## Part of the Blusim Contactless Vital Prediction System

- **GOD** - live data dashboard and S3 collection layer
- **sleep_cycle** (this repo) - first-generation sleep stage model
- **contactless-vital-predictor** - full production ML pipeline with deep learning, signal processing, and REST API
