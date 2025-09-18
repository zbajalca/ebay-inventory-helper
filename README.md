# eBay Inventory Helper (simple)

Small, lightweight Python tool to help vintage sellers build shipping suggestions and tidy CSV inventory data.
Easy to run on a cheap machine (Python 3.8+). Useful for lamp/nixie/electronics sellers.

## Features
- Read CSV with items (title, weight_kg, length_cm, width_cm, height_cm, origin_country)
- Output suggested shipping rates for UK/EU/World (simple heuristics)
- Mark items as "ready to ship" (based on dimensions/weight thresholds)

## Quick start
1. Install Python 3.8+.
2. Create virtualenv:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
