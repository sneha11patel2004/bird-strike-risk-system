# Bird Strike Risk Prediction System

An AI-powered bird strike risk prediction system designed to detect birds, analyse their behaviour, and assess potential bird strike risks for aviation safety.

## Overview

Bird strikes pose a significant challenge to aviation safety. This project aims to develop an intelligent system that uses computer vision and machine learning to identify birds and predict potential strike risks.

The system uses YOLOv8 for bird detection and provides an API-based interface.

## Key Features

- **Bird Detection:** Identifies birds using YOLOv8.
- **Behaviour Analysis:** Analyses detected bird behaviour.
- **Risk Prediction:** Estimates potential bird strike risk.
- **API Integration:** Provides access to system functionality through an API.
- **Model Training:** Includes a model training component.

## Project Structure

```text
bird-strike-risk-system/
├── api/
├── behaviour/
├── data/
├── detection/
├── models/
├── prediction/
├── utils/
├── main.py
├── train_model.py
└── yolov8n.pt
```

## Technology Stack

- Python
- YOLOv8
- Computer Vision
- Machine Learning
- API Development

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sneha11patel2004/bird-strike-risk-system.git
cd bird-strike-risk-system
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

Install the dependencies listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

*Note: Verify the dependency file, API configuration and execution instructions against the actual source code before running.*

## Future Improvements

- Real-time bird detection using video streams.
- Improved bird behaviour classification.
- Enhanced risk prediction models.
- Interactive monitoring dashboard.
- Integration with aviation safety monitoring systems.

## Author

**Sneha Patel**

Computer Science Engineer
