# Bird Strike Risk Prediction System

An experimental computer-vision and machine-learning project that detects birds in images or video frames, estimates their movement and flock density, and predicts a bird-strike risk category.

> **Research/demo disclaimer:** This project is an academic prototype. Its predictions are not validated for operational aviation decisions and must not be used as a substitute for certified airport wildlife-hazard procedures.

## What it does

- Detects the COCO **bird** class using a YOLOv8 model.
- Estimates movement across sampled frames.
- Estimates flock density from distances between detected bird centres.
- Applies a simple image-region heuristic for runway proximity.
- Uses a trained Random Forest classifier to predict a LOW, MEDIUM, or HIGH risk category.
- Exposes a Flask API for video uploads.

## Repository layout

```text
bird-strike-risk-system/
├── api/
│   └── app.py
├── behaviour/
│   └── movement.py
├── data/
│   ├── frame1.jpg
│   ├── frame2.jpg
│   └── risk_data.csv
├── detection/
│   └── detect.py
├── models/
│   ├── encoders.pkl
│   └── risk_model.pkl
├── prediction/
│   └── model.py
├── utils/
│   └── video.py
├── main.py
├── train_model.py
├── requirements.txt
└── yolov8n.pt
```

## Setup

Use Python 3.10 or 3.11 in a virtual environment.

```bash
git clone https://github.com/sneha11patel2004/bird-strike-risk-system.git
cd bird-strike-risk-system

python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**
```bat
.venv\Scripts\activate.bat
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the sample-image demo

From the repository root:

```bash
python main.py
```

The demo reads `data/frame1.jpg` and `data/frame2.jpg` and prints a risk report.

## Run the video API

From the repository root:

```bash
python api/app.py
```

The API listens on port 5000 by default.

- Health check: `GET http://localhost:5000/`
- Prediction: `POST http://localhost:5000/predict` with a multipart form field named `video`.

Example using curl:

```bash
curl -X POST -F "video=@sample.mp4" http://localhost:5000/predict
```

## Train the risk model

The training script expects `data/risk_data.csv` with the feature columns used in the code. Run:

```bash
python train_model.py
```

It writes the fitted classifier and label encoders into `models/`.

## Important implementation notes

- The current runway-zone calculation uses a simple vertical image-coordinate threshold; it is not geospatial runway detection.
- The current behaviour tracker pairs detections by their list order between frames. It is a basic heuristic and can associate different birds when detection order changes.
- Weather and time are currently fixed defaults in the prediction module (`windy` and `morning`).
- The confidence value is a heuristic derived from the risk score, not a calibrated model probability.
- The training script uses the repository's CSV dataset. Evaluate the dataset size, class balance, and validation performance before making claims about predictive accuracy.
- The saved pickle files should only be loaded from a trusted source. The scikit-learn version used to train them should be kept compatible with the installed environment.

## Future work

- Add object tracking across frames instead of matching detections by list index.
- Replace the image-coordinate runway heuristic with calibrated runway-region detection.
- Use real, labelled and appropriately licensed data; add train/validation/test evaluation.
- Calibrate risk probabilities and report precision, recall, F1-score and confusion matrix.
- Add API input limits, temporary-file cleanup, and automated tests.

## Author

**Sneha Patel**
