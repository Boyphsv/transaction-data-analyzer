# Transaction Data Analyzer

Analyzes 6.3M payment transactions to detect fraud using statistical methods —
improving fraud detection from 16 cases caught (built-in system) to 2,738.

Dataset: [Online Payments Fraud Detection](https://www.kaggle.com/datasets/rupakroy/online-payments-fraud-detection-dataset) (Kaggle)

---

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
# Place transactions.csv in the project root
```

---

## Usage

```bash
python main.py              # Full pipeline
python load_data.py         # Preview raw data
python analyze.py           # Pattern analysis
python detect_anomalies.py  # Anomaly detection
python visualize.py         # Charts only
```

Outputs: `flagged_transactions.csv` and charts in `charts/`.

---

## How It Works

Fraud only occurs in **TRANSFER** and **CASH_OUT** types. Suspicious transactions must trigger at least 2 of 3 methods:

- **Z-score** — amount > 4 standard deviations from mean
- **IQR** — amount above Q3 + 3×IQR
- **Drain-to-zero** — sender balance hits zero and amount is above median

Result: 76,093 flagged, 2,738 confirmed fraud (**3.60% precision, 33% recall**).

The dataset's built-in system (`isFlaggedFraud`) caught only 16 of 8,213 fraud cases — this pipeline catches 2,738.
