"""Email-to-join signup (no setup): SIGNUP_EMAIL + SIGNUP_LIVE=yes."""
from urllib.parse import unquote

from costwire import site

LIVE = {"SIGNUP_EMAIL": "brief@example.com", "SIGNUP_LIVE": "yes"}


def test_placeholder_without_go_ahead():
    assert site.signup_mode({"SIGNUP_EMAIL": "brief@example.com"}) == ""
    assert site.signup_box({"SIGNUP_EMAIL": "brief@example.com"}) == site.SIGNUP_BOX
    assert site.top_cta({}) == ""


def test_email_mode_box():
    assert site.signup_mode(LIVE) == "email"
    box = site.signup_box(LIVE)
    assert "Email me to join" in box and "mailto:brief@example.com?subject=" in box
    assert "disabled" not in box and "<form method" not in box
    assert 'id="signup"' in box and "brief@example.com" in box
    assert site.top_cta(LIVE) and 'href="#signup"' in site.top_cta(LIVE)


def test_mailto_href_body_and_state():
    href = site.mailto_href("brief@example.com", "IA")
    assert unquote(href.split("subject=")[1].split("&")[0]) == "Subscribe to The Cost Wire"
    assert unquote(href.split("body=")[1]).endswith("State: IA")
    assert unquote(site.mailto_href("a@b.co")).endswith("State: skip")


def test_js_base_matches_href_prefix():
    box = site.signup_box(LIVE)
    href = site.mailto_href("brief@example.com")
    base = href[: -len("skip")]
    assert f'a.href = "{base}" + encodeURIComponent' in box


def test_form_wins_over_email():
    env = dict(LIVE, SIGNUP_FORM_URL="https://script.google.com/x/exec")
    assert site.signup_mode(env) == "form"
    assert 'action="https://script.google.com/x/exec"' in site.signup_box(env)


def test_bad_addresses_rejected():
    for bad in ["", "nope", "a@b", "a b@c.com", 'a"@b.com', "a@b.com?bcc=x@y.com",
                "a@b.com&body=x", "<a@b.com>", "a@@b.com", "javascript:a@b.com"]:
        env = {"SIGNUP_EMAIL": bad, "SIGNUP_LIVE": "yes"}
        assert site.signup_email(env) == "" and site.signup_mode(env) == "", bad


def test_built_home_page_gets_top_bar(tmp_path, monkeypatch):
    d = tmp_path / "briefs"
    d.mkdir()
    (d / "2026-11-30.html").write_text(
        "<!doctype html><html><head><style>\nbody{}\n</style></head><body>\n<h1>B</h1>\n</body></html>",
        encoding="utf-8")
    for k, v in LIVE.items():
        monkeypatch.setenv(k, v)
    monkeypatch.delenv("SIGNUP_FORM_URL", raising=False)
    out = tmp_path / "site"
    site.build_site(d, out)
    index = (out / "index.html").read_text()
    assert index.index('class="topcta"') < index.index("<h1>B</h1>") < index.index("Email me to join")
    old = (out / "briefs" / "2026-11-30.html").read_text()
    assert 'class="topcta"' not in old and "Email me to join" not in old
