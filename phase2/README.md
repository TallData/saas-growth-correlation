# Phase 2 | SaaS growth efficiency over time

**Research status: original-cohort GAAP financial history complete; issuer KPI collection partial. No completed correlation study.**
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

The original 24 firms now have revenue, gross profit and sales and marketing
expense for all 192 company-quarter slots. Each financial record has a
document URL and exact fiscal end. The new batch contains 92 paired primary
statements (66 SEC filings/exhibits and 26 issuer IR releases) from 23 firms.
Each statement provides two three-month periods: the current quarter and the
prior-year comparative. The eight existing SentinelOne quarters complete the
cohort. These are selected consolidated statements, not a verbatim archive
of all 10-Ks, 10-Qs, 8-Ks and investor decks.

| Metric | Original 24: primary reviewed / 192 | All 50: primary reviewed / 400 | All 50: inherited |
|---|---:|---:|---:|
| Consolidated GAAP revenue | 192 | 202 | 0 |
| Consolidated GAAP gross profit | 192 | 202 | 0 |
| Consolidated GAAP sales and marketing | 192 | 202 | 0 |
| Companywide reported ARR | 36 | 36 | 0 |
| NRR, issuer-specific scope | 66 | 79 | 2 |
| Larger-account count, issuer-specific scope | 92 | 104 | 2 |
| Larger-account YoY count growth | 85 | 96 | 1 |
| Reported new-logo CAC payback | 0 | 0 | 0 |

There are 997 source-linked metric observations (944 primary-reviewed, 53
inherited, including chart estimates). 206 rows have at least one core value.
All 400 grid slots remain. Asana (eight quarters) and Braze (two quarters)
account for the ten additional complete financial rows in the expansion cohort.
Do not treat a complete financial row as a complete KPI row.

- [Original-cohort source register](data/original_cohort_source_register.csv)
  identifies the financial disclosure and a targeted KPI source candidate for
  each of the 192 slots. 129 have selected reviewed KPI values, 59 have a
  located candidate but no new KPI value transcribed, and four have no resolved
  additional KPI candidate. All 192 have a reviewed financial disclosure.
- [Quarterly statement pairs](data/original_cohort_financial_pairs.csv) retain
  source units, both reporting ends, revenue, cost of revenue, gross profit,
  sales and marketing and the statement locator. The check reconciles revenue
  less cost of revenue to gross profit. Workday's gross profit was computed
  from its two reported cost-of-revenue categories, rather than transcribed.
- [Selected new KPI observations](data/original_cohort_kpi_observations.csv)
  contain 274 source-reviewed entries; previous SentinelOne entries are in
  the master observations file. A metric's own URL is authoritative, even
  when different from its register candidate. Review covered targeted
  issuer-reported figures, not every footnote or metric on every filing.
- [Coverage by metric](results/availability_by_metric.csv),
  [company](results/availability_by_company.csv) and
  [quarter](results/availability_by_quarter.csv)
- [Source-linked long-form observations](data/observations.csv)
- [400-row panel](data/panel.csv)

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

## Hypotheses and intended analysis (preliminary analysis plan)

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
The R readiness script intentionally does not estimate associations yet.

## Reproduce

From the root of the existing RStudio project (Python 3 + base R):

```bash
python3 phase2/scripts/seed.py
python3 phase2/scripts/build_panel.py
python3 -m unittest discover -s phase2/tests -v
Rscript phase2/R/analyze_panel.R phase2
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

## Collection queue

Next: resolve the remaining targeted issuer KPI gaps in the original cohort,
then collect and reconcile the 26 expansion firms' eight-quarter financial
and customer histories. Record exact thresholds and scope, audit actual new-logo CAC definitions,
and classify each missing cell after review. If comparable true payback is
unavailable, report the gap and limit analysis to the separately labeled proxy
once its inputs satisfy the gate. Exact coverage counts should be recomputed
with every reviewed batch.
