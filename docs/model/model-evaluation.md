# Model Evaluation (Showcase)

Recommended metrics for carrier pay prediction:
- MAE (primary, interpretable dollars)
- RMSE (penalizes large errors)
- MAPE (careful when true values near zero)
- Calibration / residual analysis by lane segment

Operational checks:
- Bias by equipment type
- Drift detection on feature distributions
- Monitoring error vs. market regime (tight vs. loose capacity)
