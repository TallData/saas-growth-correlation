# Phase 3 | Does the relationship survive adjustment?

December 20, 2026. Kenneth Groom. Exploratory follow-up using the frozen 50-company, eight-quarter Phase 2 financial panel. Phase 3 expands the retention evidence, adds prior-quarter growth covariates, and evaluates the adjusted association. It does not estimate actual new-logo CAC payback.

## Summary

The strict baseline net retention sample shows a strong raw association with subsequent incremental LTM GAAP revenue per dollar of current LTM sales and marketing (Spearman +0.763). The adjusted relationship is weaker (+0.234 partial rank correlation). With size, model and pre-outcome growth controlled, the estimated effect of a 10-percentage-point increase in NRR is +$0.064 of incremental annual revenue per S&M dollar (HC3 95% CI -$0.031 to +$0.159; p=0.166; 16 firms). This does not establish an independent association. Adjusted estimates across broader, less comparable samples are unstable in sign and all intervals include zero. The value of NRR as a descriptive business signal remains plausible, but actual spending efficiency conditional on realized growth is not established.

**Research thesis:** How effectively a SaaS company grows its existing customer relationships may be an important indicator of its overall growth efficiency. Further research is needed to determine whether this relationship holds independently of other growth drivers.

| Sample | n | Raw rho | Adjusted partial rho | Adjusted coefficient per +10pp NRR | HC3 95% interval |
|---|---:|---:|---:|---:|---:|
| Original Phase 2 strict (frozen) | 15 | 0.810 | 0.895 | +0.061 | -0.015, +0.138 |
| Phase 3 strict aligned | 16 | 0.763 | 0.234 | +0.064 | -0.031, +0.159 |
| Broader aligned | 28 | 0.804 | 0.237 | -0.014 | -0.249, +0.220 |
| Dated comparable | 22 | 0.800 | 0.489 | +0.161 | -0.122, +0.445 |
| Full expanded (mixed scopes/dates) | 33 | 0.820 | 0.369 | +0.018 | -0.229, +0.266 |

The strict slope attenuates from 0.192 unadjusted to 0.123 after size and model to 0.064 after prior growth. The fully adjusted strict model has 11 residual degrees of freedom; 12 subscription and 4 mixed/consumption firms. Leave-one-out slope ranges +0.031 to +0.090, but this is not a confidence interval. The original sample's partial rank correlation is much larger than the revised strict sample; changing the cohort and Workiva's precision makes rank estimates sensitive. Rank correlations and linear slopes measure different relationships. This is a follow-up on the known Phase 2 result, not independent validation or evidence of causality.

### Robustness and overcontrol

- Strict gross-profit growth efficiency: slope +0.054 (-0.088, +0.197); prior-year S&M denominator: +0.095 (-0.004, +0.194). AppFolio's gross profit remains noncomparable and is not filled.
- Adding **realized** LTM revenue growth to the strict regression: slope -0.010 (-0.137, +0.116), partial rank +0.011. This control is mechanically related to the revenue efficiency outcome and can overcontrol a pathway through which retention is associated with revenue growth. Max VIF is 21.1; do not read this as a clean causal effect.
- Separate outcome: current LTM S&M / current LTM revenue (lower is better), controlling for realized growth plus baseline variables. Strict slope +0.019 (-0.078, +0.115), not evidence that stronger NRR means lower spending intensity conditional on growth.
- The broader and dated samples increase coverage but cannot erase differences in customer scopes, recurring versus total revenues, measurement periods and selection. All 31 specifications and their intervals, sample membership, diagnostics and p-values are available; treat p-values as descriptive/exploratory, not multiplicity-adjusted confirmations.

## Retention coverage and provenance

Aligned exact comparable measures increase from 15 reported in Phase 2 to 16 after a classification correction: Qualys (104%) and Tenable (106%) added; Braze (108%) moved to broad because it averages monthly rates; Workiva corrected to 113.6% from rounded 114%. Monday.com's aligned quarterly measure is distinct from its separately disclosed trailing-four-quarter average. The Phase 2 snapshots are unchanged.

| Coverage set | Firms | Meaning |
|---|---:|---|
| Strict aligned | 16/50 | Date-aligned, exact companywide recurring-customer cohort net retention |
| Strict + earlier comparable | 22/50 | Six added observations, measured up to 275 days earlier; not treated as at the baseline date |
| Broad aligned | 28/50 | Includes restricted segments, monthly averages, approximate points or total-revenue scopes |
| Full expanded | 33/50 | Broad aligned plus earlier comparable where alignment is absent |
| Prior growth pairs | 34/50 | All 33 modeled companies plus Alkami |

DocuSign excludes digital-channel customers; HubSpot annualizes monthly retention; Palantir measures recognized total customer revenue; SentinelOne's aligned result is restricted to customers with at least $100K ARR. These four additions stay in broad aligned only. SentinelOne has an earlier exact companywide disclosure for the dated sensitivity, alongside CrowdStrike, Procore, nCino, Sprout Social and Q2. Annual ACV and subscription revenue definitions are marked explicitly. Some historical figures were found as comparative columns in later filings before the research cutoff: this is retrospective, not a real-time forecasting/backtest. Alkami has a source-linked dated value but unresolved definition; excluded. Threshold-only, gross retention, renewal, or unknown disclosures were not converted into estimated NRR points. The 50-row case register preserves missingness, review notes, dates and sources.

## Reproduce and inspect

Run from repo root in RStudio: `source("phase3/R/analyze_phase3.R")`. Base R only. Or `Rscript phase3/R/analyze_phase3.R`. It independently reconstructs aligned/dated samples and financial covariates from frozen Phase 2 and newly sourced overlays; computes each model, HC3 intervals, rank diagnostics, VIF, Cook's distance, and leave-one-out values; and verifies the published CSVs. The Python builder uses NumPy and SciPy: `python phase3/scripts/analyze_phase3.py`.

- [Analysis plan](ANALYSIS_PLAN.md)
- [Retention additions and source URLs](data/retention_additions.csv)
- [Prior growth pairs and source URLs](data/prior_growth_pairs.csv)
- [50-company model cases and disclosure audit](data/model_cases.csv)
- [All models](results/models.csv), [coefficients](results/coefficients.csv), [leave-one-out](results/leave_one_out.csv)
- [Independent R validation script](R/analyze_phase3.R)

### Definitions and further work

Revenue efficiency = (subsequent LTM GAAP revenue minus prior LTM GAAP revenue) / subsequent LTM GAAP S&M expense. Size = log(prior LTM revenue in USD billions). Business model = subscription vs mixed/consumption using Phase 2 researcher categories. Prior growth = aligned baseline quarter's YoY GAAP revenue growth. This control precedes the outcome; it may still capture prior expansion and should not be called exogenous. NRR described at baseline measures the prior cohort's expansion/churn, not enterprise expansion alone. Higher revenue per S&M dollar could reflect growth, retention, pricing, acquisition, services mix, sales cycles, accounting, or cost allocation, rather than new-logo or expansion unit economics. Business-model grouping is coarse and revenue growth is not necessarily organic. Source disclosure selection is substantial (16/50 strict); even expanded samples are not representative. Cannot distinguish expansion CAC, new-logo CAC, margin contribution, or customer-success investment from aggregate expenses. For a stronger next test, gather longer within-company histories of consistent cohorts and separate new-logo vs expansion economics where available; test firm and time effects with sufficient independent clusters and apply an out-of-sample validation design.
