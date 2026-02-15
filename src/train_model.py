import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
from sklearn.ensemble import RandomForestClassifier

from config import DATA_PATH, MODEL_PATH, REPORT_PATH
from preprocess import preprocess_data


def train_model():
    print("🚀 Training Space Mission Failure Prediction Model...")

    df = pd.read_csv(DATA_PATH)
    df = preprocess_data(df)

    X = df.drop("failure", axis=1)
    y = df["failure"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=400, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    acc = accuracy_score(y_test, preds)
    report = classification_report(y_test, preds)
    cm = confusion_matrix(y_test, preds)

    print("✅ Accuracy:", acc)
    print(report)

    joblib.dump(model, MODEL_PATH)

    with open(REPORT_PATH, "w") as f:
        f.write("AI SPACE MISSION FAILURE PREDICTION REPORT\n")
        f.write("===========================================\n\n")
        f.write(f"Accuracy: {acc}\n\n")
        f.write("Classification Report:\n")
        f.write(report)
        f.write("\nConfusion Matrix:\n")
        f.write(str(cm))

    print("✅ Model saved at:", MODEL_PATH)
    print("📌 Report saved at:", REPORT_PATH)


if __name__ == "__main__":
    train_model()
