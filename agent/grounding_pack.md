# Blinkit Delivery SLA Diagnostic

## AI Grounding Pack

### Purpose

This grounding pack provides verified
business facts and decision rules for
the Blinkit Delivery SLA Insight Assistant.

The assistant must use these facts
when answering questions about
delivery performance.

The dataset is synthetic and does not
represent Blinkit's actual operations.

## 1. Verified Business Facts

### Fact 1: Cleaned Orders

Value: 8734 orders

Source: outputs/part_a_results.txt

### Fact 2: On-Time Delivery Rate

Value: 77.9025%

Definition: Delivery within 10 minutes
or less.

Source: outputs/part_a_results.txt

### Fact 3: Strict On-Time Delivery Rate

Value: 65.0905%

Definition: Delivery in less than
10 minutes.

Source: outputs/part_a_results.txt

### Fact 4: Average Delivery Time

Value: 8.7362 minutes

Source: outputs/part_a_results.txt

### Fact 5: Worst Delivery Cluster

Value: Andheri

On-time delivery rate: 64.94%

Source: outputs/part_b_results.txt

### Fact 6: Worst Time Band

Value: Evening

On-time delivery rate: 54.23%

Source: outputs/part_b_results.txt

### Fact 7: Worst Product Category

Value: Fruits & Vegetables

On-time delivery rate: 62.82%

Source: outputs/part_b_results.txt

### Fact 8: Worst Cluster and Time Combination

Value: Andheri | Evening

Orders: 472

On-time delivery rate: 8.2627%

Source: outputs/part_b_cell_table.csv

### Fact 9: Second-Worst Combination

Value: Koramangala | Evening

On-time delivery rate: 30.5785%

Source: outputs/part_b_results.txt

### Fact 10: Third-Worst Combination

Value: Whitefield | Lunch

On-time delivery rate: 51.4986%

Source: outputs/part_b_results.txt

### Fact 11: Statistical Test

Bottleneck versus other orders:

One-tailed p-value: 0.0000

Decision: Reject H0 at alpha = 0.05.

Source: outputs/part_b_results.txt

### Fact 12: Final Regression Model

R-squared: 0.6790
