# AI Risk Controls (EA Version)

Controls to include in production:
- Human override with reason codes
- Policy/rules layer post-model (guardrails)
- Audit logging of inputs/outputs/model version/user
- Access control (RBAC), secrets in Key Vault
- Model approval workflow (dev → qa → prod)
- Drift monitoring and retrain triggers
