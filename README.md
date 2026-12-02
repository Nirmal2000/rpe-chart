# RPE to %1RM chart (kg or lb, 1 to 12 reps)

A plain CSV of the RPE and reps-in-reserve percentage chart, with a tiny Python helper. RIR = 10 minus RPE.

Source: the chart published on the Gyornal RPE calculator page (https://gyornal.fit/tools/rpe-calculator), copied on 2 Dec 2026. Percentages are estimates. They vary by lifter, exercise and fatigue.

## Chart (percent of 1RM)
| Reps | RPE 10 | 9.5 | 9 | 8.5 | 8 | 7.5 | 7 | 6.5 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 97.8 | 95.5 | 93.9 | 92.2 | 90.7 | 89.2 | 87.8 |
| 2 | 95.5 | 93.9 | 92.2 | 90.7 | 89.2 | 87.8 | 86.3 | 85 |
| 3 | 92.2 | 90.7 | 89.2 | 87.8 | 86.3 | 85 | 83.7 | 82.4 |
| 4 | 89.2 | 87.8 | 86.3 | 85 | 83.7 | 82.4 | 81.1 | 79.9 |
| 5 | 86.3 | 85 | 83.7 | 82.4 | 81.1 | 79.9 | 78.6 | 77.4 |
| 6 | 83.7 | 82.4 | 81.1 | 79.9 | 78.6 | 77.4 | 76.2 | 75.1 |
| 7 | 81.1 | 79.9 | 78.6 | 77.4 | 76.2 | 75.1 | 73.9 | 72.7 |
| 8 | 78.6 | 77.4 | 76.2 | 75.1 | 73.9 | 72.7 | 71.5 | 70.4 |
| 9 | 76.2 | 75.1 | 73.9 | 72.7 | 71.5 | 70.4 | 69.3 | 68.2 |
| 10 | 73.9 | 72.7 | 71.5 | 70.4 | 69.3 | 68.2 | 67.1 | 66.1 |
| 11 | 71.5 | 70.4 | 69.3 | 68.2 | 67.1 | 66.1 | 65 | 64 |
| 12 | 69.3 | 68.2 | 67.1 | 66.1 | 65 | 64 | 63 | 62 |

## Use it
```python
import csv
rows = list(csv.DictReader(open("rpe_chart.csv")))
def pct(reps, rpe_col):            # rpe_col like "rpe_8"
    return float(rows[reps - 1][rpe_col])

# Example from the calculator page: 225 lb x 5 at RPE 8 is 81.1%
e1rm = 225 / (pct(5, "rpe_8") / 100)           # about 277 lb
target = e1rm * pct(5, "rpe_7_5") / 100         # about 222 lb before rounding
print(round(e1rm), round(target))
```

## Notes
- Check the numbers: the table comes from one published chart. Epley and Brzycki estimates will differ by a few percent.
- This repo is maintained by the author of Gyornal, a voice-first gym journal, coming soon to iPhone and Apple Watch — join the waitlist at https://gyornal.fit. The chart and helper are free to use under the MIT licence.
- Free calculator with back-off loads and CSV export: https://gyornal.fit/tools/rpe-calculator
