import sys
sys.path.insert(0, ".")

from helpers import load_csv

# Step 1: Load the original Blinkit dataset
df = load_csv("data/orders_raw.csv")

# Step 2: Count total rows
raw_rows = len(df)

# Step 3: Display the result
print("BLINKIT DATASET")
print("Total rows:", raw_rows)

# Step 4: Show the first 5 orders
print("\nFirst 5 orders:")
print(df.head())

# STEP 4: Remove duplicate records

from helpers import drop_exact_duplicates

# Count rows before removing duplicates
rows_before = len(df)

# Remove exact duplicates
df = drop_exact_duplicates(df).copy()

# Count rows after removing duplicates
rows_after_dedupe = len(df)

# Calculate how many duplicates were removed
duplicate_rows = rows_before - rows_after_dedupe

# Display results
print("\nDUPLICATE CHECK")

print("Rows before:", rows_before)

print("Duplicate rows removed:", duplicate_rows)

print("Rows after:", rows_after_dedupe)


# STEP 5: Check data quality problems

from helpers import count_distinct

# Count missing delivery times
blank_delivery_min = int(
    df["delivery_min"].isna().sum()
)

# Count impossible delivery times
impossible_delivery = int(
    (df["delivery_min"] > 90).sum()
)

# Count impossible distances
impossible_distance = int(
    (df["distance_km"] > 10).sum()
)

# Count different cluster spellings
distinct_cluster_spellings_before = count_distinct(
    df["cluster"]
)

# Count different category spellings
distinct_category_spellings_before = count_distinct(
    df["category"]
)

# Display results
print("\nDATA QUALITY CHECK")

print("Missing delivery times:", blank_delivery_min)
print("Impossible delivery times:", impossible_delivery)
print("Impossible distances:", impossible_distance)
print("Cluster spellings:", distinct_cluster_spellings_before)
print("Category spellings:", distinct_category_spellings_before)


# STEP 6: Standardize cluster and category names

# Function to clean cluster names
def clean_cluster(value):

    value = value.strip().lower()

    cluster_mapping = {
        "andheri": "Andheri",
        "andheri w": "Andheri",
        "powai": "Powai",
        "thane": "Thane",
        "koramangala": "Koramangala",
        "kormangala": "Koramangala",
        "whitefield": "Whitefield",
        "white field": "Whitefield",
        "hsr": "HSR Layout",
        "hsr layout": "HSR Layout"
    }

    return cluster_mapping.get(value, value)


# Function to clean category names
def clean_category(value):

    value = value.strip().lower()

    value = value.replace(" and ", " & ")

    return value.title()


# Apply cleaning functions
df["cluster"] = df["cluster"].map(clean_cluster)

df["category"] = df["category"].map(clean_category)


# Count unique names after cleaning
distinct_cluster_after = count_distinct(df["cluster"])

distinct_category_after = count_distinct(df["category"])


# Display results
print("\nSTANDARDIZATION RESULTS")

print("Clusters after cleaning:", distinct_cluster_after)
print("Categories after cleaning:", distinct_category_after)

print("\nCleaned Cluster Names:")
print(df["cluster"].unique())

print("\nCleaned Category Names:")
print(df["category"].unique())



# STEP 7: Correct impossible values

# Calculate median from valid delivery times
median_valid_delivery = df.loc[
    df["delivery_min"] <= 90,
    "delivery_min"
].median()

# Calculate median from valid distances
median_valid_distance = df.loc[
    df["distance_km"] <= 10,
    "distance_km"
].median()

# Display medians
print("\nVALID MEDIANS")

print("Median valid delivery time:", median_valid_delivery)
print("Median valid distance:", median_valid_distance)


# Replace impossible delivery times
df.loc[
    df["delivery_min"] > 90,
    "delivery_min"
] = median_valid_delivery

# Replace impossible distances
df.loc[
    df["distance_km"] > 10,
    "distance_km"
] = median_valid_distance


# Verify corrections
print("\nAFTER CORRECTING IMPOSSIBLE VALUES")

print(
    "Delivery times above 90:",
    (df["delivery_min"] > 90).sum()
)

print(
    "Distances above 10:",
    (df["distance_km"] > 10).sum()
)

# STEP 8: Remove missing delivery times

# Count records before removing missing values
rows_before_missing = len(df)

# Remove orders with missing delivery times
df = df.dropna(subset=["delivery_min"]).copy()

# Count remaining records
rows_clean = len(df)

# Check remaining missing values
remaining_missing = df["delivery_min"].isna().sum()

# Check remaining impossible distances
remaining_bad_distance = (df["distance_km"] > 10).sum()

# Display results
print("\nFINAL CLEANING CHECK")

print("Rows before removing missing values:", rows_before_missing)

print("Rows after removing missing values:", rows_clean)

print("Missing delivery times remaining:", remaining_missing)

print("Impossible distances remaining:", remaining_bad_distance)



# STEP 9: Create derived columns

import pandas as pd

# 1. Extract order date
df["order_date"] = pd.to_datetime(
    df["order_ts"]
).dt.normalize()


# 2. Extract order hour
def get_order_hour(timestamp):
    return int(timestamp[11:13])

df["order_hour"] = df["order_ts"].map(get_order_hour)


# 3. Create time bands
def get_time_band(hour):

    if 6 <= hour <= 10:
        return "Morning"

    elif 11 <= hour <= 14:
        return "Lunch"

    elif 15 <= hour <= 18:
        return "Afternoon"

    elif 19 <= hour <= 22:
        return "Evening"

    return "Unknown"

df["band"] = df["order_hour"].map(get_time_band)


# 4. Create on-time delivery flag
df["on_time"] = (
    df["delivery_min"] <= 10
).astype(int)


# 5. Create strict on-time delivery flag
df["on_time_strict"] = (
    df["delivery_min"] < 10
).astype(int)


# 6. Identify Fruits & Vegetables orders
df["fruits_veg"] = (
    df["category"] == "Fruits & Vegetables"
).astype(int)


# 7. Identify evening peak orders
df["evening_peak"] = (
    df["band"] == "Evening"
).astype(int)


# Display results
print("\nDERIVED COLUMNS CREATED")

print("Total columns:", len(df.columns))

print("\nTime Bands:")
print(df["band"].value_counts())

print("\nOn-Time Orders:")
print(df["on_time"].sum())

print("\nStrict On-Time Orders:")
print(df["on_time_strict"].sum())

print("\nFruits & Vegetables Orders:")
print(df["fruits_veg"].sum())

print("\nEvening Peak Orders:")
print(df["evening_peak"].sum())

# STEP 10: Calculate Blinkit KPIs

# Total cleaned orders
rows_clean = len(df)

# On-time delivery percentage
on_time_pct = df["on_time"].mean() * 100

# Strict on-time delivery percentage
on_time_pct_strict = df["on_time_strict"].mean() * 100

# Average delivery time
mean_delivery_min = df["delivery_min"].mean()

# Median delivery time
median_delivery_min = df["delivery_min"].median()

# Number of unique order dates
distinct_order_dates = count_distinct(df["order_date"])

# Orders by city
orders_mumbai = int((df["city"] == "Mumbai").sum())

orders_bengaluru = int(
    (df["city"] == "Bengaluru").sum()
)

# Count category and evening orders
fruits_veg_orders = int(df["fruits_veg"].sum())

evening_peak_orders = int(df["evening_peak"].sum())


# Display KPI results
print("\nBLINKIT KPI RESULTS")

print("Clean orders:", rows_clean)

print("Unique order dates:", distinct_order_dates)

print("Mumbai orders:", orders_mumbai)

print("Bengaluru orders:", orders_bengaluru)

print("On-time delivery %:", round(on_time_pct, 4))

print("Strict on-time delivery %:", round(on_time_pct_strict, 4))

print("Average delivery time:", round(mean_delivery_min, 4))

print("Median delivery time:", round(median_delivery_min, 4))

print("Fruits & Vegetables orders:", fruits_veg_orders)

print("Evening peak orders:", evening_peak_orders)

# STEP 11: Create official Part A results file

import os
from helpers import fmt

# Make sure outputs folder exists
os.makedirs("outputs", exist_ok=True)

# Store all required results
results = {
    "raw_rows": raw_rows,
    "duplicate_rows": duplicate_rows,
    "rows_after_dedupe": rows_after_dedupe,
    "blank_delivery_min": blank_delivery_min,
    "impossible_delivery": impossible_delivery,
    "impossible_distance": impossible_distance,
    "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
    "distinct_category_spellings_before": distinct_category_spellings_before,
    "distinct_cluster_after": distinct_cluster_after,
    "distinct_category_after": distinct_category_after,
    "median_valid_delivery": median_valid_delivery,
    "median_valid_distance": median_valid_distance,
    "rows_clean": rows_clean,
    "distinct_order_dates": distinct_order_dates,
    "orders_mumbai": orders_mumbai,
    "orders_bengaluru": orders_bengaluru,
    "on_time_pct": on_time_pct,
    "on_time_pct_strict": on_time_pct_strict,
    "mean_delivery_min": mean_delivery_min,
    "median_delivery_min": median_delivery_min,
    "fruits_veg_orders": fruits_veg_orders,
    "evening_peak_orders": evening_peak_orders
}

# Write results to a text file
with open(
    "outputs/part_a_results.txt",
    "w",
    encoding="utf-8"
) as file:

    for key, value in results.items():
        file.write(f"{key} = {fmt(value)}\n")

print("\nPART A RESULTS FILE CREATED SUCCESSFULLY!")

# STEP 12: Verify dataset fingerprint

# Load the original raw dataset
raw_df = load_csv("data/orders_raw.csv")

# Calculate fingerprint values
fingerprint_rows = len(raw_df)

fingerprint_items = int(raw_df["items"].sum())

fingerprint_stores = int(raw_df["store_id"].sum())

# Display fingerprints
print("\nDATASET FINGERPRINT")

print("orders_raw.csv rows =", fingerprint_rows)

print("sum of items =", fingerprint_items)

print("sum of store_id =", fingerprint_stores)


# Save fingerprint file
with open(
    "outputs/fingerprint.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write(
        f"orders_raw.csv rows = {fingerprint_rows}\n"
    )

    file.write(
        f"sum of items = {fingerprint_items}\n"
    )

    file.write(
        f"sum of store_id = {fingerprint_stores}\n"
    )

print("\nFingerprint file created successfully!")
