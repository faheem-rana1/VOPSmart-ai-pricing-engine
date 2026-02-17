# Training Strategy (Showcase)

In production, implement:
- Train/validation/test split by **time** (to avoid leakage)
- Baseline vs. advanced models (linear/regression → gradient boosting → neural nets if needed)
- Hyperparameter tuning (Optuna or Azure ML sweeps)
- Reproducible pipelines (versioned features + code + config)
- Promotion gates (minimum MAE / stability thresholds)

Artifacts to version:
- Model file (or registry reference)
- Feature definitions
- Training dataset snapshot (hash)
- Evaluation metrics and plots
