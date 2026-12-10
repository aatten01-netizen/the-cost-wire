from datetime import date

from costwire import loan_sheet, site
from costwire.nass_land import LandRecord

URL_IA = "https://www.ams.usda.gov/mnreports/ams_2863.pdf"
URL_EIA = "https://www.eia.gov/petroleum/gasdiesel/"


def row(item, price, d, region, url=URL_IA, unit="$/ton", name="USDA AMS Iowa Production Cost Report"):
    return {"item": item, "price": price, "unit": unit, "as_of": d,
            "source_name": name, "source_url": url, "region": region}


ROWS = [
    row("anhydrous", 900.0, date(2026, 11, 13), "IA"),
    row("anhydrous", 941.75, date(2026, 11, 27), "IA"),
    row("potash", 480.0, date(2026, 11, 27), "IA"),
    row("onhwy_diesel", 3.9, date(2026, 12, 7), "PADD2", URL_EIA, "$/gal", "EIA"),
]


def test_newest_by_item_picks_latest_and_orders():
    out = loan_sheet.newest_by_item(ROWS, "IA")
    assert [r["item"] for r in out] == ["anhydrous", "potash"]
    assert out[0]["price"] == 941.75


def test_rows_without_https_source_are_left_out():
    bad = ROWS + [row("urea", 600.0, date(2026, 12, 1), "IA", url="ftp://x")]
    assert "urea" not in [r["item"] for r in loan_sheet.newest_by_item(bad, "IA")]


def test_render_shows_numbers_dates_and_sources():
    body = loan_sheet.render(ROWS)
    assert "$941.75/ton" in body and "$900.00" not in body
    assert "Nov 27, 2026" in body and URL_IA in body and URL_EIA in body
    assert "Pro / Team sample" in body
    assert "Newest report on this sheet: Dec 7, 2026." in body
    # states with nothing saved say so instead of guessing
    assert body.count("No published prices saved for this state yet.") == 3
    assert "Cash rent: not loaded yet" in body


def test_cash_rent_shown_when_loaded():
    recs = [LandRecord("cash_rent_cropland", "IA", "", 2025, 251.0, "$/acre", "https://quickstats.nass.usda.gov/x"),
            LandRecord("cash_rent_cropland", "IA", "", 2024, 246.0, "$/acre", "https://quickstats.nass.usda.gov/y"),
            LandRecord("cash_rent_cropland", "IA", "Story", 2025, 300.0, "$/acre", "https://quickstats.nass.usda.gov/z")]
    body = loan_sheet.render(ROWS, recs)
    assert "$251" in body and "$246" not in body and "$300" not in body
    assert "Cash rent: not loaded yet" not in body


def test_empty_data_has_no_numbers():
    body = loan_sheet.render([])
    assert "No prices saved yet." in body and "$" not in body.replace("$/", "")


def test_no_advice_words():
    body = loan_sheet.render(ROWS).lower()
    for word in (" buy ", " sell ", "lock in", "should buy", "recommend"):
        assert word not in body.replace("what to buy or sell", "")


def test_page_and_links_built(tmp_path):
    page = site.loan_sheet_page(ROWS)
    assert "<title>The Cost Wire — 2027 input cost sheet</title>" in page
    assert "@media print" in page
    assert 'href="loan-sheet.html"' in site.pricing_page({})
    assert 'href="loan-sheet.html"' in site.team_page({})


def test_short_source_labels():
    assert loan_sheet.short_source("USDA AMS Illinois Production Cost Report") == "USDA AMS"
    assert loan_sheet.short_source("U.S. Energy Information Administration (EIA)") == "EIA"
    assert loan_sheet.short_source("Other") == "Other"
