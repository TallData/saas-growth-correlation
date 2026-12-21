# Reconstruct the matching workflow from the preserved article dataset.
# The two source tables below are views of the original merged snapshot,
# not independent exports scraped from company websites.

read_snapshot <- function(path = "data/raw/article_snapshot.csv") {
  d <- read.csv(path, stringsAsFactors = FALSE, na.strings = c("", "NA"),
                check.names = FALSE, fileEncoding = "UTF-8")
  required <- c("company", "chart_arr_usd_billions", "chart_cac_payback_months",
                "large_customer_growth_yoy_pct", "large_customer_prior_count",
                "large_customer_current_count", "nrr_pct", "report_period_end",
                "source_for_disclosures", "note")
  stopifnot(identical(names(d), required), nrow(d) == 24L,
            !anyNA(d$company), all(nzchar(d$company)),
            !anyDuplicated(d$company),
            all(is.finite(d$chart_arr_usd_billions)),
            all(is.finite(d$chart_cac_payback_months)),
            all(d$chart_arr_usd_billions > 0),
            all(d$chart_cac_payback_months > 0))
  d
}

prepare_data <- function(snapshot) {
  chart <- snapshot[c("company", "chart_arr_usd_billions",
                      "chart_cac_payback_months")]
  disclosure_columns <- setdiff(names(snapshot), names(chart))
  has_disclosure <- !is.na(snapshot$large_customer_growth_yoy_pct) |
                    !is.na(snapshot$nrr_pct)
  disclosures <- snapshot[has_disclosure, c("company", disclosure_columns)]
  stopifnot(!anyDuplicated(disclosures$company),
            all(disclosures$company %in% chart$company),
            all(!is.na(disclosures$source_for_disclosures)),
            all(grepl("^https://", disclosures$source_for_disclosures)),
            all(disclosures$report_period_end %in% c("2026-09-30", "2026-10-31")))

  # Recalculate where both counts were available. Keep the supplied percentage
  # for the main analysis to reproduce the published ranking exactly. SentinelOne
  # supplied a reported, rounded rate with no prior-period count in the snapshot.
  paired_counts <- complete.cases(disclosures[c("large_customer_prior_count",
                                                "large_customer_current_count")])
  stopifnot(all(disclosures$large_customer_prior_count[paired_counts] > 0),
            all(disclosures$large_customer_current_count[paired_counts] >= 0))
  disclosures$growth_recalculated_pct <- NA_real_
  disclosures$growth_recalculated_pct[paired_counts] <-
    100 * (disclosures$large_customer_current_count[paired_counts] /
           disclosures$large_customer_prior_count[paired_counts] - 1)
  disclosures$growth_difference_pp <- disclosures$large_customer_growth_yoy_pct -
                                       disclosures$growth_recalculated_pct
  # Prior rates were recorded to four decimal places in the supplied snapshot.
  stopifnot(all(abs(disclosures$growth_difference_pp[paired_counts]) < 0.001))
  disclosures$large_growth_basis <- ifelse(
    paired_counts, "Two counts; rate cross-checked",
    ifelse(!is.na(disclosures$large_customer_growth_yoy_pct),
           "Reported rate only", NA_character_))

  # Left join by exact company label; preserve the original chart's order.
  joined <- merge(chart, disclosures, by = "company", all.x = TRUE, sort = FALSE)
  joined <- joined[match(chart$company, joined$company), ]
  rownames(joined) <- NULL
  stopifnot(identical(joined$company, chart$company),
            nrow(joined) == nrow(chart),
            identical(joined$chart_arr_usd_billions, chart$chart_arr_usd_billions),
            identical(joined$chart_cac_payback_months, chart$chart_cac_payback_months))
  joined$arr_group <- ifelse(joined$chart_arr_usd_billions >= 2,
                             "ARR >= $2B", "ARR < $2B")
  list(chart = chart, disclosures = disclosures, joined = joined)
}
