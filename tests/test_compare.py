import datetime as dt

from costwire import compare, pricing, site

FRESH = compare.CHECKED + dt.timedelta(days=10)
ON = {"COMPARE_LIVE": "yes"}


def test_hidden_by_default():
    assert compare.render({}, FRESH) == ""
    assert "compare-h" not in pricing.render({})


def test_needs_andy_switch():
    assert not compare.is_live({"COMPARE_LIVE": "no"}, FRESH)
    assert compare.is_live({"COMPARE_LIVE": " YES "}, FRESH)


def test_hides_itself_when_check_is_stale():
    old = compare.CHECKED + dt.timedelta(days=compare.MAX_AGE_DAYS + 1)
    assert compare.render(ON, old) == ""
    edge = compare.CHECKED + dt.timedelta(days=compare.MAX_AGE_DAYS)
    assert compare.render(ON, edge) != ""


def test_hidden_if_build_date_before_check():
    assert compare.render(ON, compare.CHECKED - dt.timedelta(days=1)) == ""


def test_every_dtn_claim_is_linked_and_dated():
    out = compare.render(ON, FRESH)
    assert compare.DTN_PRICE_TEXT in out and f'href="{compare.DTN_PRICE_URL}"' in out
    assert f'href="{compare.DTN_INDEX_URL}"' in out
    assert "Dec 5, 2026" in out and "Nov 4, 2026" in out
    assert compare.DTN_PRICE_URL.startswith("https://") and compare.DTN_INDEX_URL.startswith("https://")


def test_shows_our_price_from_pricing_module():
    out = compare.render(ON, FRESH)
    assert f"${pricing.PRO_MONTHLY}/month" in out and f"${pricing.PRO_YEARLY}/year" in out


def test_fair_and_no_advice_wording():
    text = compare.render(ON, FRESH).lower()
    assert "does not" in text  # says what MyDTN has that we don't
    for bad in ("buy now", "you should", "guaranteed", "rip-off", "better than dtn"):
        assert bad not in text, bad


def test_pricing_page_includes_box_when_live(monkeypatch):
    monkeypatch.setattr(compare, "is_live", lambda env=None, today=None: True)
    page = site.pricing_page({})
    assert 'class="compare"' in page and ".compare table" in page
    assert page.index("compare-h") < page.index("Questions")
