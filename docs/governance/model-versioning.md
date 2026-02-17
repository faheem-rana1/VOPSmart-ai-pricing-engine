# Model Versioning (EA Version)

Recommended approach:
- Semantic model versions: `pricing-pay-v1.2.0`
- Store model in a registry (Azure ML Model Registry)
- Store feature contract hash alongside model version
- Promote via CI/CD with approval gates
- Keep rollback-ready last-known-good model
