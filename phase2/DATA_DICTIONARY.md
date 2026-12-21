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
| cloud_arr_usd / cloud_nrr_pct | Cloud-only scope; not companywide |
| phase1_chart_arr_usd_billions / phase1_chart_payback_months | Original chart estimates; context only |
| financial_period_end | Common end if available financial facts have the same end; blank if mismatched |
| financials_complete_same_end | All three financial fields available at same end; not necessarily verified or same scope |
| gross_margin_pct / sales_marketing_pct | Derived percentage from same-end financial values; candidates require reconciliation |
| evidence / *_evidence | primary_source_reviewed, phase1_carried_forward, sec_standard_candidate, not_collected |
| scope / *_scope | Metric definition and population; do not pool before reconciliation |
| source_url | Issuer disclosure, filing directory, or chart source |
| note | Filing accession, period, unit conversion, rounding or comparability details |

'not_collected' does not mean not disclosed. A blank value is missing, never
zero. The planned manual review log should distinguish unreviewed,
reviewed-but-not-reported, incompatible-definition, pre-IPO/delisted,
and source-access failure. Multiple source versions and contradictory
candidates must be preserved for review rather than silently averaged.
