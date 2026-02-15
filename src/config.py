import os

DATA_PATH = "data/space_mission_data.csv"
MODEL_PATH = "models/mission_failure_model.pkl"

OUTPUT_PREDICTIONS = "outputs/mission_risk_predictions.csv"
REPORT_PATH = "outputs/evaluation_report.txt"

os.makedirs("data", exist_ok=True)
os.makedirs("models", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
