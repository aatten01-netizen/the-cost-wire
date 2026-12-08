"""Home page hero (Dec 8, 2026): one clear button, honest claims, home page only."""
from costwire import site

LIVE = {"SIGNUP_EMAIL": "news@example.com", "SIGNUP_LIVE": "yes"}
BANNED = ["unlock", "revolutionize", "seamless", "leverage", "fast-paced", "guarantee", "save you"]


def test_hero_before_signup_jumps_to_prices():
    h = site.hero({})
    assert 'href="#prices"' in h and 'href="#signup"' not in h
    assert h.count('class="topcta') == 1  # exactly one button


def test_hero_when_live_jumps_to_signup():
    h = site.hero(LIVE)
    assert 'href="#signup"' in h and 'href="#prices"' not in h
    assert h.count('class="topcta') == 1


def test_hero_copy_is_plain_and_not_advice():
    h = site.hero({}).lower()
    assert "data, not advice" in h and "usda" in h and "eia" in h
    for word in BANNED:
        assert word not in h


def test_hero_only_on_home_and_prices_anchor(tmp_path):
    d = tmp_path / "briefs"
    d.mkdir()
    page = ("<!doctype html><html><head><style>\nbody{}\n</style></head><body>\n<h1>B</h1>\n"
            '<table class="prices"><tr><td>x</td></tr></table>\n</body></html>')
    for name in ("2026-11-30.html", "2026-12-07.html"):
        (d / name).write_text(page, encoding="utf-8")
    out = tmp_path / "site"
    site.build_site(d, out)
    index = (out / "index.html").read_text()
    assert index.index('class="hero"') < index.index("<h1>B</h1>")
    assert 'id="prices"' in index and 'href="#prices"' in index
    old = (out / "briefs" / "2026-11-30.html").read_text()
    assert 'class="hero"' not in old and 'id="prices"' not in old


def test_site_css_has_brand_and_phone_cards():
    css = site.SITE_CSS
    assert "--cw-green" in css and "--cw-gold" in css and "@media (max-width: 600px)" in css
