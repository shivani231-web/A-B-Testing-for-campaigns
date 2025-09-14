from src.data_loader import load_data
from src.analysis import run_ab_test
from src.visualize import plot_conversion_rates, plot_by_segment

# Step 1: Load data
df = load_data()
print(df.head())

# Step 2: Overall summary
summary = df.groupby("group")["converted"].agg(["sum", "count"])
print(summary)

success_A = summary.loc["A", "sum"]
n_A = summary.loc["A", "count"]
success_B = summary.loc["B", "sum"]
n_B = summary.loc["B", "count"]

# Step 3: Run hypothesis test
stat, pval = run_ab_test(success_A, n_A, success_B, n_B)
print("Z-stat:", stat)
print("P-value:", pval)

# Step 4: Conversion rates
pA = success_A / n_A
pB = success_B / n_B
print(f"Group A Conversion Rate: {pA:.4f}")
print(f"Group B Conversion Rate: {pB:.4f}")
print(f"Difference: {(pB - pA):.4f}")

# Step 5: Visualizations
plot_conversion_rates(pA, pB)
plot_by_segment(df, "device")
plot_by_segment(df, "country")
