import json
import shutil
import subprocess
from datetime import date

import pytest

from costwire import budget, worksheet

SRC = "USDA AMS Illinois Production Cost Report"
URL = "https://www.ams.usda.gov/mnreports/ams_3195.pdf"


def row(item, price, d, region="IL", unit="$/ton"):
    return {"item": item, "price": price, "unit": unit, "as_of": date.fromisoformat(d),
            "source_name": SRC, "source_url": URL, "region": region}


def test_numbers_match_the_farmdoc_pdf_exactly():
    # Checked Dec 6, 2026 against Tables 1-4, "Fertilizers" row (corn/soy columns)
    want = {"north": (249, 259, 71, 71), "central_high": (263, 273, 77, 77),
            "central_low": (260, 270, 74, 74), "south": (264, 274, 77, 77)}
    for key, vals in want.items():
        got = budget.REGIONS[key][2]
        assert (got["corn_after_soy"], got["corn_after_corn"],
                got["soy_after_corn"], got["soy_after_soy"]) == vals
    assert [budget.REGIONS[k][1] for k in want] == [1, 2, 3, 4]
    assert budget.SOURCE_URL.startswith("https://farmdoc.illinois.edu/")


def test_options_cover_every_region_and_rotation():
    opts = budget.options()
    assert len(opts) == 16
    assert opts[0] == {"key": "north:corn_after_soy", "label": "Northern Illinois, corn after soybeans",
                       "per_acre": 249, "table": 1}
    assert len({o["key"] for o in opts}) == 16


def test_shows_only_while_current():
    assert not budget.is_current(date(2026, 7, 31))
    assert budget.is_current(date(2026, 12, 6))
    assert budget.is_current(date(2027, 12, 31))
    assert not budget.is_current(date(2028, 1, 1))


def test_difference_and_text():
    assert budget.difference(289.3, 263) == pytest.approx((26.3, 10.0))
    assert budget.diff_text(289.3, 263) == "+$26.30 (+10.0%)"
    assert budget.diff_text(200, 249) == "-$49.00 (-19.7%)"
    assert budget.diff_text(263, 263) == "+$0.00 (+0.0%)"
    with pytest.raises(ValueError):
        budget.difference(1, 0)


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_page_diff_text_matches_python():
    cases = [(289.3, 263), (200, 249), (263, 263), (1234.56, 77), (81.21, 274), (12.345, 71)]
    js = worksheet.CALC_JS + budget.DIFF_JS + \
        "console.log(JSON.stringify(%s.map(c => budgetDiffText(c[0], c[1]))));" % json.dumps(cases)
    got = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
    assert got == [budget.diff_text(*c) for c in cases]


def test_worksheet_shows_compare_for_illinois_with_source():
    out = worksheet.render([row("anhydrous", 902.33, "2026-11-30")], on=date(2026, 12, 6))
    assert 'id="ws-budget"' in out and 'id="ws-budget-data"' in out
    assert f'href="{budget.SOURCE_URL}"' in out and "August 2026" in out
    assert "Central Illinois, high-productivity farmland, corn after soybeans: $263.00/acre" in out  # no-JS list
    assert "budgetDiffText" in out
    assert not any(w in out.lower() for w in ("you should", "too high", "too low", "recommend "))


def test_no_compare_without_illinois_prices_or_after_expiry():
    ia_only = worksheet.render([row("anhydrous", 902.33, "2026-11-30", region="IA")], on=date(2026, 12, 6))
    assert 'id="ws-budget"' not in ia_only and "farmdoc.illinois.edu" not in ia_only
    late = worksheet.render([row("anhydrous", 902.33, "2026-11-30")], on=date(2028, 1, 2))
    assert 'id="ws-budget"' not in late and "farmdoc.illinois.edu" not in late


def test_budget_blob_cannot_break_script_tag(monkeypatch):
    monkeypatch.setitem(budget.REGIONS, "north", ("</script><b>x</b>", 1, {"corn_after_soy": 249}))
    out = worksheet.render([row("anhydrous", 902.33, "2026-11-30")], on=date(2026, 12, 6))
    assert "</script><b>x</b>" not in out
