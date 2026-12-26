# Blinkit Delivery SLA Diagnostic
## KPI Tree

### 1. Business Objective

Improve Blinkit's 10-minute delivery performance
across Mumbai and Bengaluru.

The goal is to identify delivery bottlenecks
and recommend operational improvements.

### 2. Primary KPI

On-Time Delivery Rate (%)

Formula:

On-Time Delivery Rate =
(Orders delivered within 10 minutes / Total valid orders) × 100

Current Result: 77.9025%

### 3. Supporting KPIs

#### Average Delivery Time

Measures the average time taken to deliver orders.

Current Result: 8.7362 minutes

#### Median Delivery Time

Measures the middle delivery time.

Current Result: 9 minutes

#### Strict On-Time Delivery Rate

Percentage of orders delivered in less than 10 minutes.

Current Result: 65.0905%

### 4. Operational Drivers

#### Rider Availability
- Metric: riders_per_open_order
- More available riders may reduce delivery delays.
- Owner: Fleet Operations Team

#### Delivery Distance
- Metric: distance_km
- Longer delivery distances may increase delivery time.
- Owner: Delivery Operations Team

#### Order Size
- Metric: items
- Larger orders may require more picking time.
- Owner: Store Operations Team

#### Product Category
- Metric: category
- Some categories may require more preparation time.
- Owner: Store Operations Team

#### Evening Demand
- Metric: evening_peak
- Increased demand during evening hours may cause delays.
- Owner: Capacity Planning Team

### 5. Performance Segments

Delivery performance will be analyzed by:

1. City
2. Cluster
3. Product category
4. Time band
5. Cluster and time-band combination

### 6. Guardrail Metrics

Guardrails help ensure operational improvements
do not create new problems.

- Rider availability
- Delivery distance
- Order coverage
- Data completeness
- Delivery time consistency

### 7. Data Quality Considerations

Original orders: 9060

Duplicate rows removed: 60

Missing delivery times removed: 266

Final analyzed orders: 8734

Orders with missing delivery times are excluded
from the on-time delivery KPI denominator.

### 8. Business Decision

The analysis will identify which clusters,
categories, and time periods contribute
most to delivery delays.

These findings will support recommendations
for improving Blinkit's delivery operations.