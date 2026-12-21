# Run via run_project.R after the original snapshot is loaded and analyzed.
check_reproduction <- function(prepared, a) {
  expected <- read.csv("data/reference/expected_correlations.csv", stringsAsFactors = FALSE)
  actual <- a$correlations
  stopifnot(identical(actual$analysis, expected$analysis),
            all(actual$n == expected$n),
            max(abs(actual$rho - expected$expected_rho)) < 1e-10,
            all(a$medians$n == c(15, 9)),
            isTRUE(all.equal(a$medians$median_payback_months, c(22.1, 35))),
            nrow(a$large) == 8L, nrow(a$retention) == 10L,
            nrow(a$leave_one_out) == 18L,
            sum(complete.cases(prepared$disclosures[c("large_customer_prior_count",
                                                       "large_customer_current_count")])) == 7L,
            !("Datadog" %in% a$retention$company),
            "PagerDuty" %in% a$large$company,
            "PagerDuty" %in% a$retention$company,
            all(is.na(prepared$joined$nrr_pct[prepared$joined$company == "Datadog"])),
            prepared$joined$arr_group[prepared$joined$company == "UiPath"] == "ARR < $2B",
            all(a$correlations$rho >= -1 & a$correlations$rho <= 1))
  message("PASS: dataset, cohort sizes, rank calculations, group medians, exclusions, and expected correlations.")
  invisible(TRUE)
}
