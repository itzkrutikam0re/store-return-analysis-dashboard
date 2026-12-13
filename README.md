# Store Return Analysis Dashboard

An Excel dashboard for a 52-week (364-day) simulated retail returns dataset.

## Included
- `Store_Return_Analysis_Dashboard.xlsx` — ready-to-open Excel dashboard
- Daily data sheet with daily return rates, mean, ±2 SD reference limits, rolling 7-day SD, and ±3 SD outlier alerts
- Summary sheet with mean, range, quartile deviation, mean absolute deviation, standard deviation, coefficient of variation, variance, skewness, and excess kurtosis
- Weekly skewness/kurtosis table and classification
- Dashboard with daily control chart, rolling SD chart, histogram, and weekly skewness–kurtosis scatter chart
- One-page interpretation guide

## Important data note
The workbook contains **simulated demonstration data**, not actual store records. Replace the values in `Daily Data` column D with your approved daily return-rate data before using the dashboard for business decisions. Keep one daily observation per row for the 364-day period.

## Open
1. Download the `.xlsx` file.
2. Open it in Microsoft Excel (desktop Excel is recommended so formulas and charts recalculate).
3. If prompted, enable editing/recalculation.
4. Replace simulated return rates in `Daily Data` column D.
5. Review `Summary`, `Dashboard`, `Weekly Shape`, and `Interpretation`.

## Metric definitions
- Quartile deviation = (Q3 − Q1) / 2
- Mean absolute deviation = Excel `AVEDEV`
- Coefficient of variation = sample standard deviation / absolute mean
- Kurtosis = Excel `KURT` (excess kurtosis)
- Outlier flag = observation more than 3 sample standard deviations from the mean
- Weekly screening labels use |skewness| ≤ 0.5 and |excess kurtosis| ≤ 1 as a simple Normal screen; otherwise the week is labelled Skewed or Heavy-tailed.

## GitHub upload
Create a new **public or private** repository named `store-return-analysis-dashboard`, then upload the contents of this folder. See `GITHUB_UPLOAD.md`.
