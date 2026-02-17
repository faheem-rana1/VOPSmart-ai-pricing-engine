from fastapi import APIRouter
from app.schemas.pricing_schema import PredictRequest, PredictResponse, QuoteCreateRequest, QuoteCreateResponse
from app.services.pricing_engine import run_pricing, create_quote

router = APIRouter(tags=["pricing"])

@router.post("/v1/pricing/predict", response_model=PredictResponse)
def pricing_predict(req: PredictRequest):
    out = run_pricing(req.model_dump())
    return out

@router.post("/v1/pricing/quote", response_model=QuoteCreateResponse)
def pricing_quote(req: QuoteCreateRequest):
    out = create_quote(req.model_dump())
    return out
