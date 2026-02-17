# Feature Engineering (Showcase)

## Core features used by the predictor interface
- `miles` (continuous)
- `fuel_price_usd_per_gallon` (continuous)
- `market_index` (continuous, >=1 means tighter market)
- `equipment_type` (categorical)
- `pickup_date` (date → could be expanded into seasonality features)

## Production upgrade ideas
- Lane embeddings (origin/destination clusters)
- Carrier performance score
- Capacity proxy signals
- Holiday/seasonality calendars
- Weather disruption indices
- Outlier handling and robust scaling
