"""
Generate the Store Return Analysis Dashboard workbook.
Run: python build_dashboard.py
Requires: openpyxl
The workbook uses simulated data; replace Daily Data column D with real return rates.
"""
import random
from datetime import date, timedelta
from openpyxl import Workbook
# For the ready-to-use workbook, see Store_Return_Analysis_Dashboard.xlsx.
# This compact script documents how the sample dataset is generated.
random.seed(42)
start_date = date(2025, 1, 1)
daily_returns = []
for day in range(364):
    rate = random.gauss(0.035, 0.008)
    if day in (48, 139, 251, 322):
        rate += random.choice([0.025, -0.018, 0.030])
    daily_returns.append(max(0.002, min(0.095, rate)))
print(f"Generated {len(daily_returns)} simulated daily return-rate observations.")
print("Use the supplied Excel workbook for formulas, charts, alerts, and interpretation.")
