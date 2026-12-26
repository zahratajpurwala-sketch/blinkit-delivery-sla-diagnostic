# Blinkit Delivery SLA Diagnostic

## Data Dictionary

### Project Overview

This project analyzes Blinkit's 10-minute delivery
performance across Mumbai and Bengaluru.

The dataset was generated using generate_data.py.

Original records: 9060

Duplicate records removed: 60

Missing delivery times removed after deduplication: 266

Final analyzed records: 8734

## Original Dataset Columns

| Column | Description | Units / Allowed Values | Responsible Team | Data Quality Risk |
|---|---|---|---|---|
| order_id | Unique identifier for each order | Integer | Data Engineering | Duplicate records |
| store_id | Identifier of the store processing the order | Integer | Store Operations | Incorrect store identifiers |
| cluster | Delivery service area | 6 standardized clusters | Delivery Operations | 17 spelling variations before cleaning |
| city | City where the order was placed | Mumbai, Bengaluru | Regional Operations | Incorrect city labels |
| category | Product category | 5 standardized categories | Category Management | 10 spelling variations before cleaning |
| order_ts | Date and time when order was placed | Timestamp | Data Engineering | Incorrect timestamp formatting |
| items | Number of products in an order | Count | Store Operations | Invalid item quantities |
| distance_km | Delivery distance | Kilometres | Delivery Operations | 42 distances above 10 km |
| riders_per_open_order | Rider availability compared with open orders | Ratio | Fleet Operations | Incorrect rider availability values |
| delivery_min | Total delivery time | Minutes | Delivery Operations | 266 missing values and 23 values above 90 minutes after deduplication |

## Data Cleaning Rules

1. Remove exact duplicate records.
2. Standardize delivery cluster names.
3. Standardize product category names.
4. Replace delivery times above 90 minutes
   with the median of valid delivery times.
5. Replace distances above 10 km
   with the median of valid distances.
6. Remove records with missing delivery times.
7. Create derived columns for KPI analysis.

## Data Cleaning Results

Original orders: 9060

Duplicates removed: 60

Records after deduplication: 9000

Missing delivery times removed: 266

Impossible delivery times corrected: 23

Impossible delivery distances corrected: 42

Median valid delivery time: 9.0 minutes

Median valid distance: 1.8 km

Final analyzed orders: 8734

## Derived Columns

The following seven columns were created:

- order_date: Date of the order.
- order_hour: Hour when the order was placed.
- band: Morning, Lunch, Afternoon, or Evening.
- on_time: 1 if delivery time <= 10 minutes, otherwise 0.
- on_time_strict: 1 if delivery time < 10 minutes, otherwise 0.
- fruits_veg: 1 for Fruits & Vegetables orders, otherwise 0.
- evening_peak: 1 for orders between 19:00 and 22:59, otherwise 0.

## Key Performance Indicators

Total analyzed orders: 8734

On-time delivery rate: 77.9025%

Strict on-time delivery rate: 65.0905%

Average delivery time: 8.7362 minutes

Median delivery time: 9.0 minutes

Mumbai orders: 4349

Bengaluru orders: 4385

Fruits & Vegetables orders: 1891

Evening peak orders: 2757

## Data Quality Notes

The original raw dataset is preserved.

All cleaning operations are performed using
the Python script code/part_a.py.

The cleaning process is reproducible.

Orders without delivery times are excluded
from delivery performance calculations.

The dataset is synthetic and is used
for educational business analytics.