# Independent base-R reconstruction and verification of committed Phase 3 results.
# Run from repo root: Rscript phase3/R/analyze_phase3.R
options(stringsAsFactors=FALSE)
read <- function(p) read.csv(p, na.strings=c("", "NA"), check.names=FALSE)
eq <- function(a,b,label,tol=2e-7) {
  if (is.numeric(a) && is.numeric(b)) {
    ok <- length(a)==length(b) && identical(unname(is.na(a)),unname(is.na(b))) &&
      all(abs(a[!is.na(a)]-b[!is.na(b)]) <= tol*pmax(1,abs(b[!is.na(b)])))
  } else ok <- identical(as.character(a),as.character(b))
  if (!ok) stop(paste("Mismatch:",label))
}
E <- read("phase2/results/efficiency_cases.csv")
U <- read("phase2/data/universe.csv")
P <- read("phase2/data/panel.csv")
G <- read("phase3/data/prior_growth_pairs.csv")
A <- read("phase3/data/retention_additions.csv")
C <- read("phase3/data/model_cases.csv")
M <- read("phase3/results/models.csv")
B <- read("phase3/results/coefficients.csv")
L <- read("phase3/results/leave_one_out.csv")
stopifnot(nrow(U)==50, nrow(C)==50, !anyDuplicated(U$ticker), !anyDuplicated(C$ticker),
          nrow(P)==400, nrow(G)==34, !anyDuplicated(G$ticker),
          nrow(A)==15, !anyDuplicated(paste(A$ticker,A$class)),
          all(G$ticker %in% U$ticker), all(A$ticker %in% U$ticker))
D <- E[match(sort(U$ticker),E$ticker),]
stopifnot(!anyNA(D$ticker))
D$model_flag <- U$model_flag[match(D$ticker,U$ticker)]
D$ln_size <- log(D$prior_ltm_revenue_usd/1e9)
D$non_subscription_model <- as.integer(D$model_flag!="subscription")
D$prior_quarter_yoy_growth <- NA_real_
for (i in seq_len(nrow(G))) {
  j <- match(G$ticker[i],D$ticker)
  q <- P[P$ticker==G$ticker[i] & P$quarter=="2025Q3",]
  stopifnot(nrow(q)==1, G$baseline_end[i]==D$baseline_end[j],
    q$financial_period_end==G$baseline_end[i],
    as.numeric(as.Date(G$baseline_end[i])-as.Date(G$prior_year_end[i])) %in% 350:380,
    q$revenue_usd==G$current_quarter_revenue_reported[i]*G$statement_multiplier[i],
    G$prior_quarter_revenue_reported[i]>0, !is.na(G$source_url[i]))
  D$prior_quarter_yoy_growth[j] <- G$current_quarter_revenue_reported[i]/G$prior_quarter_revenue_reported[i]-1
}
D$realized_ltm_yoy_growth <- D$current_ltm_revenue_usd/D$prior_ltm_revenue_usd-1
D$sm_intensity <- D$current_ltm_sm_usd/D$current_ltm_revenue_usd
D$prior_spend_efficiency <- D$revenue_efficiency_prior_spend
D$phase2_strict_nrr_pct <- ifelse(D$retention_group=="strict",D$baseline_nrr_pct,NA_real_)
D$aligned_nrr_pct <- D$baseline_nrr_pct
D$aligned_class <- ifelse(D$retention_group=="broad_only","broad",ifelse(D$retention_group=="excluded","none",D$retention_group))
D$dated_nrr_pct <- D$dated_days_before_baseline <- rep(NA_real_,nrow(D))
D$dated_end <- rep(NA_character_,nrow(D))
for(i in seq_len(nrow(A))) {
  j <- match(A$ticker[i],D$ticker)
  stopifnot(!is.na(A$source_url[i]), !is.na(A$definition_url[i]), A$value_pct[i]>0)
  if(A$class[i] %in% c("strict","broad")) {
    stopifnot(A$retention_end[i]==D$baseline_end[j])
    D$aligned_nrr_pct[j] <- A$value_pct[i]
    D$aligned_class[j] <- A$class[i]
  } else if(A$class[i]=="dated") {
    days <- as.numeric(as.Date(D$baseline_end[j])-as.Date(A$retention_end[i]))
    stopifnot(days %in% 1:275)
    D$dated_nrr_pct[j] <- A$value_pct[i]
    D$dated_end[j] <- A$retention_end[i]
    D$dated_days_before_baseline[j] <- days
  } else stopifnot(A$class[i]=="not_modelled")
}
D$strict_nrr_pct <- ifelse(D$aligned_class=="strict",D$aligned_nrr_pct,NA_real_)
D$broad_nrr_pct <- ifelse(D$aligned_class %in% c("strict","broad"),D$aligned_nrr_pct,NA_real_)
D$dated_comparable_nrr_pct <- ifelse(!is.na(D$strict_nrr_pct),D$strict_nrr_pct,D$dated_nrr_pct)
D$full_expanded_nrr_pct <- ifelse(!is.na(D$broad_nrr_pct),D$broad_nrr_pct,D$dated_nrr_pct)
pred <- c(phase2_original="phase2_strict_nrr_pct",strict="strict_nrr_pct",broad_aligned="broad_nrr_pct",
          dated_comparable="dated_comparable_nrr_pct",full_expanded="full_expanded_nrr_pct")
stopifnot(identical(as.integer(colSums(!is.na(D[unname(pred)]))),c(15L,16L,28L,22L,33L)),
          all(!is.na(D$prior_quarter_yoy_growth[!is.na(D$full_expanded_nrr_pct)])),
          is.na(D$gross_profit_efficiency[D$ticker=="APPF"]),
          !any(!is.na(D$full_expanded_nrr_pct[D$ticker=="ALKT"])))
for (column in c("ticker","baseline_end","outcome_end","model_flag","prior_ltm_revenue_usd",
  "current_ltm_revenue_usd","current_ltm_sm_usd","ln_size","non_subscription_model",
  "prior_quarter_yoy_growth","realized_ltm_yoy_growth","revenue_efficiency","gross_profit_efficiency",
  "prior_spend_efficiency","sm_intensity","aligned_nrr_pct","aligned_class","dated_nrr_pct",
  "dated_end","dated_days_before_baseline",unname(pred))) eq(D[[column]],C[[column]],column)
# Independent calculation from raw reconstructed cases, not rounded snapshot.
spec <- list()
main <- c("ln_size","non_subscription_model","prior_quarter_yoy_growth")
add <- function(s,m,y,co) spec[[length(spec)+1L]] <<- list(sample=s,model=m,outcome=y,controls=co)
for(s in names(pred)) {
  add(s,"unadjusted","revenue_efficiency",character())
  add(s,"size_model","revenue_efficiency",main[1:2])
  add(s,"full_pre_growth","revenue_efficiency",main)
}
for(s in c("strict","dated_comparable","broad_aligned","full_expanded")) {
  add(s,"gross_profit","gross_profit_efficiency",main)
  add(s,"prior_spend","prior_spend_efficiency",main)
  add(s,"realized_growth","revenue_efficiency",c(main,"realized_ltm_yoy_growth"))
  add(s,"conditional_spend_intensity","sm_intensity",c(main,"realized_ltm_yoy_growth"))
}
stopifnot(length(spec)==nrow(M))
bc <- lc <- 0L
for(i in seq_along(spec)) {
  a <- spec[[i]]; m <- M[i,]; co <- a$controls
  stopifnot(m$sample==a$sample,m$model==a$model,m$outcome==a$outcome,
            if(length(co)) m$controls==paste(co,collapse=";") else is.na(m$controls))
  fields <- c(pred[[a$sample]],a$outcome,co)
  d <- D[complete.cases(D[fields]),]
  y <- d[[a$outcome]]; x <- d[[pred[[a$sample]]]]/10
  Z <- as.matrix(d[co]); X <- cbind(1,x,Z)
  n <- nrow(X); p <- ncol(X); df <- n-p; sub <- sum(d$non_subscription_model==0)
  stopifnot(n==m$n,df==m$df,sub==m$subscription,n-sub==m$mixed_or_consumption,
            paste(d$ticker,collapse=";")==m$tickers)
  eligible <- n>=15 && df>=10 && qr(X)$rank==p && (!length(co)||min(sub,n-sub)>=3)
  if(!eligible) {
    stopifnot(m$status=="not_estimated_gate",is.na(m$nrr_beta_per_10pp)); next
  }
  stopifnot(m$status==(if(n<25) "estimated_exploratory_small_n" else "estimated_exploratory"))
  fit <- lm.fit(X,y); b <- fit$coefficients; e <- fit$residuals
  iv <- solve(crossprod(X)); h <- rowSums((X%*%iv)*X)
  cov <- iv%*%crossprod(X,X*(e/(1-h))^2)%*%iv
  se <- sqrt(diag(cov)); q <- qt(.975,df); lo <- b-q*se; hi <- b+q*se; pv <- 2*pt(-abs(b/se),df)
  r2 <- 1-sum(e^2)/sum((y-mean(y))^2); adj <- 1-(1-r2)*(n-1)/df
  cooks <- (e^2/(p*sum(e^2)/df))*h/(1-h)^2
  vif <- max(sapply(2:p,function(j) sum((X[,j]-mean(X[,j]))^2)/
                  sum(lm.fit(X[,-j,drop=FALSE],X[,j])$residuals^2)))
  raw <- cor(rank(x),rank(y))
  if(length(co)) {
    zrank <- cbind(1,apply(Z,2,rank))
    partial <- cor(lm.fit(zrank,rank(x))$residuals,lm.fit(zrank,rank(y))$residuals)
  } else partial <- raw
  values <- c(nrr_beta_per_10pp=b[2],hc3_se=se[2],ci95_low=lo[2],ci95_high=hi[2],p_value=pv[2],
    raw_spearman=raw,partial_spearman=partial,r_squared=r2,adj_r_squared=adj,max_vif=vif,max_cooks=max(cooks))
  # Drop R's coefficient names before assigning the expected column names.
  names(values) <- c("nrr_beta_per_10pp","hc3_se","ci95_low","ci95_high","p_value","raw_spearman",
                    "partial_spearman","r_squared","adj_r_squared","max_vif","max_cooks")
  for(col in names(values)) eq(unname(values[col]),m[[col]],paste(a$sample,a$model,col))
  terms <- c("intercept","nrr_per_10pp",co)
  for(j in seq_len(p)) {
    bc <- bc+1L; row <- B[bc,]
    stopifnot(row$sample==a$sample,row$model==a$model,row$term==terms[j])
    eq(c(b[j],se[j],lo[j],hi[j],pv[j]),unlist(row[c("beta","hc3_se","ci95_low","ci95_high","p_value")]),paste(a$sample,a$model,terms[j]))
  }
  if(a$model=="full_pre_growth") {
    slopes <- numeric()
    for(j in seq_len(n)) {
      xx <- X[-j,,drop=FALSE]; yy <- y[-j]
      if(qr(xx)$rank!=p) next
      slope <- lm.fit(xx,yy)$coefficients[2]; slopes <- c(slopes,slope)
      lc <- lc+1L; row <- L[lc,]
      stopifnot(row$sample==a$sample,row$omitted_ticker==d$ticker[j],row$n==n-1)
      eq(c(slope,cooks[j]),c(row$beta,row$cooks_distance),paste(a$sample,d$ticker[j],"leave-one-out"))
    }
    eq(c(min(slopes),max(slopes)),c(m$loo_min,m$loo_max),paste(a$sample,"loo range"))
  }
}
stopifnot(bc==nrow(B),lc==nrow(L))
cat("PASS: 50 company cases, 34 source-reconciled prior growth pairs, 15 retention overlays,",
    nrow(M),"model specifications,",bc,"coefficient rows,",lc,"leave-one-out rows.\n")
print(M[M$model=="full_pre_growth",c("sample","n","nrr_beta_per_10pp","ci95_low","ci95_high","partial_spearman")],row.names=FALSE)
