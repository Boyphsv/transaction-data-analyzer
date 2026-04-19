import pandas as pd


def load_data(filepath='transactions.csv'):
    """Load the transactions CSV and return a DataFrame."""
    try:
        df = pd.read_csv(filepath)
        print("Data loaded successfully.")
    except FileNotFoundError:
        print(f"Error: {filepath} not found. Please download the dataset from Kaggle.")
        exit(1)
    except Exception as e:
        print(f"Error loading data: {e}")
        exit(1)

    # Show the first 5 rows
    print(df.head())

    # Show basic info — column names, data types, row count
    print(df.info())

    # Show basic statistics — min, max, average
    print(df.describe())

    return df


if __name__ == '__main__':
    load_data()
