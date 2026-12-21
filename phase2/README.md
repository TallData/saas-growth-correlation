# Phase 2 | SaaS growth efficiency over time

**Research status: all 50 firms have eight-quarter revenue and sales-and-marketing histories; source-reviewed retention remains partial. Exploratory efficiency correlations estimated.**
Research snapshot cutoff: December 20, 2026 (ET). The aim is to replicate and
stress-test the Phase 1 findings, not to assume that they generalize.

## Study design

- Freeze the 24 Phase 1 firms and add 26 publicly reporting cloud-software peers.
  The [universe](data/universe.csv) is an intentional, judgment-based sample,
  not a random or exhaustive list. The additions diversify scale, industry and
  business model. The [WisdomTree Emerging Cloud Fund](https://www.wisdomtree.com/us/products/megatrends/wcld)
  and the [Xero annual report peer group](https://financialfilings.com/filings/xero-limited/annual-report/2026/46075493/)
  are candidate-selection references, not sources of the company's metrics.
  SEC CIK mapping, acquisition/delisting history and historical filing eligibility
  still need to be reconciled for the entire universe. Sector and model flags
  are provisional researcher classifications; not independently scored.
- Eight nominal calendar quarters: Q4 2024 through Q3 2026, inclusive (400
  company-quarter slots). Keep actual fiscal end for each observation.
  Assign the nearest nominal calendar-quarter end within 45 days. For example,
  January 31, 2026 maps to 2025Q4 and October 31, 2026 maps to 2026Q3.
  This is a comparison convention, not a claim about identical reporting periods.
  Ties resolve to the earlier nominal quarter. Check mismatched fiscal calendars
  and compare strict calendar-end and fiscal-aligned sensitivities.
- Cutoff limits the filings that can enter the snapshot. Later releases or
  restatements are not silently added. Some past-quarter comparatives were
  published later but before cutoff; their provenance records that difference.
  This is retrospective research, not a real-time backtest.
- A slot does not imply a firm existed as a listed company with public
  quarterly records at that date. IPOs, take-privates, mergers, currency and
  partial-quarter histories may leave structural gaps. Do not drop them from
  the denominator or substitute values.

## Coverage as of December 20, 2026

The frozen snapshot contains 400 source-reviewed quarterly revenue and sales
and marketing values each, and 392 gross-profit observations. The expansion
batch comprises 100 paired primary statements (63 SEC filings or exhibits
and 37 issuer IR documents) for 25 firms plus the eight previously reviewed
Asana quarters. The original batch contained 92 paired statements (66 SEC,
26 IR) plus eight SentinelOne quarters. Each paired statement provides the
current and prior-year three-month columns. AppFolio separately reports
depreciation and amortization, and its reported cost of revenue excludes
these amounts; no comparable gross-profit value is asserted.

| Metric | Original 24: primary reviewed / 192 | All 50: primary reviewed / 400 | All 50: inherited |
|---|---:|---:|---:|
| Consolidated GAAP revenue | 192 | 400 | 0 |
| Consolidated GAAP gross profit | 192 | 392 | 0 |
| Consolidated GAAP sales and marketing | 192 | 400 | 0 |
| Companywide reported ARR | 36 | 36 | 0 |
| NRR, issuer-specific scope | 66 | 159 | 2 |
| Cloud-only NRR (Intapp) | 0 | 8 | 0 |
| Larger-account count, issuer-specific scope | 92 | 104 | 2 |
| Larger-account YoY count growth | 85 | 96 | 1 |
| Reported new-logo CAC payback | 0 | 0 | 0 |

1,670 source-linked metric observations: 1,617 primary reviewed and 53 inherited.
All 400 grid slots contain core metrics; this does not imply complete KPI
coverage. The expansion retention extract has 93 observations spanning 15
firms, including cloud-only and approximate metrics and some replacements
for earlier observations. Asana's earlier eight observations are retained.

- [Original financial pairs](data/original_cohort_financial_pairs.csv) and
  [expansion financial pairs](data/expansion_financial_pairs.csv) preserve
  source units, actual reporting ends, both quarterly columns, cost,
  gross-profit basis, statement locator and URL.
- [Original-cohort source register](data/original_cohort_source_register.csv)
  and [expansion source register](data/expansion_source_register.csv) cover
  all 400 slots. A missing retention value is unresolved, not proof of nondisclosure.
- [Original KPI observations](data/original_cohort_kpi_observations.csv) and
  [expansion retention observations](data/expansion_retention_observations.csv)
  contain selected reviewed figures and exact scope. Source-specific definitions,
  annual-only reporting and approximate values remain visible. The metric's
  own URL is authoritative; these are not exhaustive filing archives.
- [Coverage by metric](results/availability_by_metric.csv),
  [company](results/availability_by_company.csv), [quarter](results/availability_by_quarter.csv);
  [observations](data/observations.csv) and [panel](data/panel.csv).

### Important scope and availability decisions

Financials use consolidated GAAP three-month amounts, not year-to-date
figures. The historical periods often come from the later comparative columns,
including Figma's pre-IPO quarters. Thus this is a retrospective comparison
with information available by the snapshot cutoff, not a point-in-time backtest.
The SEC bulk endpoint was unavailable, so these statements were reviewed
individually in public EDGAR exhibits/filings and investor releases.

Companywide ARR histories are available across eight quarters for SentinelOne,
CrowdStrike, UiPath and PagerDuty. Four Adobe total ARR observations are
included separately from Digital Media ARR. Palo Alto's Next-Generation
Security ARR and Rubrik's subscription ARR are stored in distinct optional
columns, not substituted for companywide ARR. Rubrik scope is deliberately
conservative. Definitions and source rounding are retained; acquisitions,
currency, and contract scope can affect comparability. Historical KPIs
sometimes change with issuer reclassifications (e.g., Snowflake customer figures).

Larger-account metrics are not interchangeable across firms. For example,
Snowflake counts customers with >USD 1m in trailing product revenue,
Datadog uses >=USD 100k ARR, Klaviyo uses >USD 50k average ARR, and
ServiceNow uses >USD 5m ACV. Approximate counts are marked; greater-than
retention thresholds (such as ServiceTitan >110%) are not entered as exact
points. Selected growth rates are calculated from reviewed same-scope counts
and explicitly identified in the notes. Phase 1 chart estimates remain isolated.
No reviewed reported new-logo CAC payback was entered. A missing KPI is not
evidence that the issuer never reported it.

## Acquisition and provenance

1. **Standard financial facts:** use [SEC EDGAR companyfacts](https://www.sec.gov/search-filings/edgar-application-programming-interfaces),
   resolve ticker to CIK with the SEC ticker map, USD denomination only.
   Use US GAAP tags for revenue, gross profit and selling and marketing expense.
   Direct quarter facts must span 70 to 110 days. If absent, full fiscal year
   less matching nine-month figure is a candidate Q4 estimate, with both filing
   accessions retained; never use unadjusted YTD values. Prefer a direct
   quarterly fact for the same period end and latest available filing within
   chosen tag. The script filters filing date by cutoff.
   A matching tag is **not** proof that it represents the intended consolidated
   measure. Compare the statement, full duration, currency, filing accession,
   and any restatement or segmentation against the issuer's release before
   promoting a candidate. Do not conflate SG&A with sales and marketing or
   automatically combine multiple tags. Non-US-GAAP facts and custom tags
   are not collected by this first extractor.
2. **Issuer-defined KPIs:** separately transcribe companywide ARR, net retention,
   large-account counts, and actual CAC payback if disclosed. Preserve exact
   definitions, scope, denomination, period end and source link. Read the
   earnings release, investor deck and filings; record whether metric is
   observed, not disclosed after review, incompatible, structurally missing
   or pending. Initial missing state is only 'not_collected'; it does not
   assert the company failed to disclose it. SEC candidates cannot recover
   custom ARR/NRR metrics automatically.
3. **Reconcile:** record exact period end and sources; identify differences
   between comparable metrics. Use primary reviewed figures over SEC
   candidates; keep source candidate extraction in its own file. R calculation
   of eligibility is an upper bound before definition audit. Never fill nulls
   with zero, analyst guesses, revenue run rate, or the chart estimates.

Each observed value has ticker, quarter, period end, metric, value, unit,
scope, evidence, source URL and note. See [data dictionary](DATA_DICTIONARY.md).
The SEC extractor limits requests to about one per second and stops on access
denial or rate limit per [SEC fair-access guidance](https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data).
Set SEC_USER_AGENT to identify the researcher and provide a valid contact
before collection. No private data, subscriptions, APIs requiring keys, or
employer data are needed.

## Original CAC-payback hypotheses and readiness (not estimated)

1. Higher like-for-like large-account growth and NRR are associated with
   shorter reported CAC payback (negative expected associations).
2. Test whether the relationship persists when companywide ARR scale,
   revenue growth and gross margin are taken into account.
3. Compare subscription-only sensitivity, mixed/consumption software,
   industry strata, exclusion of extreme observations (e.g. PagerDuty),
   and exclusion of government-heavy firms. Government revenue exposure
   is a separate variable, to be collected where explicitly disclosed.
4. Test whether retention/large-account growth in one quarter predicts
   an efficiency measure in a subsequent quarter. Avoid interpreting
   correlations as causal relationships.

**Primary outcome:** comparable reported new-logo CAC payback in months.
Require stated expense allocation, new-logo ARR and margin definitions.
Do not combine reported new-logo CAC with differently defined vendor metrics.

**Secondary outcome:** an eventual blended net-ARR acquisition efficiency proxy:

`12 * LTM sales_and_marketing / ((ARR_t - ARR_{t-4}) * LTM gross_margin)`

ARR must be companywide, contemporaneous and measured consistently across
both endpoints. LTM gross margin is sum of gross profit / sum of revenue
for the same four verified quarters (not an average of ratios), as a fraction.
Use positive ARR change and positive margin only; no clipping or zero division.
This is an approximation of months of blended spending per net added ARR,
not actual CAC payback. Expansion, churn, price, acquisitions, currency
and revenue recognition can move it mechanically; NRR shares components
with net ARR growth. Report those limitations, including denominator
selection bias. The eight-quarter panel yields at most 200 current/prior
year paired slots for this proxy, before missingness. The R script calculates eligible case-level proxy
values only. Four firms with eight-quarter histories can be tested as cases,
subject to positive ARR change and the documented gates. The proxy is
not a peer-level result or actual CAC payback.

**Analysis gates:** preregister final metric scopes and exclusions after source
audit, before inspecting correlations. Descriptive coverage first; report
pairwise sample counts and Spearman correlations with company-level resampling
when at least 15 distinct firms contribute comparable observations. Require
at least 20 firms with four eligible observations per firm before exploratory
firm/quarter fixed-effect models, with company-clustered uncertainty and
diagnostics; thresholds are study-design choices, not proof of adequate power.
Report sensitivity to complete-case selection, IPO coverage, company weights,
alternative scale controls, lags and outliers. Do not claim causal effects.
The R readiness script does not estimate true CAC-payback associations; that remains a separate outcome.

## New Phase 2 efficiency analysis

The [analysis plan](ANALYSIS_PLAN.md) fixes the metric and eligibility criteria before
calculating correlations. One observation per company, with the prior-year
retention metric at the actual fiscal end labelled 2025Q3. Financial outcomes
cover the four quarters ending 2026Q3 compared with the prior four quarters.

`revenue efficiency = (current LTM GAAP revenue - prior LTM GAAP revenue) / current LTM GAAP sales and marketing expense`

Higher is more efficient. Negative and zero revenue growth remain in the
sample. All 50 firms meet the eight-quarter financial gate; 49 also qualify
for gross-profit efficiency. This is an incremental revenue-to-spend ratio,
not true CAC payback, new-logo acquisition, or a measure of customer-level
profitability. The source-reviewed [retention scope audit](data/retention_scope_audit.csv)
holds 15 strict, seven broad-only, and 28 excluded firms. Broad includes
approximate estimates, averaged metrics, restricted customers or products,
and cloud-only retention; these are not combined in the primary test.

| Test | Firms | Spearman rho | 95% bootstrap interval |
|---|---:|---:|---:|
| Strict baseline NRR vs. revenue-growth efficiency | 15 | +0.810 | +0.341 to +0.978 |
| Strict vs. gross-profit growth efficiency | 15 | +0.844 | +0.464 to +0.989 |
| Strict vs. efficiency with prior LTM S&M denominator | 15 | +0.823 | +0.437 to +0.967 |
| Broader baseline retention vs. revenue efficiency | 22 | +0.850 | +0.552 to +0.966 |
| Baseline revenue scale vs. revenue efficiency, all firms | 50 | +0.202 | -0.096 to +0.466 |
| Baseline revenue scale vs. revenue efficiency, primary subset | 15 | +0.514 | -0.058 to +0.891 |

[Company-level calculations](results/efficiency_cases.csv) include each
numerator and denominator and the retention source. [Results](results/efficiency_correlations.csv)
retain sample ticker membership, rank coefficients and 2,000 replicate
company-level percentile bootstrap intervals (fixed seed 20261220; shared
deterministic resampling in R and Python). The primary positive association
supports further testing of the expansion-efficiency hypothesis, not a causal
conclusion. The selected sample is small, scope still varies by issuer,
retention and revenue growth share economic drivers, and scale, price,
acquisitions, currency and business model may confound the relationship.
The scale comparison is a diagnostic, not a covariate-adjusted model.
Do not interpret the different-sized sample correlations as proof of
the relative importance of retention versus scale. Reported new-logo
CAC payback remains missing across the entire grid.

## Reproduce

From the root of the existing RStudio project (Python 3 + base R):

```bash
python3 phase2/scripts/seed.py
python3 phase2/scripts/build_panel.py
python3 phase2/scripts/efficiency.py
python3 -m unittest discover -s phase2/tests -v
Rscript phase2/R/analyze_panel.R phase2
Rscript phase2/R/analyze_efficiency.R phase2
```

For new SEC candidates (public data; set a descriptive user agent with contact):

```bash
export SEC_USER_AGENT="Research project name and your contact email"
python3 phase2/scripts/collect_sec.py --out phase2-live
python3 phase2/scripts/build_panel.py --out phase2-live --sec phase2-live/sec_observations.csv
Rscript phase2/R/analyze_panel.R phase2-live
```

The [Phase 2 workflow](https://github.com/TallData/saas-growth-correlation/actions/workflows/phase2.yml)
rebuilds frozen starter data, tests collection logic, validates the grid in R. The first live SEC attempt returned HTTP 403
on the ticker map; it stopped immediately without retries and collected zero
standardized facts. See [first validation run and collection artifact](https://github.com/TallData/saas-growth-correlation/actions/runs/50723466193).
Subsequent collection is manual opt-in only, after confirming valid contact
and permitted network access. Inspect the artifact for coverage and collection
log; access failure is reported, not treated as missing issuer disclosure.
Live candidates are not automatically committed or presented as verified data.
Use the existing Phase 1 project and report unchanged.

## Remaining research queue

Resolve missing and inconsistent retention disclosures, particularly the 28
firms without a qualifying 2025Q3 baseline. Quarterly retention coverage is
not universal. Some firms report annual retention only, gross or logo
retention, threshold or segment-specific data, or no resolved value in the
targeted review. ARR and same-scope larger-account histories remain partial.
Next: audit retention scope and acquisition/currency treatments, harmonize
comparable larger-account thresholds, obtain more baseline companywide
retention, and test scale-adjusted and sector/model sensitivities when the
sample justifies them. Keep the CAC-payback gate separate and the Phase 1
snapshot frozen. The financial history is complete for revenue and S&M,
not for every possible KPI.
