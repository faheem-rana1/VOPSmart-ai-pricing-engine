import uuid
from typing import Dict, Any
from app.ml.predict import predict

def run_pricing(payload: Dict[str, Any]) -> Dict[str, Any]:
    result = predict(payload)
    return {
        "model_version": result.model_version,
        "predicted_carrier_pay_usd": result.predicted_carrier_pay_usd,
        "suggested_customer_rate_usd": result.suggested_customer_rate_usd,
        "suggested_margin_pct": result.suggested_margin_pct,
        "explanation": result.explanation,
    }

def create_quote(payload: Dict[str, Any]) -> Dict[str, Any]:
    quote_id = str(uuid.uuid4())
    prediction = run_pricing(payload)
    # In production: persist quote + inputs + outputs + model version to DB
    return {"quote_id": quote_id, "prediction": prediction}
