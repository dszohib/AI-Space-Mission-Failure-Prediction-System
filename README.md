# 🚀 AI Space Mission Failure Prediction System

This project predicts the probability of rocket launch mission failure using Machine Learning.

---

## 🌌 Problem Statement
Space missions are extremely expensive. Even small issues like high wind speed, low fuel level, or engine vibration can lead to mission failure.

This system predicts mission failure risk using simulated NASA-style mission launch data.

---

## 🚀 Features
✅ Synthetic dataset generation (no Kaggle needed)  
✅ Machine learning classification model  
✅ Predicts mission success/failure probability  
✅ Generates risk levels (LOW / MEDIUM / HIGH)  
✅ Saves prediction reports to CSV  
✅ Saves evaluation report  

---

## 📂 Folder Structure

AI-Space-Mission-Failure-Prediction-System/
│
├── data/space_mission_data.csv
├── models/mission_failure_model.pkl
├── outputs/mission_risk_predictions.csv
├── outputs/evaluation_report.txt
│
├── src/
│   ├── config.py
│   ├── generate_data.py
│   ├── preprocess.py
│   ├── train_model.py
│   ├── predict_risk.py
│   ├── run_pipeline.py
│
├── requirements.txt
└── README.md

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
# AI-Space-Mission-Failure-Prediction-System
