# Blinkit Delivery SLA Diagnostic

## Project Overview

This Business Analytics Capstone investigates
where Blinkit's 10-minute delivery promise
breaks across Mumbai and Bengaluru.

The project uses a synthetic dataset
generated using generate_data.py.

It includes data cleaning, KPI analysis,
statistical testing, regression modeling,
operational recommendations and an
AI-assisted insight assistant.

## Business Objective

Answer three questions:

1. Can the delivery dataset be trusted?
2. Where is the 10-minute SLA breaking?
3. Which three operational improvements
   should be prioritized?

## Dataset

Original records: 9060

Cleaned records: 8734

Analysis period: 28 days

Cities: Mumbai and Bengaluru

Delivery clusters: 6

Product categories: 5

The dataset is synthetic and does not
represent Blinkit's real operations.

## Dataset Fingerprint

The following values were calculated
from the original generated dataset:

orders_raw.csv rows = 9060

sum of items = 37016

sum of store_id = 59229

Source: outputs/fingerprint.txt

## Technology Used

- Python
- pandas
- NumPy
- SciPy
- VS Code
- GitHub
- Google Gemini (AI evaluation)

## Installation

Install the required libraries:

    python -m pip install -r requirements.txt

## Reproduction Instructions

Run all commands from the project root.

Step 1: Generate the dataset.

    python generate_data.py

Step 2: Run Part A.

    python code/part_a.py

Step 3: Run Part B.

    python code/part_b.py

Step 4: Run Part C.

    python code/part_c.py

These scripts regenerate the analytical
results stored in the outputs folder.

## Data Cleaning Rules

1. Exact duplicate records are removed
   to prevent double counting.

2. Missing delivery times are excluded
   because their SLA status cannot
   be determined reliably.

3. Cluster names are standardized
   to combine spelling variations
   representing the same location.

4. Product category names are standardized
   to prevent incorrect category grouping.

5. Delivery times above 90 minutes
   are replaced with the median of
   valid delivery times.

6. Distances above 10 km are replaced
   with the median of valid distances.

7. Valid medians are calculated before
   replacing impossible values.

8. On-time delivery is defined as
   delivery_min <= 10.

9. Strict on-time delivery is defined
   as delivery_min < 10.

10. Time bands are created using
    the fixed hour definitions
    provided in the capstone.

## Key Findings

Overall on-time delivery rate: 77.9025%

Average delivery time: 8.7362 minutes

Worst delivery cluster: Andheri

Worst time band: Evening

Worst category: Fruits & Vegetables

Three worst-performing combinations:

1. Andheri | Evening
2. Koramangala | Evening
3. Whitefield | Lunch

## Statistical Analysis

Welch's t-tests were used to compare
delivery times between selected groups.

Multiple regression was used to study
factors associated with delivery time.

The final regression model achieved
an R-squared of 0.6790.

These analyses identify associations
rather than proven causal relationships.

## Operational Recommendations

The model-based intervention ranking is:

1. Reduce delivery radius by 0.5 km.
   Estimated savings: 9028.5037 minutes.

2. Improve evening rider capacity.
   Estimated savings: 7017.7456 minutes.

3. Improve Fruits & Vegetables picking.
   Estimated savings: 2960.5123 minutes.

These are hypothetical model-based
estimates, not guaranteed savings.

## AI-Assisted Analysis

Google Gemini was used to perform
a baseline and guided AI assistant run.

The baseline response was generated
without project-specific grounding.

The guided response used an agent
specification and grounding pack.

The responses were checked against
verified project results.

The verification log documents
supported and unsupported claims.

## AI Assistance Disclosure

Microsoft Copilot assisted with drafting,
explaining and debugging Python code
for Parts A, B and C.

Copilot also assisted with drafting
project documentation and interpreting
statistical outputs.

Google Gemini was used for the
baseline and guided AI runs.

All reported analytical numbers
were generated using the Python
scripts and reviewed against the
project outputs.

## Project Files

### Code

- generate_data.py
- helpers.py
- code/part_a.py
- code/part_b.py
- code/part_c.py

### Outputs

- outputs/fingerprint.txt
- outputs/part_a_results.txt
- outputs/part_b_results.txt
- outputs/part_c_results.txt
- outputs/part_b_cell_table.csv
- outputs/part_b_band_table.csv
- outputs/part_b_category_table.csv
- outputs/part_b_cluster_table.csv
- outputs/part_c_regression.csv
- outputs/part_c_residual_by_cluster.csv

### Documentation

- docs/kpi_tree.md
- docs/data_dictionary.md
- docs/part_b_findings.md
- docs/part_c_findings.md
- docs/chart_spec.md
- docs/executive_memo.md

### AI Assistant

- agent/agent_spec.md
- agent/grounding_pack.md
- agent/baseline_run.md
- agent/run_1.md
- agent/verification_log.md

## Limitations

The dataset is synthetic.

Regression does not establish causation.

Operational recommendations require
validation through controlled experiments.

Reducing delivery radius could affect
customer coverage and order volume.

## Submission

The complete project is submitted
through one public GitHub repository
using the main branch.
