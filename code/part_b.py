# PART B: Blinkit Delivery Bottleneck Analysis

import sys
sys.path.insert(0, ".")

from pathlib import Path
import runpy

# Run Part A to prepare the cleaned dataset
part_a = runpy.run_path(
    str(Path("code") / "part_a.py")
)

df = part_a["df"]

print("\nPART B: BOTTLENECK ANALYSIS")
print("Total cleaned orders:", len(df))

print("\nAvailable columns:")
print(df.columns.tolist())

print("\nFirst 5 cleaned orders:")
print(df.head())

# STEP 17: Analyze delivery performance by cluster

cluster_summary = df.groupby("cluster").agg(
    total_orders=("order_id", "count"),
    average_delivery_time=("delivery_min", "mean"),
    on_time_rate=("on_time", "mean")
).reset_index()

# Convert on-time rate into percentage
cluster_summary["on_time_rate"] *= 100

# Sort from lowest on-time rate to highest
cluster_summary = cluster_summary.sort_values(
    by="on_time_rate",
    ascending=True
)

# Round values for easy reading
cluster_summary["average_delivery_time"] = (
    cluster_summary["average_delivery_time"].round(2)
)

cluster_summary["on_time_rate"] = (
    cluster_summary["on_time_rate"].round(2)
)

# Display results
print("\nCLUSTER DELIVERY PERFORMANCE")
print(cluster_summary.to_string(index=False))

# Identify worst-performing cluster
worst_cluster = cluster_summary.iloc[0]

print("\nWORST-PERFORMING CLUSTER")
print("Cluster:", worst_cluster["cluster"])
print("Total orders:", worst_cluster["total_orders"])
print(
    "Average delivery time:",
    worst_cluster["average_delivery_time"]
)
print(
    "On-time delivery rate:",
    worst_cluster["on_time_rate"], "%"
)


# STEP 18: Analyze delivery performance by category

category_summary = df.groupby("category").agg(
    total_orders=("order_id", "count"),
    average_delivery_time=("delivery_min", "mean"),
    on_time_rate=("on_time", "mean")
).reset_index()

# Convert on-time rate into percentage
category_summary["on_time_rate"] *= 100

# Sort from lowest on-time rate
category_summary = category_summary.sort_values(
    by="on_time_rate",
    ascending=True
)

# Round results
category_summary["average_delivery_time"] = (
    category_summary["average_delivery_time"].round(2)
)

category_summary["on_time_rate"] = (
    category_summary["on_time_rate"].round(2)
)

# Display results
print("\nCATEGORY DELIVERY PERFORMANCE")
print(category_summary.to_string(index=False))

# Identify worst category
worst_category = category_summary.iloc[0]

print("\nWORST-PERFORMING CATEGORY")
print("Category:", worst_category["category"])
print("Total orders:", worst_category["total_orders"])
print(
    "Average delivery time:",
    worst_category["average_delivery_time"]
)
print(
    "On-time delivery rate:",
    worst_category["on_time_rate"], "%"
)


# STEP 19: Analyze delivery performance by time band

band_summary = df.groupby("band").agg(
    total_orders=("order_id", "count"),
    average_delivery_time=("delivery_min", "mean"),
    on_time_rate=("on_time", "mean")
).reset_index()

# Convert on-time rate to percentage
band_summary["on_time_rate"] *= 100

# Sort by lowest on-time rate
band_summary = band_summary.sort_values(
    by="on_time_rate",
    ascending=True
)

# Round values
band_summary["average_delivery_time"] = (
    band_summary["average_delivery_time"].round(2)
)

band_summary["on_time_rate"] = (
    band_summary["on_time_rate"].round(2)
)

# Display results
print("\nTIME BAND DELIVERY PERFORMANCE")
print(band_summary.to_string(index=False))

# Identify worst-performing time band
worst_band = band_summary.iloc[0]

print("\nWORST-PERFORMING TIME BAND")
print("Time band:", worst_band["band"])
print("Total orders:", worst_band["total_orders"])
print(
    "Average delivery time:",
    worst_band["average_delivery_time"]
)
print(
    "On-time delivery rate:",
    worst_band["on_time_rate"], "%"
)


# STEP 20: Analyze cluster and time-band combinations

cluster_band_summary = df.groupby(
    ["cluster", "band"]
).agg(
    total_orders=("order_id", "count"),
    average_delivery_time=("delivery_min", "mean"),
    on_time_rate=("on_time", "mean")
).reset_index()

# Convert on-time rate into percentage
cluster_band_summary["on_time_rate"] *= 100

# Sort by lowest on-time delivery rate
cluster_band_summary = cluster_band_summary.sort_values(
    by="on_time_rate",
    ascending=True
)

# Round results
cluster_band_summary["average_delivery_time"] = (
    cluster_band_summary["average_delivery_time"].round(2)
)

cluster_band_summary["on_time_rate"] = (
    cluster_band_summary["on_time_rate"].round(2)
)

# Display results
print("\nCLUSTER + TIME BAND PERFORMANCE")
print(cluster_band_summary.to_string(index=False))

# Identify worst-performing cluster and time band
worst_combination = cluster_band_summary.iloc[0]

print("\nWORST CLUSTER + TIME BAND")

print("Cluster:", worst_combination["cluster"])
print("Time band:", worst_combination["band"])
print("Total orders:", worst_combination["total_orders"])

print(
    "Average delivery time:",
    worst_combination["average_delivery_time"]
)

print(
    "On-time delivery rate:",
    worst_combination["on_time_rate"], "%"
)


# STEP 21: Welch's t-test

from scipy.stats import ttest_ind

# Group 1: Andheri evening orders
andheri_evening = df[
    (df["cluster"] == "Andheri") &
    (df["band"] == "Evening")
]["delivery_min"]

# Group 2: All other orders
other_orders = df[
    ~(
        (df["cluster"] == "Andheri") &
        (df["band"] == "Evening")
    )
]["delivery_min"]

# Run Welch's t-test
t_stat, p_value = ttest_ind(
    andheri_evening,
    other_orders,
    equal_var=False
)

# Display results
print("\nWELCH T-TEST RESULTS")

print("Andheri evening orders:", len(andheri_evening))
print("Other orders:", len(other_orders))

print(
    "Andheri evening average:",
    round(andheri_evening.mean(), 4)
)

print(
    "Other orders average:",
    round(other_orders.mean(), 4)
)

print("T-statistic:", round(t_stat, 4))
print("P-value:", p_value)

# Interpret the result
if p_value < 0.05:
    print("Result: Statistically significant difference")
else:
    print("Result: No statistically significant difference detected")


# STEP 22: Thane vs Powai comparison

# Select Thane orders
thane_orders = df[
    df["cluster"] == "Thane"
]["delivery_min"]

# Select Powai orders
powai_orders = df[
    df["cluster"] == "Powai"
]["delivery_min"]

# Perform Welch's t-test
t_stat_control, p_value_control = ttest_ind(
    thane_orders,
    powai_orders,
    equal_var=False
)

# Display results
print("\nTHANE VS POWAI COMPARISON")

print("Thane orders:", len(thane_orders))
print("Powai orders:", len(powai_orders))

print("Thane average:", round(thane_orders.mean(), 4))
print("Powai average:", round(powai_orders.mean(), 4))

print("Difference:", round(
    thane_orders.mean() - powai_orders.mean(), 4
))

print("T-statistic:", round(t_stat_control, 4))
print("P-value:", p_value_control)

if p_value_control < 0.05:
    print("Statistically significant difference")
else:
    print("No statistically significant difference detected")



# STEP 23: Save Part B analysis results

import os

# Create outputs folder if needed
os.makedirs("outputs", exist_ok=True)

# Save cluster analysis
cluster_summary.to_csv(
    "outputs/cluster_summary.csv",
    index=False
)

# Save category analysis
category_summary.to_csv(
    "outputs/category_summary.csv",
    index=False
)

# Save time band analysis
band_summary.to_csv(
    "outputs/band_summary.csv",
    index=False
)

# Save cluster + time band analysis
cluster_band_summary.to_csv(
    "outputs/cluster_band_summary.csv",
    index=False
)

# Save statistical test results
with open(
    "outputs/statistical_tests.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("BLINKIT STATISTICAL TEST RESULTS\n\n")

    file.write("Test 1: Andheri Evening vs Other Orders\n")
    file.write(f"T-statistic: {t_stat:.4f}\n")
    file.write(f"P-value: {p_value}\n\n")

    file.write("Test 2: Thane vs Powai\n")
    file.write(f"T-statistic: {t_stat_control:.4f}\n")
    file.write(f"P-value: {p_value_control}\n")

print("\nPART B RESULTS SAVED SUCCESSFULLY!")


# STEP 24: Find the top 3 delivery bottlenecks

# Create the official combined cell name
df["cell"] = df["cluster"] + " | " + df["band"]

# Count orders and calculate performance
cell_table = df.groupby("cell").agg(
    orders=("order_id", "count"),
    on_time_pct=("on_time", "mean"),
    mean_delivery_min=("delivery_min", "mean")
).reset_index()

# Convert to percentage
cell_table["on_time_pct"] *= 100

# Keep combinations with at least 150 orders
cell_table = cell_table[
    cell_table["orders"] >= 150
].copy()

# Sort from worst to best
cell_table = cell_table.sort_values(
    by=["on_time_pct", "cell"],
    ascending=[True, True]
)

# Display top 4
print("\nTOP 4 DELIVERY BOTTLENECKS")

print(
    cell_table.head(4).to_string(
        index=False,
        float_format=lambda x: f"{x:.4f}"
    )
)

# Count orders in the worst 3 cells
top_3_cells = cell_table.head(3)["cell"]

bottleneck_orders = df[
    df["cell"].isin(top_3_cells)
].shape[0]

print("\nOrders in top 3 bottlenecks:")
print(bottleneck_orders)


# STEP 25: Official bottleneck statistical test

from helpers import welch_test

# Group A: Orders outside the top 3 bottlenecks
group_a = df[
    ~df["cell"].isin(top_3_cells)
]["delivery_min"]

# Group B: Orders inside the top 3 bottlenecks
group_b = df[
    df["cell"].isin(top_3_cells)
]["delivery_min"]

# Run the official one-tailed Welch test
test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p_one_tail = welch_test(
    group_a,
    group_b
)

# Check statistical significance
test1_reject_h0 = test1_p_one_tail < 0.05

# Display results
print("\nOFFICIAL BOTTLENECK TEST")

print("Orders outside bottlenecks:", len(group_a))
print("Orders inside bottlenecks:", len(group_b))

print("Mean outside:", round(test1_mean_a, 4))
print("Mean inside:", round(test1_mean_b, 4))

print("T-statistic:", round(test1_t, 4))
print("Degrees of freedom:", round(test1_df, 4))
print("One-tailed p-value:", test1_p_one_tail)

print(
    "Reject H0:",
    "yes" if test1_reject_h0 else "no"
)


# STEP 26: Official Thane vs Powai statistical test

# Group A: Thane orders
thane_group = df[
    df["cluster"] == "Thane"
]["delivery_min"]

# Group B: Powai orders
powai_group = df[
    df["cluster"] == "Powai"
]["delivery_min"]

# Run the official one-tailed Welch test
test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p_one_tail = welch_test(
    thane_group,
    powai_group
)

# Check statistical significance
test2_reject_h0 = test2_p_one_tail < 0.05

# Display results
print("\nOFFICIAL THANE VS POWAI TEST")

print("Thane orders:", len(thane_group))
print("Powai orders:", len(powai_group))

print("Thane average:", round(test2_mean_a, 4))
print("Powai average:", round(test2_mean_b, 4))

print("T-statistic:", round(test2_t, 4))
print("Degrees of freedom:", round(test2_df, 4))
print("One-tailed p-value:", round(test2_p_one_tail, 4))

print(
    "Reject H0:",
    "yes" if test2_reject_h0 else "no"
)


# STEP 27: Create official Part B outputs

import os
from helpers import fmt

os.makedirs("outputs", exist_ok=True)

# Create a function for official summary tables
def make_summary(group_column):

    table = df.groupby(group_column).agg(
        orders=("order_id", "count"),
        on_time_pct=("on_time", "mean"),
        mean_delivery_min=("delivery_min", "mean")
    ).reset_index()

    table["on_time_pct"] *= 100

    return table.sort_values(
        by="on_time_pct",
        ascending=True
    )


# Create official tables
official_cell = make_summary("cell")

official_cell = official_cell[
    official_cell["orders"] >= 150
].copy()

official_band = make_summary("band")
official_category = make_summary("category")
official_cluster = make_summary("cluster")


# Save official CSV files
official_cell.to_csv(
    "outputs/part_b_cell_table.csv",
    index=False,
    float_format="%.4f"
)

official_band.to_csv(
    "outputs/part_b_band_table.csv",
    index=False,
    float_format="%.4f"
)

official_category.to_csv(
    "outputs/part_b_category_table.csv",
    index=False,
    float_format="%.4f"
)

official_cluster.to_csv(
    "outputs/part_b_cluster_table.csv",
    index=False,
    float_format="%.4f"
)


# Identify the top four bottlenecks
top_four = official_cell.head(4)

# Create the official results dictionary
results_b = {
    "cells_with_150_or_more": len(official_cell),

    "bottleneck_1": top_four.iloc[0]["cell"],
    "bottleneck_1_on_time_pct": top_four.iloc[0]["on_time_pct"],

    "bottleneck_2": top_four.iloc[1]["cell"],
    "bottleneck_2_on_time_pct": top_four.iloc[1]["on_time_pct"],

    "bottleneck_3": top_four.iloc[2]["cell"],
    "bottleneck_3_on_time_pct": top_four.iloc[2]["on_time_pct"],

    "fourth_lowest_cell": top_four.iloc[3]["cell"],
    "fourth_lowest_on_time_pct": top_four.iloc[3]["on_time_pct"],

    "lowest_band": official_band.iloc[0]["band"],
    "lowest_band_on_time_pct": official_band.iloc[0]["on_time_pct"],

    "lowest_category": official_category.iloc[0]["category"],
    "lowest_category_on_time_pct": official_category.iloc[0]["on_time_pct"],

    "lowest_cluster": official_cluster.iloc[0]["cluster"],
    "lowest_cluster_on_time_pct": official_cluster.iloc[0]["on_time_pct"],

    "bottleneck_orders": int(bottleneck_orders),

    "test1_mean_a": test1_mean_a,
    "test1_mean_b": test1_mean_b,
    "test1_t": test1_t,
    "test1_df": test1_df,
    "test1_p_one_tail": test1_p_one_tail,
    "test1_reject_h0": test1_reject_h0,

    "test2_mean_a": test2_mean_a,
    "test2_mean_b": test2_mean_b,
    "test2_t": test2_t,
    "test2_df": test2_df,
    "test2_p_one_tail": test2_p_one_tail,
    "test2_reject_h0": test2_reject_h0
}


# Save official results file
with open(
    "outputs/part_b_results.txt",
    "w",
    encoding="utf-8"
) as file:

    for key, value in results_b.items():
        file.write(f"{key} = {fmt(value)}\n")


print("\nOFFICIAL PART B FILES CREATED!")
print("Number of results:", len(results_b))
print("Number of cells:", len(official_cell))
