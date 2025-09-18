#!/usr/bin/env python3
"""
Simple inventory helper: reads CSV and prints shipping suggestions.
Run: python inventory_helper.py items.csv
"""

import sys
import pandas as pd
from tabulate import tabulate

# Simple shipping heuristics (rough ballpark)
def suggest_shipping(weight_kg, vol_cm3):
    # base ranges (you can tweak)
    # UK economy
    uk = 6.0 + 3.0 * weight_kg  # GBP
    eu = 8.0 + 4.0 * weight_kg   # EUR
    world = 12.0 + 6.0 * weight_kg  # GBP
    # small item discount
    if vol_cm3 < 1000 and weight_kg < 0.5:
        uk *= 0.9
        eu *= 0.9
        world *= 0.95
    return round(uk,2), round(eu,2), round(world,2)

def main(csvfile):
    df = pd.read_csv(csvfile)
    out_rows = []
    for idx, r in df.iterrows():
        vol = r['length_cm'] * r['width_cm'] * r['height_cm']
        uk, eu, world = suggest_shipping(r['weight_kg'], vol)
        out_rows.append({
            'id': r['id'],
            'title': r['title'],
            'weight_kg': r['weight_kg'],
            'vol_cm3': int(vol),
            'ship_UK_GBP': uk,
            'ship_EU_EUR': eu,
            'ship_World_GBP': world
        })
    out = pd.DataFrame(out_rows)
    print(tabulate(out, headers='keys', tablefmt='github', showindex=False))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python inventory_helper.py items.csv")
        sys.exit(1)
    main(sys.argv[1])
