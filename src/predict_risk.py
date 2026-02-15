import pandas as pd
import joblib

from config import DATA_PATH, MODEL_PATH, OUTPUT_PREDICTIONS
from preprocess import preprocess_data


def predict_mission_risk():
    print("📌 Loading model...")
    model = joblib.load(MODEL_PATH)

    df = pd.read_csv(DATA_PATH)
    df_processed = preprocess_data(df.copy())

    X = df_processed.drop("failure", axis=1)

    proba = model.predict_proba(X)

    # failure probability is column index 1
    df["failure_probability"] = proba[:, 1] * 100

    df["risk_level"] = df["failure_probability"].apply(
        lambda x: "HIGH" if x > 70 else ("MEDIUM" if x > 40 else "LOW")
    )

    df.to_csv(OUTPUT_PREDICTIONS, index=False)

    print("✅ Predictions saved at:", OUTPUT_PREDICTIONS)
    print(df[["failure_probability", "risk_level"]].head())


if __name__ == "__main__":
    predict_mission_risk()
