import os
import joblib
import pandas as pd

def predict_collision():
    if not os.path.exists("models/collision_model.pkl"):
        raise FileNotFoundError("❌ Model not found. Run train_model.py first.")

    model = joblib.load("models/collision_model.pkl")
    scaler = joblib.load("models/scaler.pkl")

    df = pd.read_csv("data/satellite_traffic.csv")

    X = df.drop("collision_event", axis=1)
    X_scaled = scaler.transform(X)

    probabilities = model.predict_proba(X_scaled)[:, 1]
    predictions = (probabilities > 0.65).astype(int)

    df["predicted_collision_probability"] = probabilities
    df["predicted_collision_event"] = predictions

    os.makedirs("outputs", exist_ok=True)
    df.to_csv("outputs/collision_predictions.csv", index=False)

    print("✅ Predictions saved: outputs/collision_predictions.csv")

    return df

if __name__ == "__main__":
    predict_collision()
