# Data dictionary

The panel is one row per ticker and nominal quarter. Use the long-form
observations file for metric-level source, actual period end and definitions.

| Field / metric | Meaning |
|---|---|
| ticker, company | Frozen research universe identifier and company name; ticker mapping requires historical verification |
| cohort | Phase 1 or expansion |
| sector, model_flag | Provisional researcher-assigned category; sensitivity group, not factual revenue-share measurement |
| quarter, nominal_end | Nearest nominal calendar quarter label and end |
| period_end | Actual reported end for this individual observation; empty if chart transcription has unknown end |
| revenue_usd | Three-month consolidated GAAP revenue, USD |
| gross_profit_usd | Three-month consolidated GAAP gross profit, USD |
| sales_marketing_usd | Three-month consolidated GAAP sales and marketing expense, USD; not SG&A |
| reported_arr_usd | Issuer-reported companywide annual recurring revenue, USD; do not substitute revenue x 4 |
| nrr_pct | Issuer-specific net revenue/dollar retention, percent; scope may differ |
| large_account_count | Issuer-specific larger account count, scope required; annualized revenue, ACV and ARR are not automatically equivalent |
| large_account_growth_yoy_pct | Reported or Phase 1 derived year-over-year growth in same issuer's larger accounts, percent |
| reported_new_logo_cac_payback_months | Reported genuine new-logo payback, months; definition audit required |
| large_account_count_500k | Separate larger threshold, not mixed into the 100k bucket |
| subscription_arr_usd / digital_media_arr_usd / next_generation_security_arr_usd | Segment- or product-specific reported ARR in USD; never a substitute for total ARR |
| cloud_arr_usd / cloud_nrr_pct | Cloud-only scope; not companywide |
| phase1_chart_arr_usd_billions / phase1_chart_payback_months | Original chart estimates; context only |
| financial_period_end | Common end if available financial facts have the same end; blank if mismatched |
| financials_complete_same_end | All three financial fields available at same end; not necessarily verified or same scope |
| gross_margin_pct / sales_marketing_pct | Derived percentage from same-end inputs (gross profit/revenue or S&M/revenue); candidates require reconciliation |
| evidence / *_evidence | primary_source_reviewed, phase1_carried_forward, sec_standard_candidate, not_collected |
| scope / *_scope | Metric definition and population; do not pool before reconciliation |
| source_url | Issuer disclosure, filing directory, or chart source |
| note | Filing accession, period, unit conversion, rounding or comparability details |

'not_collected' does not mean not disclosed. A blank value is missing, never
zero. The original-cohort source register tracks targeted source collection. A full disclosure audit should distinguish unreviewed,
reviewed-but-not-reported, incompatible-definition, pre-IPO/delisted,
and source-access failure. Multiple source versions and contradictory
candidates must be preserved for review rather than silently averaged.


## Original-cohort collection files

- original_cohort_financial_pairs.csv: each row has paired current and
  prior-year quarter-only statement values in reporting units; multiply by
  statement_multiplier to obtain USD. gross_profit_basis distinguishes
  reported gross profit from calculation using reported costs. source_locator
  identifies the consolidated statement location in the indexed source.
- original_cohort_kpi_observations.csv: reviewed metric-level supplemental
  observations, with scope, precise fiscal end, notes and primary source.
- original_cohort_source_register_candidates.csv: acquired source inputs
  for 23 firms. original_cohort_source_register.csv: combined audit output
  for 24 firms, including the previous SentinelOne batch. kpi_review_status
  records selected values extracted, candidate located but no new value
  transcribed, or candidate not resolved. None establishes nondisclosure.
  reviewed_kpi_observations counts selected results from this collection
  plus the previous SentinelOne batch, excluding other inherited data.


## Expansion collection and efficiency files

- expansion_financial_pairs.csv: 100 paired primary statements for 25 companies;
  Asana is retained in seed.py. AppFolio's gross_profit_basis indicates noncomparable
  cost excluding D&A, so gross-profit cells are blank. Paycom's GAAP gross
  profit is derived from revenue less reported total cost of revenue.
- expansion_retention_observations.csv: source-reviewed net retention, with
  annual, companywide, approximate, averaged and restricted scopes identified.
  Intapp cloud-only retention remains a separate metric.
- expansion_source_register.csv: 208 original expansion slots, source basis
  and retention review status. Unresolved is not equivalent to nondisclosure.
- retention_scope_audit.csv: one row per company; strict, broad_only or
  excluded baseline eligibility, with metric, definition, source and reason.
- efficiency_cases.csv: one row per company; actual baseline/outcome ends,
  prior/current four-quarter GAAP revenue and S&M, change in LTM revenue and
  gross profit, three efficiency outcomes, baseline retention and audit scope.
  Blank gross profit is missing; zero/negative change is retained. Efficiency
  ratios express USD growth per USD expense (not months or a percentage).
- efficiency_correlations.csv: test, subset, predictor, outcome, distinct
  firms, Spearman rho, 95% bootstrap interval, valid resamples, status and
  exact ticker membership. R independently recomputes the frozen snapshot.
