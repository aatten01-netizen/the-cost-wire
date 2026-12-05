"""'What you get vs paid services' box on the pricing page.

Puts our state-by-state numbers at $9/month next to what a farmer pays today to
see state fertilizer averages from DTN. Every fact about DTN below was read on
DTN's own pages on CHECKED (links kept with it). Nothing is guessed.

The box is HIDDEN unless BOTH:
  COMPARE_LIVE=yes            Andy has looked at the DTN pages himself and OKs it
  the check is recent          CHECKED is no more than MAX_AGE_DAYS before the build
So a stale competitor price can never sit on the page by itself: when it gets old,
the box disappears until someone re-checks the pages and updates CHECKED.
"""

import datetime as dt
import html
import os

from . import pricing

CHECKED = dt.date(2026, 12, 5)   # day the DTN pages below were read
MAX_AGE_DAYS = 120

DTN_PRICE_TEXT = "$1,500 a year"
DTN_PRICE_URL = "https://ag.dtn.com/25-ag-mydtn-signup"
DTN_INDEX_URL = ("https://www.dtnpf.com/agriculture/web/ag/crops/article/2026/11/04/"
                 "uan28-continues-lead-fertilizer-week")
# Exact sentence from DTN's Nov 4, 2026 article (DTN_INDEX_URL):
DTN_INDEX_QUOTE = "MyDTN subscribers can access the full DTN Fertilizer Index, which includes state averages"


def is_live(env=None, today=None) -> bool:
    env = os.environ if env is None else env
    today = today or dt.date.today()
    on = (env.get("COMPARE_LIVE") or "").strip().lower() == "yes"
    age = (today - CHECKED).days
    return on and 0 <= age <= MAX_AGE_DAYS


def _date(d: dt.date) -> str:
    return f"{d:%b} {d.day}, {d.year}"


def render(env=None, today=None) -> str:
    """The box HTML, or "" when hidden."""
    if not is_live(env, today):
        return ""
    checked = _date(CHECKED)
    price_url = html.escape(DTN_PRICE_URL, quote=True)
    index_url = html.escape(DTN_INDEX_URL, quote=True)
    return f"""<section class="compare" aria-labelledby="compare-h">
<h2 id="compare-h">State numbers without the $1,500 bill</h2>
<table>
<thead><tr><th></th><th>The Cost Wire Pro</th><th>DTN state fertilizer averages</th></tr></thead>
<tbody>
<tr><th scope="row">Price</th><td><strong>${pricing.PRO_MONTHLY}/month</strong> or ${pricing.PRO_YEARLY}/year</td><td>Part of MyDTN, listed at {DTN_PRICE_TEXT} (<a href="{price_url}" rel="noopener">DTN signup page</a>)</td></tr>
<tr><th scope="row">State prices</th><td>Your state's brief: Iowa and Illinois fertilizer, plus Minnesota and Wisconsin distillers grains, from USDA reports</td><td>"State averages" in the full DTN Fertilizer Index, for MyDTN subscribers (<a href="{index_url}" rel="noopener">DTN, Nov 4, 2026</a>)</td></tr>
</tbody>
</table>
<p class="note">DTN prices checked on DTN's pages {checked}. MyDTN also includes local grain bids and other market data that The Cost Wire does not. This compares price and state fertilizer numbers only.</p>
</section>"""


COMPARE_CSS = """
.compare { margin: 1.5rem 0; border-left: 4px solid #2f6b3a; padding: 0.25rem 0 0.25rem 1rem; }
.compare table { border-collapse: collapse; width: 100%; font-size: 0.95rem; }
.compare th, .compare td { text-align: left; vertical-align: top; padding: 0.45rem 0.5rem; border-bottom: 1px solid #e3e3dc; }
.compare thead th { font-size: 0.85rem; color: #444; }
.compare td strong { color: #2f6b3a; }
@media (max-width: 480px) {
  .compare thead { display: none; }
  .compare tr { display: block; padding: 0.5rem 0; border-bottom: 1px solid #e3e3dc; }
  .compare th, .compare td { display: block; border: 0; padding: 0.15rem 0; }
  .compare td:nth-of-type(1)::before { content: "The Cost Wire Pro: "; font-weight: bold; }
  .compare td:nth-of-type(2)::before { content: "DTN: "; font-weight: bold; }
}
"""
