import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os


def generate_charts(df):
    """Generate and save charts for transaction data."""
    os.makedirs('charts', exist_ok=True)
    type_counts = df['type'].value_counts()

    # 1. Transaction type distribution
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(type_counts.index, type_counts.values, color='steelblue', edgecolor='white')
    ax.bar_label(bars, labels=[f'{v:,}' for v in type_counts.values], padding=4, fontsize=9)
    ax.set_title('Transaction Volume by Type', fontsize=14, fontweight='bold')
    ax.set_xlabel('Transaction Type')
    ax.set_ylabel('Count')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))
    plt.tight_layout()
    plt.savefig('charts/transaction_types.png', dpi=150)
    plt.close()

    # 2. Fraud vs non-fraud pie
    fig, ax = plt.subplots(figsize=(6, 6))
    fraud_counts = df['isFraud'].value_counts()
    ax.pie(
        fraud_counts.values,
        labels=['Non-Fraud', 'Fraud'],
        colors=['#4CAF50', '#F44336'],
        autopct='%1.3f%%',
        startangle=140,
        wedgeprops={'edgecolor': 'white', 'linewidth': 1.5}
    )
    ax.set_title('Fraud vs Non-Fraud Transactions', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('charts/fraud_pie.png', dpi=150)
    plt.close()

    # 3. Amount distribution with fraud overlay
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(df[df['isFraud'] == 0]['amount'], bins=60, color='steelblue', alpha=0.6, label='Non-Fraud', log=True)
    ax.hist(df[df['isFraud'] == 1]['amount'], bins=60, color='#F44336', alpha=0.8, label='Fraud', log=True)
    ax.set_title('Transaction Amount Distribution (log scale)', fontsize=14, fontweight='bold')
    ax.set_xlabel('Amount ($)')
    ax.set_ylabel('Count (log scale)')
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
    ax.legend()
    plt.tight_layout()
    plt.savefig('charts/amount_distribution.png', dpi=150)
    plt.close()

    # 4. Amount by type box plot
    fig, ax = plt.subplots(figsize=(9, 5))
    grouped = [df[df['type'] == t]['amount'].values for t in type_counts.index]
    bp = ax.boxplot(grouped, tick_labels=type_counts.index, patch_artist=True, showfliers=False)
    for patch, color in zip(bp['boxes'], ['#42A5F5', '#66BB6A', '#FFA726', '#AB47BC', '#EF5350']):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax.set_title('Transaction Amount by Type (outliers hidden)', fontsize=14, fontweight='bold')
    ax.set_xlabel('Transaction Type')
    ax.set_ylabel('Amount ($)')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
    plt.tight_layout()
    plt.savefig('charts/amount_by_type.png', dpi=150)
    plt.close()

    print("Charts saved to charts/")


if __name__ == '__main__':
    from load_data import load_data
    df = load_data()
    generate_charts(df)
