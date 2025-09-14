import matplotlib.pyplot as plt
import seaborn as sns

def plot_conversion_rates(pA, pB):
    groups = ["Group A (Control)", "Group B (Treatment)"]
    rates = [pA, pB]

    plt.bar(groups, rates, color=["skyblue", "orange"])
    plt.ylabel("Conversion Rate")
    plt.title("Overall A/B Test Results")
    plt.show()

def plot_by_segment(df, segment_col):
    conversion_rates = df.groupby(["group", segment_col])["converted"].mean().reset_index()

    plt.figure(figsize=(8,5))
    sns.barplot(x=segment_col, y="converted", hue="group", data=conversion_rates)
    plt.ylabel("Conversion Rate")
    plt.title(f"A/B Conversion Rates by {segment_col.capitalize()}")
    plt.show()
