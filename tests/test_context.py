from datetime import date

from costwire import accuracy, brief, context, state_brief

FB_URL = ("https://www.fb.org/intel/markets/"
          "farm-bureau-survey-reveals-real-impact-of-fertilizer-availability-and-price")


def fact(**kw):
    f = {"text": "A sourced fact.", "source_name": "Some Source",
         "source_url": "https://example.org/x", "published": date(2026, 4, 14),
         "show_until": date(2027, 3, 31)}
    f.update(kw)
    return f


def result(item="anhydrous", region="IA"):
    return {"item": item, "region": region, "price": 900.0, "unit": "$/ton",
            "as_of": date(2026, 11, 26), "source_name": "USDA AMS Iowa Production Cost Report",
            "source_url": "https://www.ams.usda.gov/mnreports/ams_2863.pdf",
            "change_2w": None, "pct_2w": None, "change_1y": None, "pct_1y": None}


def test_every_shipped_fact_is_valid_and_sourced():
    assert context.FACTS
    for f in context.FACTS:
        assert context.is_valid(f)
        assert f["published"] <= f["show_until"]


def test_afbf_fact_matches_source_wording():
    f = context.FACTS[0]
    assert f["source_url"] == FB_URL
    assert f["published"] == date(2026, 4, 14)
    assert "around 70%" in f["text"] and "48%" in f["text"] and "Midwest" in f["text"]
    assert "5,700" in f["text"] and "April 3-11, 2026" in f["text"]


def test_no_advice_words_in_facts():
    for f in context.FACTS:
        low = f["text"].lower()
        for word in ("buy now", "sell", "should", "recommend", "lock in"):
            assert word not in low


def test_invalid_facts_are_dropped():
    on = date(2026, 12, 1)
    assert context.current(on, [fact(source_url="http://example.org")]) == []
    assert context.current(on, [fact(source_url="")]) == []
    assert context.current(on, [fact(published=None)]) == []
    assert context.current(on, [fact(text="")]) == []
    assert len(context.current(on, [fact()])) == 1


def test_date_window():
    f = fact()
    assert context.current(date(2026, 4, 13), [f]) == []        # before published
    assert context.current(date(2026, 4, 14), [f]) == [f]
    assert context.current(date(2027, 3, 31), [f]) == [f]
    assert context.current(date(2027, 4, 1), [f]) == []         # expired: drops off


def test_brief_shows_context_with_source_and_date():
    b = brief.build([result()], date(2026, 11, 30))
    md = brief.to_markdown(b)
    assert "## Context" in md
    assert f"[American Farm Bureau Federation, Market Intel, Apr 14, 2026]({FB_URL})" in md
    html = brief.to_html(b)
    assert "<h2>Context</h2>" in html and FB_URL in html
    assert accuracy.check_context(md) == []


def test_brief_after_expiry_has_no_context():
    md = brief.to_markdown(brief.build([result()], date(2027, 7, 1)))
    assert "## Context" not in md
    assert accuracy.check_context(md) == []


def test_accuracy_catches_changed_or_missing_line():
    md = brief.to_markdown(brief.build([result()], date(2026, 11, 30)))
    assert accuracy.check_context(md.replace("48%", "38%"))
    lines = [l for l in md.splitlines() if not l.startswith("- In an American Farm Bureau")]
    assert any("missing" in p for p in accuracy.check_context("\n".join(lines)))


def test_brief_date_read_from_title():
    assert accuracy.brief_date_of("# The Cost Wire — week of Nov 30, 2026\n") == date(2026, 11, 30)
    assert accuracy.brief_date_of("# The Cost Wire — Iowa edition, week of Dec 7, 2026") == date(2026, 12, 7)
    assert accuracy.brief_date_of("no title") is None


def test_state_edition_includes_context():
    out = state_brief.build_edition([result()], "IA", date(2026, 11, 30))
    assert out is not None
    assert "## Context" in out[1]


def test_ers_2027_corn_forecast_matches_ers_file():
    """Every number in the ERS fact must be in ERS's own CSV (tests/samples), exactly."""
    import csv
    from pathlib import Path
    path = Path(__file__).parent / "samples" / "ers_cop_forecasts_2026f_2027f.csv"
    vals = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            if r["Commodity"] == "Corn" and r["Region"] == "U.S. total":
                vals[(r["Item"], r["Year"])] = r["Value"]
    fact = next(f for f in context.FACTS if "Economic Research Service" in f["source_name"])
    for key in [("Total, costs listed", "2027F"), ("Total, costs listed", "2026F"),
                ("Total, operating costs", "2027F"), ("Fertilizer", "2027F"), ("Fertilizer", "2026F")]:
        assert f"${vals[key]}" in fact["text"], key
    assert "buy" not in fact["text"].lower() and "sell" not in fact["text"].lower()
