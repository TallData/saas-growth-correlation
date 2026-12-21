# Spearman rho is the Pearson correlation of average ranks (ties share ranks).
# Complete cases are selected separately for each comparison; no imputation.

pairwise_sample <- function(d, x, y = "chart_cac_payback_months", exclude = character()) {
  d[!(d$company %in% exclude) & complete.cases(d[c(x, y)]), , drop = FALSE]
}

spearman_result <- function(d, x, label, exclude = character(),
                            y = "chart_cac_payback_months") {
  s <- pairwise_sample(d, x, y, exclude)
  stopifnot(nrow(s) >= 3L, length(unique(s[[x]])) > 1L,
            length(unique(s[[y]])) > 1L)
  rx <- rank(s[[x]], ties.method = "average")
  ry <- rank(s[[y]], ties.method = "average")
  rho <- cor(s[[x]], s[[y]], method = "spearman")
  stopifnot(isTRUE(all.equal(rho, cor(rx, ry), tolerance = 1e-12)))
  list(
    summary = data.frame(analysis = label, predictor = x, n = nrow(s),
                         rho = unname(rho),
                         exclusions = paste(exclude, collapse = "; "),
                         stringsAsFactors = FALSE),
    ranks = data.frame(analysis = label, company = s$company,
                       predictor = x, predictor_value = s[[x]],
                       payback_months = s[[y]], predictor_rank = rx,
                       payback_rank = ry, stringsAsFactors = FALSE)
  )
}

analyze <- function(d) {
  large <- pairwise_sample(d, "large_customer_growth_yoy_pct")
  retention <- pairwise_sample(d, "nrr_pct")
  analyses <- list(
    spearman_result(d, "chart_arr_usd_billions", "ARR size: all companies"),
    spearman_result(d, "large_customer_growth_yoy_pct", "Large-account growth: matched"),
    spearman_result(d, "large_customer_growth_yoy_pct",
                    "Large-account growth: excluding PagerDuty", "PagerDuty"),
    spearman_result(large, "chart_arr_usd_billions", "ARR size: large-account matched"),
    spearman_result(d, "nrr_pct", "NRR: matched"),
    spearman_result(d, "nrr_pct", "NRR: excluding Palantir and PagerDuty",
                    c("Palantir", "PagerDuty"))
  )
  groups <- c("ARR >= $2B", "ARR < $2B")
  medians <- do.call(rbind, lapply(groups, function(g) {
    v <- d$chart_cac_payback_months[d$arr_group == g]
    data.frame(arr_group = g, n = length(v), median_payback_months = median(v))
  }))
  loo <- do.call(rbind, lapply(c("large_customer_growth_yoy_pct", "nrr_pct"),
                              function(x) {
    s <- pairwise_sample(d, x)
    do.call(rbind, lapply(s$company, function(company) {
      res <- spearman_result(s, x, x, company)$summary
      data.frame(predictor = x, omitted_company = company, n = res$n, rho = res$rho)
    }))
  }))
  coverage <- data.frame(company = d$company, arr_group = d$arr_group,
                         in_size_sample = TRUE,
                         in_large_account_sample = !is.na(d$large_customer_growth_yoy_pct),
                         in_nrr_sample = !is.na(d$nrr_pct),
                         source_for_disclosures = d$source_for_disclosures,
                         note = d$note)
  list(correlations = do.call(rbind, lapply(analyses, function(x) x$summary)),
       ranks = do.call(rbind, lapply(analyses, function(x) x$ranks)),
       medians = medians, leave_one_out = loo, coverage = coverage,
       large = large, retention = retention)
}
