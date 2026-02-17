from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_predict():
    payload = {
        "origin_zip": "48167",
        "destination_zip": "60601",
        "miles": 282,
        "equipment_type": "DRY_VAN",
        "pickup_date": "2026-02-17",
        "fuel_price_usd_per_gallon": 3.55,
        "market_index": 1.02,
        "customer_target_margin_pct": 0.18
    }
    r = client.post("/v1/pricing/predict", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "predicted_carrier_pay_usd" in data
    assert data["predicted_carrier_pay_usd"] > 0
