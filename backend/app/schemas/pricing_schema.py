from pydantic import BaseModel, Field
from datetime import date
from typing import Literal, Optional

EquipmentType = Literal["DRY_VAN", "REEFER", "FLATBED", "POWER_ONLY"]

class PredictRequest(BaseModel):
    origin_zip: str = Field(..., examples=["48167"])
    destination_zip: str = Field(..., examples=["60601"])
    miles: float = Field(..., gt=0, examples=[282])
    equipment_type: EquipmentType = Field(..., examples=["DRY_VAN"])
    pickup_date: date = Field(..., examples=["2026-02-17"])
    fuel_price_usd_per_gallon: float = Field(..., gt=0, examples=[3.55])
    market_index: float = Field(1.0, gt=0, examples=[1.02], description="Composite market tightness index (>=1 tighter).")
    customer_target_margin_pct: float = Field(0.18, ge=0, le=0.8, examples=[0.18])

class PredictResponse(BaseModel):
    model_version: str
    predicted_carrier_pay_usd: float
    suggested_customer_rate_usd: float
    suggested_margin_pct: float
    explanation: Optional[str] = None

class QuoteCreateRequest(PredictRequest):
    requested_customer_rate_usd: Optional[float] = Field(None, gt=0, examples=[950.0])

class QuoteCreateResponse(BaseModel):
    quote_id: str
    prediction: PredictResponse
