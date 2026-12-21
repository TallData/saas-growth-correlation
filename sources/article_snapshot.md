# Is Enterprise Expansion the Real Driver of SaaS Growth Efficiency?

Two SaaS companies can grow at the same rate. One can take more than a year longer to recover its sales and marketing investment.

A recent analysis from Matt Aird got me thinking about why. He compared 24 public SaaS companies and found that businesses above $2 billion in annual recurring revenue (ARR) had a median customer acquisition cost (CAC) payback of 22 months, compared with 35 months for those below that mark. Median ARR growth was nearly identical: 20.9% versus 20.7%.

With so much of the AI growth conversation centered on business spending, I wanted to explore how much of that gap might come down to growth within enterprise and government accounts.

![Figure 1. Median payback by ARR size group (Aird, calendar Q3 2026).](visuals/01_CAC_Payback_by_Company_Size.png)

*Figure 1. Median payback by ARR size group (Aird, calendar Q3 2026).*

Across the original 24 companies, the rank correlation between company size and CAC payback was only -0.24. Size alone tells us relatively little about which companies recover their investment fastest.

## Enterprise growth is worth a closer look

Most of the companies on the chart already sell to businesses. The better question is how quickly they are growing their higher-value customer relationships. I matched eight companies with comparable public disclosures on customers generating approximately $100,000 or more in annual recurring revenue.

![Figure 2. Year-over-year growth in $100K+ ARR customer count versus reported CAC payback.](visuals/02_Enterprise_Customer_Growth_vs_CAC.png)

*Figure 2. Year-over-year growth in $100K+ ARR customer count versus reported CAC payback.*

The rank correlation was -0.76. When I removed PagerDuty, which had an exceptionally long payback period of 410 months, it remained negative at -0.64. In that same eight-company sample, company size and payback had a correlation of -0.60.

[Figma](https://www.sec.gov/Archives/edgar/data/1579878/000162828026070272/fig-20260930.htm) grew its $100K+ customer count by 36%, while [monday.com](https://www.sec.gov/Archives/edgar/data/1845338/000117891326005085/exhibit_99-1.htm) grew its count by 33% and increased that group’s share of ARR from 27% to 31%. Both are examples of companies below the $2 billion threshold finding room to move upmarket.

The $100K threshold is not a perfect definition of an enterprise customer. But it gives us a useful starting point. It also captures existing customers that have expanded enough to cross that threshold, not just new customers.

## What happens when we bring retention into the picture?

Coming from Customer Success and Enterprise Account Management, this is where the numbers get especially interesting to me. Net revenue retention (NRR) measures how much revenue a company retains and grows from existing customers, after accounting for churn, downsells and expansion.

![Figure 3. Reported NRR versus CAC payback for 10 matched companies.](visuals/03_NRR_vs_CAC_Payback.png)

*Figure 3. Reported NRR versus CAC payback for 10 matched companies.*

Among ten companies with a stated numeric retention rate, the rank correlation was -0.91. Even after removing Palantir and PagerDuty, the two extreme payback observations, it was -0.83.

One example stands out: [Datadog reported](https://investors.datadoghq.com/static-files/ad2a7ebf-ef54-4cd6-83af-dc2c1dc0ae21#page=33) that approximately 70% of its Q3 year-over-year revenue increase came from existing customers and 30% from new customers. That is a tangible example of why it matters how a company grows.

There is an important distinction here. As [Benchmarkit’s public SaaS benchmarking guidance](https://5242563.fs1.hubspotusercontent-na1.net/hubfs/5242563/Pavilion%20Benchmarkit%202025%20SaaS%20Performance%20Benchmarks.pdf#page=25) notes, many public-company payback estimates use net new ARR, which includes expansion and churn, rather than ARR solely from new customers. That can mechanically strengthen the relationship with NRR. It does not prove expansion reduces true new-logo acquisition costs.

## Government is another piece of the story

[Palantir’s Q3 2026 filing](https://www.sec.gov/Archives/edgar/data/1321655/000132165526000048/pltr-20260930.htm) provides a useful example because it separately reports worldwide commercial and government revenue. Commercial revenue grew 113% year over year to $1.17 billion. Government revenue grew 81% to $1.15 billion. Both segments contributed meaningfully to its growth.

![Figure 4. Palantir global segment revenue, Q3 2025 compared with Q3 2026.](visuals/04_Palantir_Commercial_and_Government.png)

*Figure 4. Palantir global segment revenue, Q3 2025 compared with Q3 2026.*

Government customers can represent large, durable opportunities, but procurement costs, contract timing and implementation requirements matter. Palantir’s results alone do not establish a broader relationship between government revenue and CAC payback. We would need comparable public-sector revenue data across more companies to test that.

## What should revenue leaders measure next?

As companies bring more AI products to market, the growth strategy deserves as much attention as the technology. Are new customers driving the next dollar of ARR, or is that dollar coming from deeper adoption within an account?

I would track three things separately: new-logo ARR and its acquisition cost; expansion ARR and the cost of growing existing accounts; and the performance of enterprise and public-sector customer segments. I would use customer retention and product adoption to explain the changes.

The takeaway for me is that growing larger is not necessarily what makes a SaaS company more efficient. The ability to grow alongside the customers it already serves may be just as important.

## Methods and sources

This is an exploratory cross-sectional analysis, not a causal study. CAC payback and ARR size were transcribed from Matt Aird’s Sales Science chart for calendar Q3 2026 (24 companies). I matched that data with company-reported metrics from quarters ending September 30 or October 31, 2026, rather than imputing missing figures. All correlations are Spearman rank correlations; -1 indicates a perfect inverse ranking, while 0 indicates no monotonic relationship. The scatter plots use a logarithmic payback axis to retain PagerDuty’s 410-month observation without obscuring other companies.

The enterprise proxy covers eight companies reporting approximately $100K+ ARR customer counts, not the growth rate of enterprise revenue itself. NRR covers ten companies with numeric disclosures. Definitions differ (including Figma’s $10K+ paid cohort, Zoom’s enterprise-only cohort, Snowflake’s product revenue retention and Rubrik’s average subscription retention). Datadog’s qualitative low-120s NRR was excluded, rather than estimated. Differing fiscal quarter ends, gross margins, business models, acquisitions and overall ARR growth may affect the results. Because the samples differ, the two correlations are not directly comparable as a test of which factor is more important.

Large-account disclosures: [Datadog](https://investors.datadoghq.com/news-releases/news-release-details/datadog-announces-third-quarter-2026-financial-results/), [Figma](https://www.sec.gov/Archives/edgar/data/1579878/000162828026070272/fig-20260930.htm), [Rubrik](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001943896/1a818730-292c-483f-89d9-58ddbed33812.pdf#page=34), [Procore](https://s21.q4cdn.com/306803720/files/content_files/PCOR-Q3_26-Earnings-Deck.pdf#page=5), [monday.com](https://www.sec.gov/Archives/edgar/data/1845338/000117891326005085/exhibit_99-1.htm), [SentinelOne](https://www.sec.gov/Archives/edgar/data/1583708/000158370826000062/sentineloneq327exhibit991.htm), [UiPath](https://www.sec.gov/Archives/edgar/data/1734722/000173472226000058/path-20261031.htm), [PagerDuty](https://www.sec.gov/Archives/edgar/data/1568100/000156810026000050/pd-20261031.htm).

Additional retention disclosures: [Palantir](https://investors.palantir.com/files/Palantir%20-%20Q3%202026%20Business%20Update.pdf#page=27), [Cloudflare](https://www.sec.gov/Archives/edgar/data/1477333/000147733326000061/cloud-20260930.htm), [Snowflake](https://s26.q4cdn.com/463892824/files/content_files/CORRECTED-TRANSCRIPT_-Snowflake-Inc-SNOW-US-Q3-2027-Earnings-Call-2-December-2026-5_00-PM-ET.pdf#page=8), [Klaviyo](https://www.sec.gov/Archives/edgar/data/1835830/000183583026000045/confidentialfiscalq32026ea.htm), [Zoom](https://www.sec.gov/Archives/edgar/data/1585521/000158552126000170/zm-20261031ex991.htm). Existing links cover Figma, Rubrik, monday.com, UiPath and PagerDuty.

Additional sources: [Datadog Form 10-Q (growth split)](https://investors.datadoghq.com/static-files/ad2a7ebf-ef54-4cd6-83af-dc2c1dc0ae21#page=33); [Palantir Form 10-Q (segment revenue)](https://www.sec.gov/Archives/edgar/data/1321655/000132165526000048/pltr-20260930.htm); [Pavilion x Benchmarkit, 2025 SaaS Performance Benchmarks (p. 25)](https://5242563.fs1.hubspotusercontent-na1.net/hubfs/5242563/Pavilion%20Benchmarkit%202025%20SaaS%20Performance%20Benchmarks.pdf#page=25).

Next research step: build an eight-quarter panel with consistent segment definitions, organic net new ARR, new-logo versus expansion economics, retention and gross margin. That would allow a more useful test of whether growth within enterprise and government accounts is associated with improving payback over time.
