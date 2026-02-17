from fastapi import FastAPI
from app.api.pricing_routes import router as pricing_router

app = FastAPI(
    title="VOPSmart AI Pricing API (Showcase)",
    version="1.0.0",
    description="Portfolio-safe AI pricing API reference implementation."
)

app.include_router(pricing_router, prefix="")

@app.get("/health")
def health():
    return {"status": "ok"}
