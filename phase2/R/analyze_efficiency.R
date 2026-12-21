# Independently recompute the frozen Phase 2 results in base R.
# Run with Rscript phase2/R/analyze_efficiency.R phase2
args <- commandArgs(trailingOnly=TRUE)
root <- if(length(args)) args[1] else "phase2"
load_csv <- function(path) read.csv(file.path(root,path), stringsAsFactors=FALSE, na.strings=c("","NA"))
d <- load_csv("data/panel.csv")
o <- load_csv("data/observations.csv")
a <- load_csv("data/retention_scope_audit.csv")
expected <- load_csv("results/efficiency_cases.csv")
results <- load_csv("results/efficiency_correlations.csv")
quarters <- c("2024Q4","2025Q1","2025Q2","2025Q3","2025Q4","2026Q1","2026Q2","2026Q3")
stopifnot(nrow(d)==400L,nrow(a)==50L,!anyDuplicated(a$ticker),!anyDuplicated(o[c("ticker","quarter","metric")]))
keys <- paste(o$ticker,o$quarter,o$metric)
test_metric <- function(x,m) {
  ix <- match(paste(x$ticker,x$quarter,m),keys)
  if(anyNA(ix)) return(FALSE)
  all(o$evidence[ix]=="primary_source_reviewed" & o$period_end[ix]==x$financial_period_end & is.finite(o$value[ix]))
}
cases <- do.call(rbind,lapply(sort(unique(d$ticker)),function(t) {
  x <- d[d$ticker==t,]; x <- x[match(quarters,x$quarter),]
  stopifnot(!anyNA(x$quarter),test_metric(x,"revenue_usd"),test_metric(x,"sales_marketing_usd"))
  days <- as.numeric(diff(as.Date(x$financial_period_end)))
  stopifnot(all(days>=70 & days<=110))
  r0 <- sum(x$revenue_usd[1:4]); r1 <- sum(x$revenue_usd[5:8])
  s0 <- sum(x$sales_marketing_usd[1:4]); s1 <- sum(x$sales_marketing_usd[5:8])
  stopifnot(r0>0,s0>0,s1>0)
  delta <- r1-r0
  gp <- if(test_metric(x,"gross_profit_usd")) sum(x$gross_profit_usd[5:8])-sum(x$gross_profit_usd[1:4]) else NA_real_
  z <- a[a$ticker==t,]; nrr <- NA_real_
  if(z$eligible_group!="excluded") {
    i <- match(paste(t,"2025Q3",z$metric),keys)
    stopifnot(!is.na(i),o$evidence[i]=="primary_source_reviewed",o$scope[i]==z$reviewed_scope,o$period_end[i]==x$financial_period_end[4],o$source_url[i]==z$baseline_source_url)
    nrr <- o$value[i]
  }
  data.frame(ticker=t,baseline_end=x$financial_period_end[4],outcome_end=x$financial_period_end[8],prior_ltm_revenue_usd=r0,current_ltm_revenue_usd=r1,prior_ltm_sm_usd=s0,current_ltm_sm_usd=s1,delta_ltm_revenue_usd=delta,delta_ltm_gross_profit_usd=gp,revenue_efficiency=delta/s1,revenue_efficiency_prior_spend=delta/s0,gross_profit_efficiency=gp/s1,baseline_nrr_pct=nrr,retention_group=z$eligible_group,retention_scope=z$reviewed_scope,baseline_source_url=z$baseline_source_url)
}))
stopifnot(identical(cases$ticker,expected$ticker),nrow(cases)==50L,sum(!is.na(cases$gross_profit_efficiency))==49L)
for(n in names(expected)) {
  if(is.numeric(expected[[n]])) stopifnot(isTRUE(all.equal(cases[[n]],expected[[n]],tolerance=1e-9,check.attributes=FALSE))) else stopifnot(identical(cases[[n]],expected[[n]]))
}
# Shared deterministic resampling rule (Park-Miller LCG, each test restarts at seed).
# Cross-language stable integer states are exactly representable as R doubles.
bootstrap <- function(x,y,B=2000L) {
  state <- 20261220; n <- length(x); r <- numeric(B)
  for(b in seq_len(B)) {
    indices <- integer(n)
    for(j in seq_len(n)) {
      state <- (state*16807) %% 2147483647
      indices[j] <- 1L+as.integer(state %% n)
    }
    r[b] <- suppressWarnings(cor(x[indices],y[indices],method="spearman"))
  }
  r <- r[is.finite(r)]
  c(as.numeric(quantile(r,c(.025,.975),type=7)),length(r))
}
recomputed <- results
for(i in seq_len(nrow(results))) {
  r <- results[i,]
  incl <- switch(r$subset,all=rep(TRUE,nrow(cases)),broad=cases$retention_group!="excluded",strict=cases$retention_group=="strict")
  incl <- incl & is.finite(cases[[r$predictor]]) & is.finite(cases[[r$outcome]])
  x <- cases[[r$predictor]][incl]; y <- cases[[r$outcome]][incl]
  stopifnot(sum(incl)==r$companies,paste(cases$ticker[incl],collapse=";")==r$tickers)
  est <- if(length(x)>=15L) suppressWarnings(cor(x,y,method="spearman")) else NA_real_
  if(is.finite(est)) {
    ci <- bootstrap(x,y)
    stopifnot(abs(est-r$spearman_rho)<1e-8,abs(ci[1]-r$ci_95_low)<1e-8,abs(ci[2]-r$ci_95_high)<1e-8,ci[3]==r$bootstrap_valid)
    recomputed$spearman_rho[i] <- est
    recomputed$ci_95_low[i] <- ci[1]; recomputed$ci_95_high[i] <- ci[2]
  } else stopifnot(is.na(r$spearman_rho),r$status=="not_estimated_gate_or_constant")
}
write.csv(recomputed,file.path(root,"results","efficiency_correlations_R.csv"),row.names=FALSE)
write.csv(cases,file.path(root,"results","efficiency_cases_R.csv"),row.names=FALSE)
print(recomputed[c("test","companies","spearman_rho","ci_95_low","ci_95_high")],row.names=FALSE)
cat("PASS: R independently reproduced 50 company efficiency cases, eligibility, ranks and bootstrap intervals. Exploratory only.\n")
z <- cases[cases$retention_group=="strict",]
png(file.path(root,"results","nrr_vs_efficiency.png"),width=1400,height=1000,res=150)
par(mar=c(5,5,4,2))
plot(z$baseline_nrr_pct,z$revenue_efficiency,pch=19,col="#147D92",cex=1.5,
     xlab="Baseline net retention (%)",ylab="Incremental LTM GAAP revenue / current LTM S&M",
     main="Phase 2: baseline retention and subsequent growth efficiency",
     sub="15 companies | Spearman rho = 0.81 | Exploratory, not CAC payback")
abline(h=0,lty=3,col="gray60")
text(z$baseline_nrr_pct,z$revenue_efficiency,labels=z$ticker,pos=3,cex=.7)
dev.off()
