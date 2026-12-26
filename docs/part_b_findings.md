# Blinkit Delivery SLA Diagnostic

## Part B: Bottleneck Diagnosis and Statistical Testing

### 1. Business Objective

The objective of this analysis is to identify
where Blinkit's 10-minute delivery promise
is breaking across Mumbai and Bengaluru.

The analysis uses 8,734 cleaned delivery
records across 28 days.

### 2. Top Three Delivery Bottlenecks

The three worst-performing cluster and
time-band combinations are:

| Rank | Cluster and Time | Orders | On-Time Rate |
|---|---|---:|---:|
| 1 | Andheri - Evening | 472 | 8.2627% |
| 2 | Koramangala - Evening | 484 | 30.5785% |
| 3 | Whitefield - Lunch | 367 | 51.4986% |

These three combinations contain 1,323 orders.

The fourth-worst combination is
Powai - Evening, with an on-time rate
of 70.1717%.

The difference between the third and
fourth combinations is:

70.1717 - 51.4986 = 18.6731 percentage points.

This demonstrates that the three worst
combinations perform substantially worse
than the fourth-ranked combination.

### 3. Lowest-Performing Segments

#### Worst Time Band

Evening is the worst-performing time band.

On-time delivery rate: 54.23%.

This indicates that delivery delays are
particularly common during evening hours.

#### Worst Product Category

Fruits & Vegetables is the
worst-performing product category.

On-time delivery rate: 62.82%.

Additional picking and packing requirements
are possible explanations, but the data
does not establish these as causes.

#### Worst Delivery Cluster

Andheri is the worst-performing cluster.

On-time delivery rate: 64.94%.

However, its overall cluster average hides
a much more serious problem.

Andheri evening deliveries have an on-time
rate of only 8.2627%.

This shows why cluster and time-band
combinations are more informative than
cluster averages alone.

### 4. SLA Boundary Definition

Blinkit's primary SLA counts an order
as on time when:

delivery_min <= 10

The strict definition counts an order
as on time when:

delivery_min < 10

Overall on-time delivery rate: 77.9025%.

Strict on-time delivery rate: 65.0905%.

The difference is:

77.9025 - 65.0905 = 12.8120 percentage points.

Orders delivered in exactly 10 minutes
count as on time under the primary SLA,
but not under the strict definition.

Therefore, the SLA boundary must always
be clearly documented.

### 5. Statistical Test 1: Bottlenecks vs Others

A one-tailed Welch's t-test was performed.

Group A contains orders outside the
three worst-performing combinations.

Group B contains orders inside them.

H0: Mean delivery time outside bottlenecks
is greater than or equal to mean delivery
time inside bottlenecks.

H1: Mean delivery time outside bottlenecks
is lower than mean delivery time
inside bottlenecks.

Significance level (alpha): 0.05.

Mean outside bottlenecks: 8.1374 minutes.

Mean inside bottlenecks: 12.0907 minutes.

T-statistic: -52.8482.

Degrees of freedom: 1676.2445.

The recorded one-tailed p-value is 0.0000.

Decision: Reject H0.

There is strong statistical evidence that
orders outside the selected bottlenecks
have lower mean delivery times.

However, these three combinations were
selected because they already appeared
to perform worst in the same dataset.

This selection can overstate the strength
of the statistical evidence.

A Type I error would mean incorrectly
concluding that deliveries outside the
bottlenecks are faster when the proposed
difference does not exist.

### 6. Statistical Test 2: Thane vs Powai

A second one-tailed Welch's t-test
compared Thane and Powai.

H0: Thane's mean delivery time is greater
than or equal to Powai's mean delivery time.

H1: Thane's mean delivery time is lower
than Powai's mean delivery time.

Significance level (alpha): 0.05.

Thane mean delivery time: 8.2602 minutes.

Powai mean delivery time: 8.3104 minutes.

T-statistic: -0.6139.

Degrees of freedom: 2882.7790.

One-tailed p-value: 0.2697.

Decision: Fail to reject H0.

The evidence is insufficient to conclude
that Thane is faster than Powai.

Failing to reject H0 does not prove that
both clusters have equal delivery times.

A Type II error would mean failing to
detect a real improvement in Thane's
average delivery time compared with Powai.

### 7. Correlation vs Causation

These findings identify where delivery
performance is weak, but they do not
prove why delivery delays occur.

For example, unmeasured store staffing
levels could influence delivery times.

The observed patterns show associations,
not proven causal relationships.

### 8. Business Conclusion

The highest-priority operational
investigation areas are:

1. Andheri during evening hours.
2. Koramangala during evening hours.
3. Whitefield during lunch hours.

These areas show the weakest on-time
delivery performance in the analysis.

Further investigation using regression
and operational evidence is required
before recommending specific fixes.
