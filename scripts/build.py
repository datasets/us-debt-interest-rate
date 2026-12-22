"""Build the average interest rate on US Treasury debt, monthly since January 2001, from the US Treasury's
Fiscal Data API (Average Interest Rates on U.S. Treasury Securities).

Writes data/average-rates.csv (one row per month, the main types of debt side by side) and
data/average-rates-by-security.csv (every security type, long format).
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = ("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/avg_interest_rates"
       "?format=csv&sort=record_date,src_line_nbr&page%5Bsize%5D=10000")
# The source has changed spellings and names over time; each maps to one label here
NAMES = {"TotalMarketable": "Total marketable", "Total Marketable": "Total marketable",
         "Total Non-marketable": "Total non-marketable", "Total Interest-bearing Debt": "All interest-bearing debt"}

WIDE = {"all_debt": "All interest-bearing debt", "bills": "Treasury Bills", "notes": "Treasury Notes",
        "bonds": "Treasury Bonds", "tips": "Treasury Inflation-Protected Securities (TIPS)",
        "floating_rate_notes": "Treasury Floating Rate Notes (FRN)", "total_marketable": "Total marketable",
        "total_non_marketable": "Total non-marketable"}


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "DataHub (+https://datahub.io)"})
    text = urllib.request.urlopen(req, timeout=120).read().decode("utf-8-sig")
    raw = list(csv.DictReader(io.StringIO(text)))
    need = {"record_date", "security_type_desc", "security_desc", "avg_interest_rate_amt"}
    assert raw and need <= set(raw[0]), list(raw[0]) if raw else "empty"
    assert 5000 < len(raw) < 10000, len(raw)
    rates, rows = {}, []
    for r in raw:
        rate = r["avg_interest_rate_amt"]
        if rate in ("null", ""):  # rows the source lists without a rate
            continue
        assert 0 <= float(rate) < 15, r
        name = NAMES.get(r["security_desc"], r["security_desc"])
        key = (r["record_date"], name)
        assert key not in rates, key
        rates[key] = rate
        rows.append({"date": r["record_date"], "security_type": r["security_type_desc"], "security": name, "average_rate": rate})
    months = sorted({r["date"] for r in rows})
    assert months[0] == "2001-01-31"
    n = (int(months[-1][:4]) - 2001) * 12 + int(months[-1][5:7])
    assert len(months) == n, "a month is missing"
    assert all((m, WIDE["all_debt"]) in rates for m in months)
    wide = [{"date": m, **{c: rates.get((m, s), "") for c, s in WIDE.items()}} for m in months]
    for name, out in (("average-rates", wide), ("average-rates-by-security", rows)):
        with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(out)
    print(f"{len(wide)} months to {months[-1]}, {len(rows)} month-security rows")


if __name__ == "__main__":
    main()
