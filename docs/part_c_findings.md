# Blinkit Delivery SLA Diagnostic

## Part C: Regression Analysis and Recommendations

### 1. Business Objective

Identify factors associated with delivery delays
and estimate the potential benefits of three
operational improvements.

The analysis uses 8,734 cleaned orders
across Mumbai and Bengaluru.

### 2. Regression Analysis

The initial regression model included:

1. Number of items
2. Delivery distance
3. Evening peak
4. Fruits & Vegetables category
5. Rider availability

The full model achieved an R-squared of 0.6792.

### 3. Multicollinearity

The correlation between rider availability
and evening peak was -0.9607.

This indicates strong multicollinearity.

Therefore, rider availability was excluded
from the final regression model.

The final model achieved an R-squared of 0.6790.

### 4. Final Regression Coefficients

| Predictor | Coefficient |
|---|---:|
| Items | 0.3472 |
| Distance (km) | 2.0674 |
| Evening peak | 2.5454 |
| Fruits & Vegetables | 1.5656 |

All four predictors have positive coefficients.

These coefficients describe statistical
associations, not proven causal effects.

### 5. Proposed Operational Improvements

Three possible interventions were evaluated.

| Rank | Intervention | Estimated Total Minutes Saved |
|---|---|---:|
| 1 | Reduce delivery radius by 0.5 km | 9028.5037 |
| 2 | Improve evening rider capacity | 7017.7456 |
| 3 | Improve Fruits & Vegetables picking | 2960.5123 |

These estimates cover the analyzed four-week
dataset and are based on regression coefficients.

They represent hypothetical savings rather
than guaranteed operational improvements.

### 6. Recommendation 1: Reduce Delivery Radius

Estimated savings: 9028.5037 minutes.

Reducing delivery distance by 0.5 km could
produce the largest modeled time saving.

However, a smaller delivery radius may
reduce customer coverage and order volume.

Recommended action:

Test a smaller delivery radius in selected
high-delay areas before wider implementation.

### 7. Recommendation 2: Improve Evening Capacity

Estimated savings: 7017.7456 minutes.

Evening orders are associated with longer
delivery times.

Andheri and Koramangala show particularly
poor evening delivery performance.

Recommended action:

Pilot additional rider capacity during
evening peak hours in these clusters.

Measure whether delivery times improve.

### 8. Recommendation 3: Improve Produce Picking

Estimated savings: 2960.5123 minutes.

Fruits & Vegetables orders have an
on-time delivery rate of 62.82%.

Recommended action:

Test improvements to produce picking,
packing and stock availability.

Measure preparation time and SLA changes.

### 9. Residual Analysis

Residual = Actual delivery time -
Predicted delivery time.

The highest average residual was:

Andheri: +0.9345 minutes.

Andheri was the only cluster with an
average residual above +0.5 minutes.

This suggests that the model does not
fully explain delivery performance
in this cluster.

Additional operational investigation
is recommended.

### 10. Limitations

1. The dataset is synthetic.
2. Regression does not establish causation.
3. The interventions assume modeled effects
   can be achieved operationally.
4. Reducing delivery radius could affect
   customer coverage.
5. Rider availability and evening peak
   are strongly correlated.
6. Unmeasured operational factors may
   affect delivery times.

### 11. Business Conclusion

The modeled savings rank the interventions
as follows:

1. Shorter delivery radius.
2. Improved evening rider capacity.
3. Faster Fruits & Vegetables picking.

A controlled pilot should validate these
estimates before operational changes
are implemented.

Andheri should receive particular attention
because it has both severe evening SLA
underperformance and the highest
average regression residual.


## 12. Proposed A/B Experiment

### Objective

Test whether reducing delivery radius by
0.5 km improves on-time delivery performance.

### Randomisation

Randomly assign eligible dark stores to
two groups.

### Control Group

Stores continue operating with their
existing delivery radius.

### Test Group

Stores reduce their delivery radius
by 0.5 km.

### Primary Metric

On-time delivery rate:

Orders delivered within 10 minutes
divided by total valid orders,
multiplied by 100.

### Hypotheses

H0: The test group's on-time delivery
rate is less than or equal to the
control group's rate.

H1: The test group's on-time delivery
rate is higher than the control group's rate.

### Significance Level

Alpha = 0.05.

### Guardrails

Monitor:

- Customer delivery coverage.
- Order volume.
- Missing delivery times.
- Strict on-time delivery rate.

### Important Limitation

Regression identifies associations,
not proven causal effects.

The estimated 9028.5037 minutes saved
must be validated through the experiment
before implementation.
