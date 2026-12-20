
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pathlib import Path
import joblib

# ==========================================
# CONFIGURATION
# ==========================================

app = FastAPI(
    title="SMS Spam Detection API",
    description="Machine Learning API for SMS spam classification",
    version="1.0.0"
)

MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "model"
    / "sms_spam_model.pkl"
)

# ==========================================
# LOAD MACHINE LEARNING MODEL
# ==========================================

try:
    model = joblib.load(MODEL_PATH)
    print("Model loaded successfully!")

except Exception as e:
    raise RuntimeError(f"Unable to load model: {e}")


# ==========================================
# REQUEST SCHEMA
# ==========================================

class SMSRequest(BaseModel):

    message: str = Field(
        ...,
        min_length=1,
        max_length=10000,
        description="SMS message to classify"
    )


# ==========================================
# RESPONSE SCHEMA
# ==========================================

class SMSResponse(BaseModel):

    message: str
    prediction: str
    confidence: float | None
    status: str


# ==========================================
# ROOT ENDPOINT
# ==========================================

@app.get("/")
def home():

    return {
        "application": "SMS Spam Detection API",
        "version": "1.0.0",
        "status": "running",
        "documentation": "/docs"
    }


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


# ==========================================
# PREDICTION ENDPOINT
# ==========================================

@app.post("/predict", response_model=SMSResponse)
def predict_sms(request: SMSRequest):

    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="SMS message cannot be empty."
        )

    try:

        # Model prediction
        prediction = model.predict([message])[0]

        prediction_text = str(prediction).upper()

        # Probability calculation if supported
        confidence = None

        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba([message])[0]

            classes = list(model.classes_)

            confidence = float(
                probabilities[
                    classes.index(prediction)
                ]
            ) * 100

        return SMSResponse(
            message=message,
            prediction=prediction_text,
            confidence=(
                round(confidence, 2)
                if confidence is not None
                else None
            ),
            status="success"
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )
