# SaaS Growth Efficiency | RStudio research project

[![R reproduction](https://github.com/TallData/saas-growth-correlation/actions/workflows/reproduce.yml/badge.svg)](https://github.com/TallData/saas-growth-correlation/actions/workflows/reproduce.yml)

**Kenneth Groom** | Customer Success, Analytics & Enterprise Growth  
Exploratory analysis of public SaaS companies, calendar Q3 2026

## What this project asks

Does faster payback appear to be associated with company size, growth in larger customer relationships, or revenue retained and expanded within existing accounts?

This reproducible case study accompanies *Is Enterprise Expansion the Real Driver of SaaS Growth Efficiency?*, an article inspired by Matt Aird's Sales Science analysis. It demonstrates source matching, data validation, rank correlation, sensitivity analysis and the translation of findings into a business recommendation.

**Related LinkedIn post:** [Read the post and join the discussion](https://lnkd.in/p/enp2kj9g).

## Phase 3: Controlled growth efficiency analysis

[![Phase 3 validation](https://github.com/TallData/saas-growth-correlation/actions/workflows/phase3.yml/badge.svg)](https://github.com/TallData/saas-growth-correlation/actions/workflows/phase3.yml)

**December 20, 2026.** The 50-company universe stays fixed. Retention evidence now covers 16 strict aligned companies (22 including earlier comparable disclosures, 28 broad aligned, 33 with both sensitivities). The raw strict rank correlation is +0.76, falling to +0.23 after adjustment for size, business model and prior growth. The fully adjusted NRR slope per +10pp is +0.064 incremental annual revenue dollars per S&M dollar (95% HC3 CI -0.031 to +0.159). Broader adjusted estimates are also uncertain. The association is promising as a descriptive signal, not evidence of independent or causal efficiency, and not a new-logo CAC test.

**Research thesis:** How effectively a SaaS company grows its existing customer relationships may be an important indicator of its overall growth efficiency. Further research is needed to determine whether this relationship holds independently of other growth drivers.

- [Phase 3 results, methodology and limitations](phase3/README.md) | [Analysis plan](phase3/ANALYSIS_PLAN.md)
- [Model cases and source audit](phase3/data/model_cases.csv) | [Retention additions](phase3/data/retention_additions.csv) | [Prior growth pairs](phase3/data/prior_growth_pairs.csv)
- [All adjusted models](phase3/results/models.csv) | [R reproduction](phase3/R/analyze_phase3.R)

## Phase 2: 50-company longitudinal study

[![Phase 2 validation](https://github.com/TallData/saas-growth-correlation/actions/workflows/phase2.yml/badge.svg)](https://github.com/TallData/saas-growth-correlation/actions/workflows/phase2.yml)

**Phase 2 results (December 20, 2026).** Fifty companies, eight nominal quarters (2024Q4 to 2026Q3), and 400 source-reviewed revenue and sales-and-marketing observations for each metric. Gross profit is comparable for 392 slots (49 firms). The new exploratory test uses prior-year net retention and subsequent incremental annual GAAP revenue per sales-and-marketing dollar, **not new-logo CAC payback**.

| Phase 2 test | Firms | Spearman rho | 95% bootstrap interval |
|---|---:|---:|---:|
| Baseline net retention vs. revenue-growth efficiency | 15 | +0.81 | +0.34 to +0.98 |
| Gross-profit growth efficiency sensitivity | 15 | +0.84 | +0.46 to +0.99 |
| Prior-year spend denominator sensitivity | 15 | +0.82 | +0.44 to +0.97 |
| Broader retention scope sensitivity | 22 | +0.85 | +0.55 to +0.97 |

The association is positive in these selected disclosure samples. It is not proof that expansion causes efficiency or that retention predicts actual CAC payback. Only 15 of 50 firms have an exact, reviewed, qualifying baseline retention measure. See the selection audit and scope caveats.

- [Methodology and data availability](phase2/README.md) | [Analysis plan](phase2/ANALYSIS_PLAN.md)
- [50-company universe](phase2/data/universe.csv)
- [400-row panel](phase2/data/panel.csv) | [source-linked observations](phase2/data/observations.csv)
- [Expansion source register](phase2/data/expansion_source_register.csv) | [Retention scope audit](phase2/data/retention_scope_audit.csv)
- [Company-level efficiency cases](phase2/results/efficiency_cases.csv) | [Correlation results](phase2/results/efficiency_correlations.csv)
- [Coverage by metric](phase2/results/availability_by_metric.csv) | [by company](phase2/results/availability_by_company.csv) | [by quarter](phase2/results/availability_by_quarter.csv)


![Net revenue retention and CAC payback across 10 matched public SaaS companies](sources/visuals/03_NRR_vs_CAC_Payback.png)

*Original article figure. Sample size: 10; exploratory association, not a causal finding.*

## Start in RStudio

1. Unzip this project into a folder on your computer.
2. Double-click **SaaS_Growth_Correlation.Rproj** in RStudio.
3. In the R console, run:

   ```r
   source("run_project.R")
   ```

4. Open `results/generated/` in the Files pane. The script creates eight CSVs, four PNG charts and a session information file. It runs the reproduction tests before exporting.

The analysis scripts use only base R, so no additional package installation is required. Tested calculations are included in `results/reference/` for immediate review. For the optional interactive HTML research report, open `analysis.Rmd` and click **Knit** (requires the usual RStudio R Markdown packages and Pandoc). Or run `rmarkdown::render("analysis.Rmd")` from the project root.

## Results reproduced from the article data

| Comparison | Companies | Spearman rho |
|---|---:|---:|
| ARR size vs. CAC payback, entire chart | 24 | -0.24 |
| Large-account customer growth vs. payback | 8 | -0.76 |
| Large-account growth excluding PagerDuty | 7 | -0.64 |
| ARR size within the large-account matched sample | 8 | -0.60 |
| NRR vs. payback | 10 | -0.91 |
| NRR excluding Palantir and PagerDuty | 8 | -0.83 |

Median CAC payback was **22.1 months** among 15 companies with at least $2B ARR versus **35 months** among nine below $2B. Aird's chart rounded the first figure to 22 months.

The stronger negative associations suggest that understanding how existing customers grow is worth further examination. These findings do not establish that enterprise expansion or NRR causes faster payback, or that NRR is a better predictor across the whole industry.

## Research workflow

| Step | File | Purpose |
|---|---|---|
| Review source | `sources/SOURCE_NOTES.md` | Original chart, disclosure provenance and limitations |
| Prepare data | `R/01_prepare_data.R` | Validate raw snapshot, reconstruct chart/disclosure tables, recalculate growth, match company keys |
| Analyze | `R/02_analyze.R` | Size-group medians, sample selection, rank correlations, outlier and leave-one-out checks |
| Visualize | `R/03_charts.R` | Generate four publication-ready charts using base R |
| Validate | `tests/test_reproduction.R` | Verify counts, medians, definitions, exclusions and expected results |
| Reproduce | `run_project.R` | Run all steps and write outputs |
| Communicate | `analysis.Rmd` | Optional knit-ready research narrative with live results |

The frozen input was previously assembled manually from public disclosures and the original chart. It is preserved unchanged in `data/raw/`. The R code reconstructs views and matches them rather than pretending to have scraped independent raw tables. `data/DATA_DICTIONARY.md` documents all fields.

## What we can and cannot conclude

- Spearman rho measures monotonic association using ranks, not causation.
- The eight-company large-account and ten-company NRR samples are small, potentially selective and not the same population. Comparing their rho values does not prove one factor is more important.
- The $100K+ customer-count proxy cannot distinguish enterprise-account expansion from acquisition, losses or customers crossing the threshold.
- Retention definitions and reporting dates differ. Missing metrics remain missing.
- Public payback measures may use net new ARR that already reflects expansion and churn. This can mechanically strengthen their relationship with NRR.
- Reported company size and payback use rounded chart values; company-level ARR growth rates were not preserved, so the article's exact ARR growth medians cannot be recalculated from this dataset.
- Palantir's government revenue example does not establish a B2G/payback relationship across companies.

A useful next study would use consistent definitions over eight quarters, compare like companies, separate new-logo and expansion economics, and examine organic growth, customer adoption and gross margin.

## Reproduction status

The raw data, group medians, six rank correlations, coverage and growth-rate checks were independently verified in Python; the verification source is included in `tests/independent_check.py`. The complete R pipeline and regression tests passed in a live GitHub Actions run on December 20, 2026 (ET). The run also verified the exact six correlation benchmarks, eight CSV exports, four PNG charts and session information, and successfully rendered `analysis.Rmd` into HTML. [Review the validation run and downloadable results](https://github.com/TallData/saas-growth-correlation/actions/runs/50721429387). The workflow automatically reruns on pushes and pull requests and can be triggered manually. The original article figures in `sources/visuals/` are preserved reference assets, not newly rendered R output. The original third-party Sales Science chart is credited in the source notes rather than republished.

The original source links are retained as recorded; the underlying filings have not been re-opened as part of this reproducibility exercise. No private employer or customer data is included in the dataset.
