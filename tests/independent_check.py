"""Independent, dependency-free numeric cross-check. Not the main R workflow.

From the project directory: python3 tests/independent_check.py
Outputs are prefixed by the path results/reference rather than results/generated.
"""
import csv
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "reference"
OUT.mkdir(parents=True, exist_ok=True)

def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def write_csv(filename, rows):
    assert rows
    with (OUT / filename).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def ranks(values):
    order = sorted(range(len(values)), key=values.__getitem__)
    result = [0.0] * len(values)
    start = 0
    while start < len(order):
        end = start + 1
        while end < len(order) and values[order[start]] == values[order[end]]:
            end += 1
        rank = (start + 1 + end) / 2
        for index in order[start:end]:
            result[index] = rank
        start = end
    return result

def pearson(a, b):
    ma, mb = statistics.mean(a), statistics.mean(b)
    centered_a, centered_b = [x-ma for x in a], [y-mb for y in b]
    return sum(x*y for x, y in zip(centered_a, centered_b)) / math.sqrt(
        sum(x*x for x in centered_a) * sum(y*y for y in centered_b))

def sample(data, metric, omit=()):
    return [row for row in data if row[metric] != "" and row["company"] not in omit]

def estimate(data, metric, label, omit=()):
    matched = sample(data, metric, omit)
    x = [float(row[metric]) for row in matched]
    y = [float(row["chart_cac_payback_months"]) for row in matched]
    rx, ry = ranks(x), ranks(y)
    result = dict(analysis=label, predictor=metric, n=len(matched),
                  rho=pearson(rx, ry), exclusions="; ".join(omit))
    workings = [dict(analysis=label, company=row["company"], predictor=metric,
                     predictor_value=x[i], payback_months=y[i],
                     predictor_rank=rx[i], payback_rank=ry[i])
                for i, row in enumerate(matched)]
    return result, workings

def main():
    data = read_csv(ROOT / "data" / "raw" / "article_snapshot.csv")
    assert len(data) == len({r["company"] for r in data}) == 24
    growth, arr, nrr = ("large_customer_growth_yoy_pct", "chart_arr_usd_billions", "nrr_pct")
    assert all(float(r[arr]) > 0 and float(r["chart_cac_payback_months"]) > 0 for r in data)
    large = sample(data, growth)
    retention = sample(data, nrr)
    assert len(large) == 8 and len(retention) == 10
    assert "Datadog" not in {r["company"] for r in retention}
    assert sum(bool(r[growth]) and bool(r[nrr]) for r in data) == 5
    estimates = [
        estimate(data, arr, "ARR size: all companies"),
        estimate(data, growth, "Large-account growth: matched"),
        estimate(data, growth, "Large-account growth: excluding PagerDuty", ("PagerDuty",)),
        estimate(large, arr, "ARR size: large-account matched"),
        estimate(data, nrr, "NRR: matched"),
        estimate(data, nrr, "NRR: excluding Palantir and PagerDuty", ("Palantir", "PagerDuty")),
    ]
    summaries = [est[0] for est in estimates]
    expected = read_csv(ROOT / "data" / "reference" / "expected_correlations.csv")
    for actual, benchmark in zip(summaries, expected):
        assert actual["analysis"] == benchmark["analysis"]
        assert actual["n"] == int(benchmark["n"])
        assert abs(actual["rho"] - float(benchmark["expected_rho"])) < 1e-10
    write_csv("correlations.csv", summaries)
    write_csv("rank_workings.csv", [row for _, rows in estimates for row in rows])

    medians = []
    for label, condition in (("ARR >= $2B", lambda x: x >= 2), ("ARR < $2B", lambda x: x < 2)):
        vals = [float(r["chart_cac_payback_months"]) for r in data if condition(float(r[arr]))]
        medians.append(dict(arr_group=label, n=len(vals), median_payback_months=statistics.median(vals)))
    assert [(r["n"], r["median_payback_months"]) for r in medians] == [(15, 22.1), (9, 35)]
    write_csv("group_medians.csv", medians)

    audit = []
    for row in large:
        prev, curr = row["large_customer_prior_count"], row["large_customer_current_count"]
        computed = 100 * (float(curr)/float(prev)-1) if prev and curr else None
        diff = float(row[growth])-computed if computed is not None else None
        assert diff is None or abs(diff) < 0.001
        audit.append(dict(company=row["company"], prior_count=prev, current_count=curr,
                          supplied_growth_pct=row[growth], recalculated_growth_pct=computed,
                          difference_pp=diff, basis="Paired counts" if computed is not None else "Reported only"))
    assert sum(r["recalculated_growth_pct"] is not None for r in audit) == 7
    write_csv("growth_rate_audit.csv", audit)

    loo = []
    for metric in (growth, nrr):
        for row in sample(data, metric):
            result, _ = estimate(data, metric, metric, (row["company"],))
            loo.append(dict(predictor=metric, omitted_company=row["company"], n=result["n"], rho=result["rho"]))
    write_csv("leave_one_out.csv", loo)
    write_csv("sample_coverage.csv", [
        dict(company=r["company"], arr_group="ARR >= $2B" if float(r[arr]) >= 2 else "ARR < $2B",
             in_size_sample=True, in_large_account_sample=bool(r[growth]),
             in_nrr_sample=bool(r[nrr]), source_for_disclosures=r["source_for_disclosures"], note=r["note"])
        for r in data
    ])
    print("PASS: 24 companies, 6 correlations, both medians, 7 count-based growth rates, sample coverage.")
    for r in summaries:
        print(f'{r["analysis"]:47} n={r["n"]:2} rho={r["rho"]: .4f}')
    for metric in (growth, nrr):
        values = [r["rho"] for r in loo if r["predictor"] == metric]
        print(f"Leave-one-out range for {metric}: {min(values):.4f} to {max(values):.4f}")

if __name__ == "__main__":
    main()
