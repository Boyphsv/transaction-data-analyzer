import pandas as pd

THRESHOLDS = {
    'zscore': 4,
    'iqr_multiplier': 3.0,
}


def detect_anomalies(df):
    """Detect anomalies in TRANSFER and CASH_OUT transactions using statistical methods."""
    fraud_types = ['TRANSFER', 'CASH_OUT']
    scoped = df[df['type'].isin(fraud_types)].copy()

    # Z-score (computed on scoped subset)
    mean = scoped['amount'].mean()
    std = scoped['amount'].std()
    if std == 0:
        scoped['zscore'] = 0
    else:
        scoped['zscore'] = (scoped['amount'] - mean) / std
    scoped['flag_zscore'] = scoped['zscore'].abs() > THRESHOLDS['zscore']

    # IQR (computed on scoped subset)
    q1 = scoped['amount'].quantile(0.25)
    q3 = scoped['amount'].quantile(0.75)
    iqr = q3 - q1
    scoped['flag_iqr'] = scoped['amount'] > (q3 + THRESHOLDS['iqr_multiplier'] * iqr)

    # Drain-to-zero: balance drains AND amount is above median
    median_amount = scoped['amount'].median()
    scoped['flag_drain'] = (
        (scoped['oldbalanceOrg'] > 0) &
        (scoped['newbalanceOrig'] == 0) &
        (scoped['amount'] > median_amount)
    )

    scoped['flag_missed'] = (scoped['isFraud'] == 1) & (scoped['isFlaggedFraud'] == 0)

    # Combined: require 2 or more methods to flag
    scoped['flag_count'] = (
        scoped['flag_zscore'].astype(int) +
        scoped['flag_iqr'].astype(int) +
        scoped['flag_drain'].astype(int)
    )
    scoped['is_suspicious'] = scoped['flag_count'] >= 2
    suspicious = scoped[scoped['is_suspicious']].copy()

    print("=== Anomaly Detection Summary (TRANSFER + CASH_OUT only) ===")
    print(f"Z-score flags (|z| > {THRESHOLDS['zscore']})           : {scoped['flag_zscore'].sum():,}")
    print(f"IQR flags (> Q3 + {THRESHOLDS['iqr_multiplier']}xIQR)  : {scoped['flag_iqr'].sum():,}")
    print(f"Drain-to-zero + large amount flags          : {scoped['flag_drain'].sum():,}")
    print(f"Missed by system (isFraud=1)                : {scoped['flag_missed'].sum():,}")
    print(f"\nTotal suspicious (2+ methods)               : {len(suspicious):,}")
    print(f"Of those, confirmed fraud                   : {suspicious['isFraud'].sum():,} ({suspicious['isFraud'].mean()*100:.2f}%)")

    suspicious.drop(columns=['zscore', 'flag_zscore', 'flag_iqr', 'flag_drain', 'flag_missed', 'flag_count', 'is_suspicious']).to_csv('flagged_transactions.csv', index=False)
    print("Saved flagged_transactions.csv")

    return suspicious


if __name__ == '__main__':
    from load_data import load_data
    df = load_data()
    detect_anomalies(df)
