# All charts use base R so the project runs without installing packages.
# Blue: chart or primary company data; gold: explicitly flagged observations.
ink <- "#102638"
blue <- "#2369A5"
gold <- "#D79729"
muted <- "#526B7E"

write_plot <- function(filename, draw) {
  png(filename, width = 1800, height = 1125, res = 180, bg = "white")
  on.exit(dev.off(), add = TRUE)
  par(mar = c(5.6, 5.5, 5.2, 2), family = "sans", col.axis = muted,
      col.lab = ink, col.main = ink, las = 1, xaxs = "r", yaxs = "r")
  draw()
}

scatter_payback <- function(s, x, xlabel, heading, n, rho) {
  y <- s$chart_cac_payback_months
  xx <- s[[x]]
  spread <- diff(range(xx))
  xr <- range(xx) + c(-0.06, 0.35) * spread
  flagged <- s$company %in% c("Palantir", "PagerDuty")
  plot(xx, y, log = "y", type = "n", xlim = xr,
       ylim = c(min(y) * 0.75, max(y) * 1.45),
       main = heading, xlab = xlabel, ylab = "CAC payback (months; log scale)",
       yaxt = "n", bty = "l", cex.main = 1.24)
  yt <- c(3, 5, 10, 20, 40, 80, 160, 320, 500)
  yt <- yt[yt >= min(y) * 0.75 & yt <= max(y) * 1.45]
  abline(h = yt, col = "#E4EBEF", lty = 1)
  axis(2, at = yt, labels = yt, las = 1)
  points(xx, y, pch = 19, col = ifelse(flagged, gold, blue), cex = 1.45)
  # Label the observations individually; close labels get alternate positions.
  # Figma and monday.com in the growth chart remain distinguishable.
  pos <- rep(4, nrow(s))
  pos[s$company %in% c("monday.com", "Procore", "Klaviyo")] <- 2
  pos[s$company %in% c("UiPath", "Rubrik")] <- 1
  text(xx, y, labels = s$company, pos = pos, offset = 0.55, cex = 0.76, col = ink)
  mtext(sprintf("Spearman rho = %.2f | n = %d | exploratory, not causal", rho, n),
        side = 3, line = 0.6, adj = 0, col = muted, cex = 0.9)
  mtext("Source: Matt Aird chart and matched public-company disclosures (article snapshot).",
        side = 1, line = 4.4, adj = 0, cex = 0.73, col = muted)
}

make_charts <- function(d, a, out = "results/generated") {
  write_plot(file.path(out, "01_median_payback.png"), function() {
    m <- a$medians
    bp <- barplot(m$median_payback_months,
                  names.arg = paste0(m$arr_group, "\n(n = ", m$n, ")"),
                  ylim = c(0, 46), col = c(blue, gold),
                  border = NA, ylab = "Median CAC payback (months)",
                  main = "Larger SaaS companies had shorter median payback",
                  cex.main = 1.15, bty = "l", las = 1)
    text(bp, m$median_payback_months + 1.6,
         sprintf("%.1f months", m$median_payback_months), font = 2, col = ink)
    mtext("Calendar Q3 2026 | 24 companies | ARR threshold: $2 billion",
          side = 3, line = 0.65, adj = 0, col = muted)
    mtext("Source: manually transcribed company values from Matt Aird's Sales Science chart.",
          side = 1, line = 4.4, adj = 0, cex = 0.73, col = muted)
  })
  row <- function(label) a$correlations[a$correlations$analysis == label, ]
  write_plot(file.path(out, "02_large_account_growth.png"), function() {
    r <- row("Large-account growth: matched")
    scatter_payback(a$large, "large_customer_growth_yoy_pct",
                    "Growth in approximately $100K+ ARR customer count (YoY %)",
                    "Large-account customer growth and CAC payback", r$n, r$rho)
  })
  write_plot(file.path(out, "03_nrr.png"), function() {
    r <- row("NRR: matched")
    scatter_payback(a$retention, "nrr_pct", "Reported net revenue retention (%)",
                    "Net revenue retention and CAC payback", r$n, r$rho)
  })
  write_plot(file.path(out, "04_palantir_segments.png"), function() {
    p <- read.csv("data/reference/palantir_segments.csv", stringsAsFactors = FALSE)
    vals <- rbind(p$q3_2025_usd_billions, p$q3_2026_usd_billions)
    bp <- barplot(vals, beside = TRUE,
                  names.arg = paste0(p$segment, "\n+", p$reported_growth_yoy_pct, "% YoY"),
                  col = c("#9DB3C4", blue), border = NA, ylim = c(0, 1.58),
                  ylab = "Quarterly revenue (USD billions)",
                  main = "Palantir: commercial and government revenue",
                  cex.main = 1.22, bty = "l")
    text(bp, vals + 0.055, sprintf("$%.2fB", vals), col = ink, font = 2, cex = 0.85)
    legend("topleft", legend = c("Q3 2025", "Q3 2026"), fill = c("#9DB3C4", blue),
           border = NA, bty = "n", horiz = TRUE, text.col = muted)
    mtext("Case study only; no cross-company government-revenue correlation.",
          side = 1, line = 4.4, adj = 0, cex = 0.77, col = muted)
  })
}
