import pandas as pd


def run_analysis(df):
    """Analyze transaction data and print summary statistics."""
    print("=== Transaction Type Breakdown ===")
    type_counts = df['type'].value_counts()
    type_amounts = df.groupby('type')['amount'].mean().round(2)
    fraud_rate = df.groupby('type')['isFraud'].mean().mul(100).round(4)
    summary = pd.DataFrame({
        'count': type_counts,
        'avg_amount': type_amounts,
        'fraud_rate_%': fraud_rate
    })
    print(summary)

    print("\n=== Overall Stats ===")
    print(f"Total transactions : {len(df):,}")
    print(f"Total fraud cases  : {df['isFraud'].sum():,}")
    print(f"Fraud rate         : {df['isFraud'].mean() * 100:.4f}%")
    print(f"Avg transaction    : ${df['amount'].mean():,.2f}")
    print(f"Median transaction : ${df['amount'].median():,.2f}")
    print(f"Max transaction    : ${df['amount'].max():,.2f}")


if __name__ == '__main__':
    from load_data import load_data
    df = load_data()
    run_analysis(df)
