from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

# load model + feature list
model = joblib.load("models/model.pkl")
expected_features = joblib.load("models/features.pkl")


# ---------------------------
# helper: safe input handling
# ---------------------------
def prepare_input(user_input: dict):
    df = pd.DataFrame([user_input])

    # add missing columns
    for col in expected_features:
        if col not in df.columns:
            df[col] = 0

    # remove extra columns + reorder
    df = df[expected_features]

    return df


# ---------------------------
# prediction endpoint
# ---------------------------
@app.post("/predict")
def predict(data: dict):

    # prepare input
    sample = prepare_input(data)

    # prediction
    pred = model.predict(sample)[0]
    proba = model.predict_proba(sample)[0]

    # risk label
    label = "HIGH RISK" if pred == 1 else "LOW RISK"

    return {
        "prediction": int(pred),
        "label": label,
        "confidence": float(max(proba)),
    }