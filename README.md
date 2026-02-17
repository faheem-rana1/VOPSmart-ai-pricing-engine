# VOPSmart AI Pricing Platform (Showcase)

A portfolio-safe, enterprise-architecture–friendly **AI pricing platform** reference implementation inspired by real-world logistics brokerage pricing problems.

This repo is intentionally designed to demonstrate **Enterprise Architect-level thinking**:
- Clear separation of concerns (UI / API / ML / Data / Infra)
- API-first integration patterns (Salesforce CPQ-ready)
- ML lifecycle discipline (features, training, evaluation, drift considerations)
- Non-functional requirements (security, performance, observability)
- Cloud-native deployment on Azure using Terraform
- CI/CD with GitHub Actions

> **Showcase note (safe to share):**  
> - Uses synthetic/sample data and a simple baseline model stub (no proprietary datasets).  
> - All identifiers are generic.  
> - Replace with your org’s data sources, security controls, and deployment standards for production.

---

## Architecture at a Glance

**Flow:** UI/Client → API Gateway/Ingress → FastAPI Pricing API → ML Prediction Service → Rules Engine → Persist/audit → Response

Key layers:
- **Frontend:** React (optional in this showcase)
- **Backend:** FastAPI REST APIs
- **ML:** baseline regression stub with a clear interface (swap-in real model)
- **Data:** Azure SQL (or Postgres) for audit/quote history
- **Infra:** Azure App Service + Azure Container Apps (or App Service) + Azure ML (optional) + SQL + Key Vault
- **DevOps:** GitHub Actions CI/CD + IaC (Terraform)

---

## Repository Layout

```
vopsmart-ai-pricing-platform-showcase/
  backend/                 # FastAPI app + ML interface + tests
  frontend/                # (optional) UI scaffold
  docs/                    # architecture, governance, model docs
  infrastructure/terraform # Azure IaC templates
  data/                    # sample data + schema
  .github/workflows/       # CI/CD pipelines
```

---

## Quick Start (Local)

### Prereqs
- Python 3.11+
- (Optional) Node 18+ for frontend
- Docker (optional but recommended)

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

uvicorn app.main:app --reload --port 8000
```

Then open:
- API docs: `http://localhost:8000/docs`
- Health: `http://localhost:8000/health`

### Example request
```bash
curl -X POST "http://localhost:8000/v1/pricing/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "origin_zip": "48167",
    "destination_zip": "60601",
    "miles": 282,
    "equipment_type": "DRY_VAN",
    "pickup_date": "2026-02-17",
    "fuel_price_usd_per_gallon": 3.55,
    "market_index": 1.02,
    "customer_target_margin_pct": 0.18
  }'
```

---

## API Contract

The OpenAPI specification lives here:
- `docs/api/openapi.yaml`

Endpoints:
- `GET /health`
- `POST /v1/pricing/predict`
- `POST /v1/pricing/quote` (creates auditable quote record)

---

## ML Design (Showcase)

This showcase uses a **baseline regression stub** and a **clean predictor interface**:
- `app/ml/predict.py` – predictor interface + baseline logic
- `app/ml/train.py` – training stub (placeholder)
- `app/ml/model.pkl` – optional serialized model artifact (not committed by default)

**Swap-in production model**:
1. Replace baseline predictor with your trained model pipeline
2. Add feature store / pipeline steps
3. Implement model versioning + drift checks

Docs:
- `docs/model/feature-engineering.md`
- `docs/model/training-strategy.md`
- `docs/model/model-evaluation.md`

---

## Security & Governance (EA Talking Points)

- OAuth2/JWT validation at the edge (API Gateway / App Service auth)
- Secrets in **Azure Key Vault** (not in code)
- Audit logging for every prediction/quote (who, what inputs, model version, timestamp)
- Rule overrides for edge-case operational control
- Model versioning and controlled promotion across environments

Docs:
- `docs/governance/ai-risk-controls.md`
- `docs/governance/model-versioning.md`

---

## CI/CD (GitHub Actions)

Pipeline file:
- `.github/workflows/ci-cd.yml`

Stages:
- Lint + unit tests (backend)
- Build Docker image
- (Optional) deploy to Azure (configured via secrets)

> For a real deployment, you’ll add environment protections and approvals (dev → qa → prod).

---

## Infrastructure (Terraform on Azure)

Terraform templates:
- `infrastructure/terraform/`
  - App Service plan + Web App for FastAPI
  - Azure SQL Server + database
  - Key Vault
  - (Optional) Container Registry + Container Apps

**How to use:**
```bash
cd infrastructure/terraform
terraform init
terraform plan -var="project_name=vopsmart" -var="environment=dev"
terraform apply -auto-approve -var="project_name=vopsmart" -var="environment=dev"
```

---

## Interview-Ready “EA Narrative” (10 minutes)

1. **Problem framing:** fragmented pricing decisions → capability gap
2. **Target state:** centralized pricing intelligence platform
3. **Architecture:** layered design + integration patterns
4. **NFRs:** security, scale, observability, performance SLA
5. **Governance:** auditability, explainability, versioning
6. **Roadmap:** phased rollout + adoption strategy

---

## License

MIT (adjust for your needs).

---

## Disclaimer

This repository is a **showcase reference implementation**. It is not production-hardened without organization-specific security, compliance, and operational controls.
