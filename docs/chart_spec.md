# Blinkit Delivery SLA Diagnostic

## Part D: Chart Specifications

### Purpose

These three charts communicate the main
delivery performance problems and
recommended operational improvements.

All values come from the synthetic
Blinkit capstone dataset.

No chart images are submitted.

---

## Chart 1: Worst Delivery Bottlenecks

### Business Question

Which cluster and time-band combinations
have the lowest on-time delivery rates?

### Chart Type

Horizontal bar chart.

Rule: Comparison.

A bar chart is appropriate because
we are comparing different categories.

### Axes

X-axis: On-time delivery rate (%).

Y-axis: Cluster and time-band combination.

### Baseline

The X-axis starts at zero.

This prevents exaggerating differences
between the bars.

### Colours

Use a colour-blind-friendly palette.

Use darker orange for lower on-time rates
and lighter orange for higher rates.

Avoid rainbow colours.

### Data Table

| Cluster and Time Band | On-Time Rate (%) |
|---|---:|
| Andheri - Evening | 8.2627 |
| Koramangala - Evening | 30.5785 |
| Whitefield - Lunch | 51.4986 |
| Powai - Evening | 70.1717 |

Source: outputs/part_b_cell_table.csv

---

## Chart 2: Delivery Performance by Time Band

### Business Question

Which time band has the greatest
delivery performance problem?

### Chart Type

Vertical bar chart.

Rule: Comparison.

This chart compares on-time performance
across the four daily time bands.

### Axes

X-axis: Time band.

Y-axis: On-time delivery rate (%).

### Baseline

The Y-axis starts at zero.

A truncated bar-chart axis could
exaggerate differences.

### Colours

Use one consistent blue hue.

Use a darker shade for the
lowest-performing time band.

Avoid rainbow colours.

### Data Table

| Time Band | On-Time Rate (%) |
|---|---:|
| Evening | 54.23 |
| Lunch | 84.64 |
| Morning | 91.22 |
| Afternoon | 91.57 |

Source: outputs/part_b_band_table.csv

---

## Chart 3: Estimated Minutes Saved by Intervention

### Business Question

Which operational improvement has
the largest modeled time-saving benefit?

### Chart Type

Horizontal bar chart.

Rule: Comparison.

The chart compares the estimated
total minutes saved by three interventions.

### Axes

X-axis: Estimated minutes saved
over four weeks.

Y-axis: Operational intervention.

### Baseline

The X-axis starts at zero.

This prevents exaggerating
the differences in modeled savings.

### Colours

Use a colour-blind-friendly
single-hue green palette.

Use darker green for larger
estimated savings.

Avoid rainbow colours.

### Data Table

| Intervention | Estimated Minutes Saved |
|---|---:|
| Shorter delivery radius by 0.5 km | 9028.5037 |
| Improve evening rider capacity | 7017.7456 |
| Improve Fruits & Vegetables picking | 2960.5123 |

Source: outputs/part_c_results.txt

These are model-based estimates,
not guaranteed operational savings.

---

## Dashboard Layout

Use a tiled dashboard layout rather
than floating charts.

Place the worst delivery bottlenecks
chart at the top-left because it
identifies where the problem occurs.

Place delivery performance by time
band at the top-right to show
when delays are most common.

Place estimated minutes saved by
intervention across the bottom
to support operational decisions.

The bottleneck chart should act
as a filter for the time-band chart.

Allow the reader to filter by
city and cluster.

Use consistent colours and
clear labels across all charts.

The dashboard should communicate
where delays occur, when they
occur, and which fixes may help.

No dashboard image is required
for submission.