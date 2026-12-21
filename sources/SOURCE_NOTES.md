# Source notes

## Original research materials

The input is the dataset and article package prepared for Kenneth Groom's LinkedIn article, *Is Enterprise Expansion the Real Driver of SaaS Growth Efficiency?* The package is preserved as a snapshot of the previous research, not refreshed market data.

- `data/raw/article_snapshot.csv`: byte-for-byte copy of SaaS_Correlation_Data.csv from SaaS_Article_Visuals_and_Data.zip.
- Original source chart: Matt Aird / Sales Science, “The bigger SaaS co's are paying back CAC faster” (calendar Q3 2026, LinkedIn post). The chart screenshot is not redistributed in this public repository; the manually transcribed numerical values are retained. The chart identifies company filings and the State of SaaS data sheet as sources. It uses subscription gross margin where reported, otherwise blended gross margin. ZoomInfo was excluded in the original chart due to YoY ARR decline. PagerDuty's bar is visually truncated but its actual labeled value (410 months) is used.
- `article_snapshot.md` and `visuals/`: the original article and its four figures, retained for comparison and context. The original figures are not outputs of the new R scripts.

Each matched company has its disclosure link, quarter-end date, and any qualification in the source CSV. The R project retains those links and does not scrape or refresh them.

## Collection process (reconstructed from the article's methods)

1. Manually transcribe the 24 company names, their ARR size and labeled trailing-12-month CAC payback values from the Aird chart.
2. Locate public company disclosures covering reporting periods ending September 30 or October 31, 2026.
3. Match names to the chart baseline; preserve numerical disclosures, counts, quarter ends, links and metric-specific notes. Treat undisclosed metrics as missing.
4. Compare approximately $100K+ ARR customer-count growth and reported numeric NRR with payback among companies with a matched metric.
5. Calculate Spearman rank correlations separately for each sample, reranking after each exclusion. Benchmark size on the complete 24 companies and within the same large-account matched sample.
6. Inspect the results with and without the stated extreme observations.
7. Use Palantir as a descriptive segment-revenue example only.

The supplied original data was already merged. The R import routine separates the fields into a reconstructed chart view and disclosure view, then performs and validates the join. These are not claimed to be original, independently downloaded source tables.

## Supplementary sources from the article

- Datadog Form 10-Q, existing versus new-customer revenue growth contribution: https://investors.datadoghq.com/static-files/ad2a7ebf-ef54-4cd6-83af-dc2c1dc0ae21#page=33
- Palantir Form 10-Q, worldwide commercial and government revenue: https://www.sec.gov/Archives/edgar/data/1321655/000132165526000048/pltr-20260930.htm
- Pavilion x Benchmarkit, 2025 SaaS Performance Benchmarks, p. 25: https://5242563.fs1.hubspotusercontent-na1.net/hubfs/5242563/Pavilion%20Benchmarkit%202025%20SaaS%20Performance%20Benchmarks.pdf#page=25

These are the source URLs recorded in the original article. This reproduction did not independently re-open or revalidate each filing. The median ARR growth rates and supplementary figures are kept in reference tables as reported context, not treated as recomputed results.
