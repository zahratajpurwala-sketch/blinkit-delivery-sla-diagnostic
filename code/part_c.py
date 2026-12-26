# PART C: Regression Analysis

import sys
sys.path.insert(0, ".")

import runpy
from pathlib import Path

# Rebuild cleaned dataset using Part A
part_a = runpy.run_path(
    str(Path("code") / "part_a.py")
)

df = part_a["df"]

# Five candidate predictors
predictors = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg",
    "riders_per_open_order"
]

# Check cleaned dataset
print("\nPART C: REGRESSION ANALYSIS")

print("Total cleaned orders:", len(df))

print("\nPredictors:")
print(predictors)

print("\nFirst five rows:")
print(df[predictors].head())


# STEP 30: Check correlation between predictors

# Calculate correlation matrix
correlation_matrix = df[predictors].corr()

print("\nCORRELATION MATRIX")
print(correlation_matrix.round(4).to_string())

# Correlation between rider availability and evening peak
corr_riders_evening_peak = correlation_matrix.loc[
    "riders_per_open_order",
    "evening_peak"
]

# Correlation between number of items and distance
corr_items_distance = correlation_matrix.loc[
    "items",
    "distance_km"
]

print("\nIMPORTANT CORRELATIONS")

print(
    "Rider availability vs Evening Peak:",
    round(corr_riders_evening_peak, 4)
)

print(
    "Items vs Distance:",
    round(corr_items_distance, 4)
)

# Check for strong correlation
if abs(corr_riders_evening_peak) > 0.70:
    print("Strong correlation detected between riders and evening peak.")
else:
    print("No strong correlation between riders and evening peak.")

if abs(corr_items_distance) > 0.70:
    print("Strong correlation detected between items and distance.")
else:
    print("No strong correlation between items and distance.")



# STEP 31: Build full regression model

from helpers import ols_report

# Select all five predictors
X_full = df[predictors]

# Select delivery time as outcome
y = df["delivery_min"]

# Fit full regression model
full_table, full_model_r2, full_model_n = ols_report(
    X_full,
    y
)

# Extract important coefficients
full_model_coef_evening_peak = full_table.loc[
    "evening_peak",
    "coef"
]

full_model_coef_riders = full_table.loc[
    "riders_per_open_order",
    "coef"
]

# Display results
print("\nFULL REGRESSION MODEL")

print("\nRegression Coefficients:")
print(full_table.round(4).to_string())

print("\nModel R-squared:")
print(round(full_model_r2, 4))

print("\nTotal Observations:")
print(full_model_n)

print("\nEvening Peak Coefficient:")
print(round(full_model_coef_evening_peak, 4))

print("\nRider Availability Coefficient:")
print(round(full_model_coef_riders, 4))


# STEP 32: Build final regression model

# Select four predictors
final_predictors = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg"
]

# Prepare final model inputs
X_final = df[final_predictors]

# Fit final regression model
final_table, model_r2, model_n = ols_report(
    X_final,
    y
)

# Display results
print("\nFINAL REGRESSION MODEL")

print("\nRegression Coefficients:")
print(final_table.round(4).to_string())

print("\nFinal Model R-squared:")
print(round(model_r2, 4))

print("\nTotal Observations:")
print(model_n)

# Save regression table in required format
import os

os.makedirs("outputs", exist_ok=True)

regression_output = final_table.reset_index().rename(
    columns={"index": "term"}
)

regression_output.to_csv(
    "outputs/part_c_regression.csv",
    index=False,
    float_format="%.4f"
)

print("\nRegression CSV saved successfully!")

# STEP 33: Estimate minutes saved by three interventions

# Extract coefficients from the final regression model
coef_evening_peak = final_table.loc[
    "evening_peak", "coef"
]

coef_fruits_veg = final_table.loc[
    "fruits_veg", "coef"
]

coef_distance_km = final_table.loc[
    "distance_km", "coef"
]


# FIX 1: Improve evening rider capacity
evening_peak_orders = int(df["evening_peak"].sum())

evening_peak_capacity = (
    coef_evening_peak * evening_peak_orders
)


# FIX 2: Improve Fruits & Vegetables picking
fruits_veg_orders = int(df["fruits_veg"].sum())

fruits_veg_picking = (
    coef_fruits_veg * fruits_veg_orders
)


# FIX 3: Reduce delivery radius by 0.5 km
shorter_radius_0_5km = (
    coef_distance_km * 0.5 * model_n
)


# Collect all three fixes
fixes = {
    "evening_peak_capacity": evening_peak_capacity,
    "fruits_veg_picking": fruits_veg_picking,
    "shorter_radius_0_5km": shorter_radius_0_5km
}


# Rank fixes from highest to lowest minutes saved
ranked_fixes = sorted(
    fixes.items(),
    key=lambda item: item[1],
    reverse=True
)


# Display results
print("\nTHREE OPERATIONAL FIXES")

for rank, (fix_name, minutes_saved) in enumerate(
    ranked_fixes, start=1
):
    print(
        f"Rank {rank}: {fix_name} = "
        f"{minutes_saved:.4f} minutes saved"
    )


# STEP 34: Residual analysis

# Extract the regression coefficients
intercept = final_table.loc["intercept", "coef"]
coef_items = final_table.loc["items", "coef"]
coef_distance = final_table.loc["distance_km", "coef"]
coef_evening = final_table.loc["evening_peak", "coef"]
coef_fruits = final_table.loc["fruits_veg", "coef"]


# Predict delivery time for each order
def predict_delivery(row):

    prediction = (
        intercept
        + coef_items * row["items"]
        + coef_distance * row["distance_km"]
        + coef_evening * row["evening_peak"]
        + coef_fruits * row["fruits_veg"]
    )

    return prediction


df["predicted_delivery"] = df.apply(
    predict_delivery,
    axis=1
)


# Calculate residuals
df["residual"] = (
    df["delivery_min"] - df["predicted_delivery"]
)


# Calculate average residual by cluster
residual_summary = df.groupby(
    "cluster"
)["residual"].mean().reset_index()

# Sort highest residual first
residual_summary = residual_summary.sort_values(
    by="residual",
    ascending=False
)

# Display results
print("\nRESIDUAL ANALYSIS BY CLUSTER")

print(
    residual_summary.to_string(
        index=False,
        float_format=lambda x: f"{x:.4f}"
    )
)


# Identify clusters with residual above +0.5 minutes
flagged_clusters = residual_summary[
    residual_summary["residual"] > 0.5
]["cluster"].tolist()

print("\nCLUSTERS WITH RESIDUAL ABOVE +0.5")

print(flagged_clusters)


# Identify highest residual cluster
top_residual = residual_summary.iloc[0]

print("\nHIGHEST RESIDUAL CLUSTER")

print("Cluster:", top_residual["cluster"])

print(
    "Average residual:",
    round(top_residual["residual"], 4)
)


# Save official residual table
residual_summary.to_csv(
    "outputs/part_c_residual_by_cluster.csv",
    index=False,
    float_format="%.4f"
)

print("\nResidual CSV saved successfully!")


  # STEP 35: Create official Part C results

import os
from helpers import fmt

os.makedirs("outputs", exist_ok=True)

# Get final model coefficients and p-values
coef_intercept = final_table.loc["intercept", "coef"]
p_intercept = final_table.loc["intercept", "p_value"]

coef_items = final_table.loc["items", "coef"]
p_items = final_table.loc["items", "p_value"]

coef_distance_km = final_table.loc["distance_km", "coef"]
p_distance_km = final_table.loc["distance_km", "p_value"]

coef_evening_peak = final_table.loc["evening_peak", "coef"]
p_evening_peak = final_table.loc["evening_peak", "p_value"]

coef_fruits_veg = final_table.loc["fruits_veg", "coef"]
p_fruits_veg = final_table.loc["fruits_veg", "p_value"]


# Rank fixes from highest to lowest savings
fixes = {
    "evening_peak_capacity": evening_peak_capacity,
    "fruits_veg_picking": fruits_veg_picking,
    "shorter_radius_0_5km": shorter_radius_0_5km
}

ranked_fixes = sorted(
    fixes.items(),
    key=lambda item: item[1],
    reverse=True
)


# Format flagged cluster names
if flagged_clusters:
    clusters_flagged = "; ".join(
        sorted(flagged_clusters)
    )
else:
    clusters_flagged = "none"


# Collect all 26 required results
results_c = {
    "corr_riders_evening_peak": corr_riders_evening_peak,
    "corr_items_distance": corr_items_distance,

    "full_model_r2": full_model_r2,
    "full_model_coef_evening_peak": full_model_coef_evening_peak,
    "full_model_coef_riders": full_model_coef_riders,

    "model_n": int(model_n),
    "model_r2": model_r2,

    "coef_intercept": coef_intercept,
    "p_intercept": p_intercept,

    "coef_items": coef_items,
    "p_items": p_items,

    "coef_distance_km": coef_distance_km,
    "p_distance_km": p_distance_km,

    "coef_evening_peak": coef_evening_peak,
    "p_evening_peak": p_evening_peak,

    "coef_fruits_veg": coef_fruits_veg,
    "p_fruits_veg": p_fruits_veg,

    "fix_rank_1": ranked_fixes[0][0],
    "fix_rank_1_minutes_saved": ranked_fixes[0][1],

    "fix_rank_2": ranked_fixes[1][0],
    "fix_rank_2_minutes_saved": ranked_fixes[1][1],

    "fix_rank_3": ranked_fixes[2][0],
    "fix_rank_3_minutes_saved": ranked_fixes[2][1],

    "clusters_flagged_residual_gt_0_5": clusters_flagged,

    "top_residual_cluster": top_residual["cluster"],
    "top_residual_cluster_mean": top_residual["residual"]
}


# Save official results file
with open(
    "outputs/part_c_results.txt",
    "w",
    encoding="utf-8"
) as file:

    for key, value in results_c.items():
        file.write(f"{key} = {fmt(value)}\n")


# Display confirmation
print("\nOFFICIAL PART C RESULTS CREATED!")

print("Total results:", len(results_c))

print("\nTop three fixes:")

for rank, (fix_name, minutes_saved) in enumerate(
    ranked_fixes, start=1
):
    print(
        f"{rank}. {fix_name}: "
        f"{minutes_saved:.4f} minutes"
    )

print("\nFlagged clusters:", clusters_flagged)
