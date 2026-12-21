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
eligible <- !is.na(d$reported_arr_usd) &
  d$reported_arr_usd_evidence=="primary_source_reviewed" & d$financial_reviewed
# A reported new-logo payback figure (not the Phase 1 chart) is the primary outcome.
tested <- !is.na(d$reported_new_logo_cac_payback_months) &
  d$reported_new_logo_cac_payback_months_evidence=="primary_source_reviewed"
# These pair counts are upper bounds: scope reconciliation may remove observations.
gates <- data.frame(
  test=c("Reported new-logo payback with NRR",
         "Reported new-logo payback with large-account growth",
         "Reported new-logo payback with companywide ARR",
         "Candidate inputs for ARR efficiency proxy"),
  pairs=c(sum(tested & !is.na(d$nrr_pct)),
          sum(tested & !is.na(d$large_account_growth_yoy_pct)),
          sum(tested & !is.na(d$reported_arr_usd)),
          sum(eligible)),
  companies=c(length(unique(d$ticker[tested & !is.na(d$nrr_pct)])),
              length(unique(d$ticker[tested & !is.na(d$large_account_growth_yoy_pct)])),
              length(unique(d$ticker[tested & !is.na(d$reported_arr_usd)])),
              length(unique(d$ticker[eligible]))),
  status="NOT ESTIMATED: metric definitions, longitudinal inputs and sample gate not yet met")
write.csv(gates,file.path(root,"results","analysis_readiness.csv"),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(root,"results","session_info.txt"))
print(gates,row.names=FALSE)
cat("PASS: complete candidate grid, explicit readiness report; no unsupported correlations.\n")
