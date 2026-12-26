# Blinkit Delivery SLA Diagnostic
## Executive Memo

**To:** Regional Operations Director
**From:** Operations Analytics Team
**Date:** 25 December 2026
**Subject:** Improving Blinkit's 10-Minute Delivery Performance

### Problem

Across 8,734 cleaned orders, Blinkit's
on-time delivery rate is 77.9025%.

The average delivery time is 8.7362 minutes,
but this overall average hides severe
delivery delays in specific locations.

Andheri during evening hours has an
on-time rate of only 8.2627%.

Koramangala during evening hours
performs at 30.5785%.

Whitefield during lunch hours
performs at 51.4986%.

### Challenge

The original dataset contained duplicate
records, missing delivery times,
impossible values and inconsistent labels.

These problems required cleaning before
the analysis could be trusted.

Statistical testing confirms a difference
between selected bottlenecks and other orders,
but the comparison is affected by selecting
the worst-performing groups from the same data.

Regression identifies associations,
not proven causes.

### Resolution

The model estimates three potential improvements:

1. Reduce delivery radius by 0.5 km:
   9028.5037 minutes saved.

2. Improve evening rider capacity:
   7017.7456 minutes saved.

3. Improve Fruits & Vegetables picking:
   2960.5123 minutes saved.

The shorter-radius intervention has the
largest modeled benefit.

However, reducing delivery radius may
limit customer coverage and order volume.

Cause unknown: Andheri has an average
unexplained residual of +0.9345 minutes.

### Next Step

By 15 January 2027, the Regional Operations
Manager should launch a controlled pilot
of a shorter delivery radius in selected stores.

The pilot should measure on-time delivery,
customer coverage and order volume before
any wider implementation.

