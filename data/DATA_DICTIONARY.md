# Data dictionary

## Main input: data/raw/article_snapshot.csv

One row per public SaaS company in Matt Aird's 24-company chart. Blank cells mean missing/not collected, never zero.

| Field | Unit or format | Meaning |
|---|---|---|
| company | text | Exact company name used as matching key |
| chart_arr_usd_billions | USD billions | ARR size transcribed from chart |
| chart_cac_payback_months | months | LTM CAC payback estimate from chart |
| large_customer_growth_yoy_pct | percent, not decimal | YoY growth in reported approximately $100K+ ARR customer count |
| large_customer_prior_count | customers | Previous-year count where recorded |
| large_customer_current_count | customers | Current reported count where recorded |
| nrr_pct | percent, not decimal | Numeric net revenue retention rate, as disclosed |
| report_period_end | YYYY-MM-DD | Disclosure quarter end |
| source_for_disclosures | URL | Company filing, earnings release, transcript or presentation |
| note | text | Metric definition, approximation, exclusion or special case |

### Added by the R preparation script

| Field | Meaning |
|---|---|
| arr_group | ARR >= $2B or ARR < $2B; UiPath ($1.998B) is below threshold |
| growth_recalculated_pct | 100 * (current count / prior count - 1); only paired counts |
| growth_difference_pp | Original rate minus recalculated rate, in percentage points |
| large_growth_basis | Whether the rate was recalculated from two counts or reported alone |

### Metric qualifications

The large-account threshold is a proxy, not a universal enterprise definition or a direct measure of enterprise revenue. Counts can change through new acquisition, expansion across the threshold, churn, downsell or methodology changes. Datadog counts are approximate; SentinelOne provides the rounded reported growth rate without a prior count in the snapshot.

NRR definitions differ: Figma uses paid customers above $10K ARR; Zoom uses enterprise customers; Snowflake uses product revenue retention; Rubrik uses average subscription dollar-based retention. Datadog's qualitative low-120s NRR is not converted to a guessed percentage. Pairwise selection leaves 8 large-account observations and 10 retention observations.

## Reference inputs

- `reference/expected_correlations.csv`: six numerical benchmarks independently recalculated from the raw snapshot, for regression tests.
- `reference/article_context.csv`: contextual figures quoted in the article or reproduced chart. Not included in correlations.
- `reference/palantir_segments.csv`: rounded worldwide quarterly revenue in USD billions, and reported YoY percentage growth, as shown in the original article figure. Descriptive case only.

## Outputs

`results/generated/` is created by the R run:

- `chart_transcription_view.csv`, `disclosures_view.csv`: reconstructed source views.
- `matched_company_data.csv`: validated, joined analytical table.
- `sample_coverage.csv`: flags for inclusion in each analysis plus disclosure sources and notes.
- `group_medians.csv`: company count and median CAC payback per ARR size group.
- `correlations.csv`: analysis name, predictor field, sample size, exact rho and stated exclusions.
- `rank_workings.csv`: company-level raw values and average ranks for every comparison.
- `leave_one_out.csv`: re-estimated Spearman rho after dropping each individual observation.
- Four PNG charts and `session_info.txt`.

`results/reference/` contains separate, precomputed validation results from an independent Python standard-library check, not R-generated output.
