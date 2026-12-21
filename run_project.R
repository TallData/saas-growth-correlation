# In RStudio, open the .Rproj file and run source("run_project.R").
# From a terminal in the project root, run Rscript run_project.R.
stopifnot(file.exists("SaaS_Growth_Correlation.Rproj"))
source("R/01_prepare_data.R")
source("R/02_analyze.R")
source("R/03_charts.R")
source("tests/test_reproduction.R")

out <- "results/generated"
dir.create(out, recursive = TRUE, showWarnings = FALSE)
prepared <- prepare_data(read_snapshot())
a <- analyze(prepared$joined)
check_reproduction(prepared, a)

export <- function(x, filename) {
  write.csv(x, file.path(out, filename), row.names = FALSE, na = "")
}
export(prepared$chart, "chart_transcription_view.csv")
export(prepared$disclosures, "disclosures_view.csv")
export(prepared$joined, "matched_company_data.csv")
export(a$coverage, "sample_coverage.csv")
export(a$medians, "group_medians.csv")
export(a$correlations, "correlations.csv")
export(a$ranks, "rank_workings.csv")
export(a$leave_one_out, "leave_one_out.csv")
make_charts(prepared$joined, a, out)
capture.output(sessionInfo(), file = file.path(out, "session_info.txt"))
print(a$medians, row.names = FALSE)
print(a$correlations[c("analysis", "n", "rho")], row.names = FALSE, digits = 4)
message("Done. Review results/generated/ for tables, charts and session details.")
