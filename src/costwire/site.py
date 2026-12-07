"""Static site builder: turns the weekly briefs into a small website in site/.

Pages it writes:
  site/index.html              the latest brief, with a nav bar and signup box
  site/archive.html            list of every brief, newest first
  site/briefs/<date>.html      each brief (same content as briefs/<date>.html)
  site/pricing.html            Free vs Pro, mock checkout (see pricing.py)
  site/alerts.html             price-move alert sign-up (see alert_signup.py)
  site/pro-sample.html         sample Pro alert from a real saved move (see pro_sample.py)
  site/worksheet.html          cost-per-acre worksheet, Pro preview (see worksheet.py)
  site/team.html               Team plan for ag businesses, price 'ask', mock checkout (see team.py)
  site/state/<st>.html         state editions of the newest brief, Pro preview (see state_brief.py)
  site/state/index.html        list of the state editions
  site/feed.xml                RSS feed of the briefs (see feed_rss.py)
  site/.nojekyll               tells GitHub Pages to serve files as they are

The signup box is a placeholder (collects nothing) UNLESS both env vars are set
at build time: SIGNUP_FORM_URL (an https link, e.g. a Google Apps Script web app
that writes to a Google Sheet, see docs/signup-google-sheet.md) and
SIGNUP_LIVE=yes (Andy's go-ahead). Otherwise the page stays a placeholder.

No-setup option (email to join): if there is no form link but SIGNUP_EMAIL is a
plain email address AND SIGNUP_LIVE=yes, the box becomes a "Email me to join"
button that opens the reader's own email app with a ready "subscribe" note
(and the state they picked). Nothing is collected by the site; the reader sends
the email themselves. See docs/signup-by-email.md. When the box is live (either
way), the home page also gets a short "Get this every Monday, free" bar at the
top that jumps to it.

Run it:  python -m costwire.site
"""

import html
import json
import os
import re
from urllib.parse import quote
import shutil
import sys
from datetime import date

from . import (alert_signup, changes, compare, corn_price, feed_rss, nass_land, pricing, pro_sample, pro_waitlist,
               rentpage, state_brief, state_list, team, worksheet)
from .paths import BRIEFS_DIR, SITE_DIR

BRIEF_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})\.html$")

SIGNUP_TEMPLATE = """<section class="signup" id="signup">
<h2>Get the brief by email</h2>
<p>A short email every Monday with fertilizer, fuel and feed prices and what changed.</p>
<form onsubmit="return false;">
<input type="email" placeholder="you@example.com" aria-label="Email address" disabled>
<select aria-label="Your state (optional)" disabled>
{state_options}
</select>
<button type="button" disabled>Sign up (coming soon)</button>
</form>
<p class="note">Signup is not open yet. Nothing you type here is saved or sent.</p>
</section>"""

# The state list never changes at run time, so the placeholder is filled in once.
SIGNUP_BOX = SIGNUP_TEMPLATE.format(state_options=state_list.options_html())

LIVE_SIGNUP_BOX = """<section class="signup" id="signup">
<h2>Get the brief by email</h2>
<p>A short email every Monday with fertilizer, fuel and feed prices and what changed.</p>
<form method="post" action="{action}">
<input type="email" name="email" placeholder="you@example.com" aria-label="Email address" required>
<select name="state" aria-label="Your state (optional)">
{state_options}
</select>
<input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
<button type="submit">Sign up</button>
</form>
<p class="note">One email a week. We store only your email address and the state you pick (optional, so we can later send your state's edition). Data, not advice.</p>
</section>"""


MAIL_SIGNUP_BOX = """<section class="signup" id="signup">
<h2>Get the brief by email</h2>
<p>A short email every Monday with fertilizer, fuel and feed prices and what changed. Free.</p>
<form onsubmit="return false;">
<select id="signup-state" aria-label="Your state (optional)">
{state_options}
</select>
<a class="signup-btn" id="signup-mail" href="{href}">Email me to join</a>
</form>
<p class="note">This opens your email app with a short note to {shown}. Hit send and you're on the list. We keep only your email address and the state you pick. Data, not advice.</p>
<script>
(function () {{
  var sel = document.getElementById("signup-state"), a = document.getElementById("signup-mail");
  if (!sel || !a) return;
  sel.addEventListener("change", function () {{
    a.href = {base} + encodeURIComponent(sel.value || "skip");
  }});
}})();
</script>
</section>"""

TOP_CTA = ('<p class="topcta"><strong>Get this every Monday, free.</strong> '
           '<a href="#signup">Sign up by email</a></p>')

# Plain address only: no spaces, quotes, angle brackets or URL characters that
# could change the mailto link (?, &, #, %, /, :, ;, comma).
_MAIL_OK = re.compile(r"^[A-Za-z0-9._+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+$")

MAIL_SUBJECT = "Subscribe to The Cost Wire"
MAIL_BODY = "Please add me to the free Monday brief.\nState: "


def signup_email(env=None) -> str:
    """SIGNUP_EMAIL if it is a plain email address, else ''."""
    env = os.environ if env is None else env
    addr = (env.get("SIGNUP_EMAIL") or "").strip()
    return addr if _MAIL_OK.match(addr) and len(addr) <= 254 else ""


def mailto_href(addr: str, state: str = "") -> str:
    """mailto: link with the subscribe subject and body (state or 'skip')."""
    return (f"mailto:{addr}?subject={quote(MAIL_SUBJECT)}"
            f"&body={quote(MAIL_BODY + (state or 'skip'))}")


def signup_mode(env=None) -> str:
    """'form' (Google Sheet form), 'email' (email to join) or '' (placeholder).

    Both live modes need SIGNUP_LIVE=yes (Andy's go-ahead). The form wins if
    both a form link and an email are set.
    """
    env = os.environ if env is None else env
    if (env.get("SIGNUP_LIVE") or "").strip().lower() != "yes":
        return ""
    if (env.get("SIGNUP_FORM_URL") or "").strip().startswith("https://"):
        return "form"
    if signup_email(env):
        return "email"
    return ""


def signup_box(env=None) -> str:
    """Live form, email-to-join button, or the disabled placeholder (see signup_mode)."""
    env = os.environ if env is None else env
    mode = signup_mode(env)
    options = state_list.options_html()
    if mode == "form":
        url = env["SIGNUP_FORM_URL"].strip()
        return LIVE_SIGNUP_BOX.format(action=html.escape(url, quote=True), state_options=options)
    if mode == "email":
        addr = signup_email(env)
        href = mailto_href(addr)
        base = json.dumps(href[: -len(quote("skip"))])  # JS adds the state at the end
        return MAIL_SIGNUP_BOX.format(state_options=options, href=html.escape(href, quote=True),
                                      shown=html.escape(addr), base=base)
    return SIGNUP_BOX


def top_cta(env=None) -> str:
    """Bar under the nav that jumps to the signup box, only when signup is live."""
    return TOP_CTA if signup_mode(env) else ""


SITE_CSS = """
.sitenav { display: flex; flex-wrap: wrap; gap: 0.4rem 1rem; padding-bottom: 0.5rem; border-bottom: 2px solid #222; font-family: Georgia, serif; }
.sitenav a { color: #222; }
.sitenav .brand { font-weight: bold; margin-right: auto; text-decoration: none; }
.signup { margin-top: 2rem; padding: 1rem; border: 1px solid #ddd; background: #f8f8f4; }
.signup input, .signup select { padding: 0.4rem; max-width: 100%; font: inherit; }
.signup-btn { display: inline-block; margin-top: 0.4rem; padding: 0.6rem 1.1rem; background: #1f5f3a; color: #fff; font-weight: bold; text-decoration: none; border-radius: 4px; }
.topcta { margin: 0.6rem 0 0; padding: 0.6rem 0.8rem; background: #1f5f3a; color: #fff; border-radius: 4px; }
.topcta a { color: #fff; font-weight: bold; margin-left: 0.4rem; }
"""


def brief_files(briefs_dir=None) -> list[tuple[date, object]]:
    """(date, path) for each briefs/YYYY-MM-DD.html, newest first. Bad dates are skipped."""
    found = []
    for path in (briefs_dir or BRIEFS_DIR).glob("*.html"):
        m = BRIEF_NAME.match(path.name)
        if not m:
            continue
        try:
            found.append((date.fromisoformat(m.group(1)), path))
        except ValueError:
            continue
    return sorted(found, key=lambda t: t[0], reverse=True)


def nav(prefix: str) -> str:
    """Nav bar. prefix is '' for pages in site/ and '../' for pages in site/briefs/."""
    return (f'<nav class="sitenav"><a class="brand" href="{prefix}index.html">The Cost Wire</a>'
            f'<a href="{prefix}index.html">Latest</a>'
            f'<a href="{prefix}cash-rent.html">Cash rent</a>'
            f'<a href="{prefix}archive.html">Archive</a>'
            f'<a href="{prefix}alerts.html">Alerts</a>'
            f'<a href="{prefix}pricing.html">Pricing</a>'
            f'<a href="{prefix}feed.xml">RSS</a></nav>')


def feed_link(prefix: str) -> str:
    """<head> tag so feed readers can find the RSS feed from any page."""
    return (f'<link rel="alternate" type="application/rss+xml" '
            f'title="The Cost Wire" href="{prefix}feed.xml">')


def wrap_brief(brief_html: str, prefix: str, with_signup: bool) -> str:
    """Add the nav (and optionally the signup box) to a finished brief page."""
    page = brief_html.replace("</style>", SITE_CSS + "</style>", 1)
    page = page.replace("</head>", feed_link(prefix) + "\n</head>", 1)
    page = page.replace("<body>", "<body>\n" + nav(prefix), 1)
    if with_signup:
        page = page.replace("</body>", signup_box() + "\n</body>", 1)
        cta = top_cta()
        if cta:
            page = page.replace("</nav>", "</nav>\n" + cta, 1)
    return page


def archive_page(dates: list[date]) -> str:
    if dates:
        items = "\n".join(
            f'<li><a href="briefs/{d.isoformat()}.html">Week of {d:%b} {d.day}, {d.year}</a></li>'
            for d in dates)
        body = f"<ul>\n{items}\n</ul>"
    else:
        body = "<p>No briefs yet.</p>"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Cost Wire — archive</title>
{feed_link('')}
<style>
body {{ font-family: Georgia, serif; max-width: 860px; margin: 2rem auto; padding: 0 1rem; color: #222; }}
{SITE_CSS}
</style>
</head>
<body>
{nav('')}
<h1>Archive</h1>
{body}
<p class="note">Data: USDA and EIA. Data, not advice.</p>
</body>
</html>
"""


def empty_home() -> str:
    return archive_page([]).replace("<h1>Archive</h1>", "<h1>The Cost Wire</h1>").replace(
        "<p>No briefs yet.</p>", "<p>The first brief is coming soon.</p>" + signup_box())


def rent_page(records) -> str:
    """Full cash rent page: the rentpage content inside the same page frame as the archive."""
    page = archive_page([]).replace("<title>The Cost Wire — archive</title>",
                                    "<title>The Cost Wire — cash rent</title>")
    start = page.index("<h1>Archive</h1>")
    end = page.index("</body>")
    return page[:start] + rentpage.render(records) + "\n" + page[end:]


def pricing_page(env=None) -> str:
    """Pricing page in the same page frame as the archive."""
    page = archive_page([]).replace("<title>The Cost Wire — archive</title>",
                                    "<title>The Cost Wire — pricing</title>")
    page = page.replace("</style>", pricing.PRICING_CSS + pro_waitlist.WAITLIST_CSS + compare.COMPARE_CSS + "</style>", 1)
    start = page.index("<h1>Archive</h1>")
    end = page.index("</body>")
    return page[:start] + pricing.render(env) + "\n" + page[end:]


def team_page(env=None) -> str:
    """Team plan page in the same page frame as the archive."""
    page = archive_page([]).replace("<title>The Cost Wire — archive</title>",
                                    "<title>The Cost Wire — Team plan for ag businesses</title>")
    page = page.replace("</style>", pricing.PRICING_CSS + pro_waitlist.WAITLIST_CSS + compare.COMPARE_CSS + "</style>", 1)
    start = page.index("<h1>Archive</h1>")
    end = page.index("</body>")
    return page[:start] + team.render(env) + "\n" + page[end:]


def alerts_page(rows, env=None) -> str:
    """Alert sign-up page in the same page frame as the archive."""
    page = archive_page([]).replace("<title>The Cost Wire — archive</title>",
                                    "<title>The Cost Wire — price alerts</title>")
    page = page.replace("</style>", alert_signup.ALERTS_CSS + "</style>", 1)
    start = page.index("<h1>Archive</h1>")
    end = page.index("</body>")
    return page[:start] + alert_signup.render(rows, env) + "\n" + page[end:]


def pro_sample_page(rows) -> str:
    """Sample Pro alert page in the same page frame as the archive."""
    page = archive_page([]).replace("<title>The Cost Wire — archive</title>",
                                    "<title>The Cost Wire — sample Pro alert</title>")
    page = page.replace("</style>", pro_sample.SAMPLE_CSS + "</style>", 1)
    start = page.index("<h1>Archive</h1>")
    end = page.index("</body>")
    return page[:start] + pro_sample.render(rows) + "\n" + page[end:]


def worksheet_page(rows) -> str:
    """Cost-per-acre worksheet in the same page frame as the archive."""
    page = archive_page([]).replace("<title>The Cost Wire — archive</title>",
                                    "<title>The Cost Wire — cost-per-acre worksheet</title>")
    page = page.replace("</style>", worksheet.WORKSHEET_CSS + "</style>", 1)
    start = page.index("<h1>Archive</h1>")
    end = page.index("</body>")
    return page[:start] + worksheet.render(rows) + "\n" + page[end:]


def state_index_page(states, brief_date) -> str:
    """List of state editions, in the archive page frame, one folder down (site/state/)."""
    page = archive_page([]).replace("<title>The Cost Wire — archive</title>",
                                    "<title>The Cost Wire — your state's brief</title>")
    page = page.replace(nav(""), nav("../"), 1).replace(feed_link(""), feed_link("../"), 1)
    start = page.index("<h1>Archive</h1>")
    end = page.index("</body>")
    return page[:start] + state_brief.index_body(states, brief_date) + "\n" + page[end:]


def write_state_pages(site_dir, rows, brief_date, corn_file=None) -> list:
    """Write site/state/ (rebuilt from scratch). Returns the states written."""
    out = site_dir / "state"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True, exist_ok=True)
    pages = state_brief.build_all(rows, brief_date, corn_price.load_prices(corn_file)) \
        if (rows and brief_date) else {}
    for state, page in pages.items():
        (out / f"{state.lower()}.html").write_text(wrap_brief(page, "../", False), encoding="utf-8")
    (out / "index.html").write_text(state_index_page(list(pages), brief_date), encoding="utf-8")
    return list(pages)


def build_site(briefs_dir=None, site_dir=None, land_file=None, price_file=None,
               corn_file=None) -> list:
    """Write the site. Returns the list of brief dates published (newest first)."""
    site_dir = site_dir or SITE_DIR
    files = brief_files(briefs_dir)
    out_briefs = site_dir / "briefs"
    # Rebuild our own output folder from scratch so removed briefs don't linger.
    if out_briefs.exists():
        shutil.rmtree(out_briefs)
    out_briefs.mkdir(parents=True, exist_ok=True)
    (site_dir / ".nojekyll").write_text("", encoding="utf-8")

    for d, path in files:
        text = path.read_text(encoding="utf-8")
        (out_briefs / path.name).write_text(wrap_brief(text, "../", False), encoding="utf-8")

    if files:
        latest = files[0][1].read_text(encoding="utf-8")
        index = wrap_brief(latest, "", True)
    else:
        index = empty_home()
    (site_dir / "index.html").write_text(index, encoding="utf-8")
    (site_dir / "cash-rent.html").write_text(
        rent_page(nass_land.load_records(land_file)), encoding="utf-8")
    (site_dir / "pricing.html").write_text(pricing_page(), encoding="utf-8")
    (site_dir / "team.html").write_text(team_page(), encoding="utf-8")
    rows = changes.read_rows(price_file)
    (site_dir / "alerts.html").write_text(alerts_page(rows), encoding="utf-8")
    (site_dir / "pro-sample.html").write_text(pro_sample_page(rows), encoding="utf-8")
    (site_dir / "worksheet.html").write_text(worksheet_page(rows), encoding="utf-8")
    write_state_pages(site_dir, rows, files[0][0] if files else None, corn_file)
    (site_dir / "archive.html").write_text(archive_page([d for d, _ in files]), encoding="utf-8")
    pages = [(d, path.read_text(encoding="utf-8")) for d, path in files]
    (site_dir / "feed.xml").write_text(
        feed_rss.build_feed(pages, feed_rss.site_url()), encoding="utf-8")
    return [d for d, _ in files]


def main(argv=None) -> int:
    dates = build_site()
    if dates:
        print(f"Built site/ with {len(dates)} brief(s); latest is {dates[0].isoformat()}.")
    else:
        print("Built site/ with no briefs yet; run python -m costwire.brief first.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
