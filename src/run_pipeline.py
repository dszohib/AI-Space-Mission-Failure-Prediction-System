import os
from generate_data import generate_space_mission_data
from train_model import train_model
from predict_risk import predict_mission_risk


def run_pipeline():
    print("🚀 Running Space Mission Failure Prediction Pipeline...\n")

    if not os.path.exists("data/space_mission_data.csv"):
        generate_space_mission_data(rows=2000)

    train_model()
    predict_mission_risk()

    print("\n✅ Pipeline Completed Successfully!")


if __name__ == "__main__":
    run_pipeline()
