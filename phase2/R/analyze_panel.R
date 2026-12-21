# Read the Phase 2 grid from the repository root or an artifact directory.
# Run: Rscript phase2/R/analyze_panel.R phase2
args <- commandArgs(trailingOnly=TRUE)
root <- if (length(args)) args[[1]] else "phase2"
d <- read.csv(file.path(root,"data","panel.csv"), na.strings=c("","NA"),
              stringsAsFactors=FALSE, check.names=FALSE)
stopifnot(nrow(d)==400L, length(unique(d$ticker))==50L,
          length(unique(d$quarter))==8L, !anyDuplicated(d[c("ticker","quarter")]))
# Explicit eligibility, not silent case deletion. A manual definition audit
# is still required even after a number is present.
d$financial_reviewed <- d$financials_complete_same_end=="yes" &
  d$revenue_usd_evidence=="primary_source_reviewed" &
  d$gross_profit_usd_evidence=="primary_source_reviewed" &
  d$sales_marketing_usd_evidence=="primary_source_reviewed"
# Only derive the proxy where audited ARR endpoints and four reviewed financial
# quarters are present, with aligned end dates and identical ARR scope.
o <- read.csv(file.path(root,"data","observations.csv"), stringsAsFactors=FALSE)
arr <- o[o$metric=="reported_arr_usd",]
arr_key <- paste(arr$ticker, arr$quarter)
quarters <- c("2024Q4","2025Q1","2025Q2","2025Q3","2025Q4","2026Q1","2026Q2","2026Q3")
proxy <- data.frame(ticker=character(), quarter=character(), arr_change_usd=numeric(),
                    ltm_sales_marketing_usd=numeric(), ltm_gross_margin_pct=numeric(),
                    blended_net_arr_efficiency_months=numeric(), stringsAsFactors=FALSE)
for (t in unique(d$ticker)) {
  x <- d[d$ticker==t,]
  x <- x[match(quarters,x$quarter),]
  for (i in 5:8) {
    j <- i-4L
    window <- (i-3L):i
    ends <- match(paste(t, quarters[c(j,i)]), arr_key)
    if (anyNA(ends) || !all(x$financial_reviewed[window])) next
    a <- arr[ends,]
    if (!all(a$evidence=="primary_source_reviewed") || a$scope[1]!=a$scope[2]) next
    if (anyNA(x$financial_period_end[c(j,i)]) || !all(a$period_end==x$financial_period_end[c(j,i)])) next
    dates <- as.Date(x$financial_period_end[j:i])
    if (anyNA(dates) || any(as.numeric(diff(dates))<70 | as.numeric(diff(dates))>110)) next
    delta <- diff(a$value)
    rev <- sum(x$revenue_usd[window]); gp <- sum(x$gross_profit_usd[window])
    spend <- sum(x$sales_marketing_usd[window]); gm <- gp/rev
    if (!is.finite(gm) || delta<=0 || rev<=0 || gm<=0 || gm>1 || spend<0) next
    proxy <- rbind(proxy,data.frame(ticker=t,quarter=quarters[i],arr_change_usd=delta,
      ltm_sales_marketing_usd=spend,ltm_gross_margin_pct=100*gm,
      blended_net_arr_efficiency_months=12*spend/(delta*gm)))
  }
}
write.csv(proxy,file.path(root,"results","proxy_candidates.csv"),row.names=FALSE)
cat("Reviewed blended proxy cases:",nrow(proxy),"across",length(unique(proxy$ticker)),"firms; not true CAC payback.\n")
# A reported new-logo payback figure (not the Phase 1 chart) is the primary outcome.
tested <- !is.na(d$reported_new_logo_cac_payback_months) &
  d$reported_new_logo_cac_payback_months_evidence=="primary_source_reviewed"
# These pair counts are upper bounds: scope reconciliation may remove observations.
gates <- data.frame(
  test=c("Reported new-logo payback with NRR",
         "Reported new-logo payback with large-account growth",
         "Reported new-logo payback with companywide ARR",
         "Reviewed blended net-ARR proxy cases"),
  pairs=c(sum(tested & !is.na(d$nrr_pct)),
          sum(tested & !is.na(d$large_account_growth_yoy_pct)),
          sum(tested & !is.na(d$reported_arr_usd)),
          nrow(proxy)),
  companies=c(length(unique(d$ticker[tested & !is.na(d$nrr_pct)])),
              length(unique(d$ticker[tested & !is.na(d$large_account_growth_yoy_pct)])),
              length(unique(d$ticker[tested & !is.na(d$reported_arr_usd)])),
              length(unique(proxy$ticker))),
  status="NOT ESTIMATED: metric definitions, longitudinal inputs and sample gate not yet met")
write.csv(gates,file.path(root,"results","analysis_readiness.csv"),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(root,"results","session_info.txt"))
print(gates,row.names=FALSE)
cat("PASS: complete candidate grid, explicit readiness report; no unsupported correlations.\n")
