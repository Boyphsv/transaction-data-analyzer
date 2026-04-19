from load_data import load_data
from analyze import run_analysis
from detect_anomalies import detect_anomalies
from visualize import generate_charts

print("Loading data...")
df = load_data()

print("Running analysis...")
run_analysis(df)

print("Detecting anomalies...")
detect_anomalies(df)

print("Generating charts...")
generate_charts(df)

print("\nDone.")
