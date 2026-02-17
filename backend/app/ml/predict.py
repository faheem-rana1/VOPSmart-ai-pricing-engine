from dataclasses import dataclass
from datetime import date
from typing import Dict, Any

MODEL_VERSION = "baseline-v1"

@dataclass(frozen=True)
class PredictionResult:
    model_version: str
    predicted_carrier_pay_usd: float
    suggested_customer_rate_usd: float
    suggested_margin_pct: float
    explanation: str

def _equipment_multiplier(equipment_type: str) -> float:
    return {
        "DRY_VAN": 1.00,
        "REEFER": 1.08,
        "FLATBED": 1.12,
        "POWER_ONLY": 0.92,
    }.get(equipment_type, 1.00)

def predict(payload: Dict[str, Any]) -> PredictionResult:
    """Portfolio-safe baseline predictor.

    Replace this with a trained model pipeline.
    """
    miles = float(payload["miles"])
    fuel = float(payload["fuel_price_usd_per_gallon"])
    market_index = float(payload.get("market_index", 1.0))
    margin_target = float(payload.get("customer_target_margin_pct", 0.18))
    equip = str(payload["equipment_type"])

    # Baseline logic: per-mile base + fuel factor + market multiplier + equipment multiplier
    base_per_mile = 1.60
    fuel_sensitivity = 0.08  # dollars per mile per $1 fuel change (illustrative)
    equip_mult = _equipment_multiplier(equip)

    predicted_pay = miles * (base_per_mile + fuel_sensitivity * max(fuel - 3.0, 0)) * market_index * equip_mult

    # Suggested customer rate from margin target: rate = pay / (1 - margin)
    suggested_rate = predicted_pay / max(1.0 - margin_target, 0.01)

    explanation = (
        "Baseline estimator uses miles, fuel, market index, and equipment multiplier. "
        "Swap-in trained ML model for production."
    )

    return PredictionResult(
        model_version=MODEL_VERSION,
        predicted_carrier_pay_usd=round(predicted_pay, 2),
        suggested_customer_rate_usd=round(suggested_rate, 2),
        suggested_margin_pct=round(margin_target, 4),
        explanation=explanation,
    )
