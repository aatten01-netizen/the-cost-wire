"""Printable input cost sheet for lender meetings (site/loan-sheet.html).

One page a farmer can print (or save as PDF) and bring to a 2027 operating-loan
or budget meeting: for each state we publish (IA, IL, MN, WI), the newest saved
price of every item we have for that state, then the Midwest (PADD 2) fuel
prices from EIA, then NASS cash rent for the state when data/land.csv has it.

Rules (CLAUDE.md):
- Never guess. Every number comes from data/fertilizer.csv or data/land.csv and
  shows its report date and source link. A row without a https source link or a
  date is left out. A state with nothing saved says so plainly.
- Data, not advice: no "buy", "sell", "lock in" or similar wording.
- Labeled as a Pro/Team sample: the sheet is free to look at today; it is the
  kind of page Pro and Team members get every week.
"""

import html

from .brief import ITEM_ORDER, item_name, money, per_unit, region_name, short_date

STATES = ["IA", "IL", "MN", "WI"]
FUEL_REGION = "PADD2"
RENT_ITEMS = {
    "cash_rent_cropland": "Cash rent, non-irrigated cropland",
    "cash_rent_pasture": "Cash rent, pasture",
}


def _ok_source(url) -> bool:
    return isinstance(url, str) and url.startswith("https://")


def newest_by_item(rows: list[dict], region: str) -> list[dict]:
    """Newest saved row per (item, unit) for one region, in brief table order.

    Rows with no https source link are skipped (never shown without a source)."""
    best = {}
    for r in rows:
        if r.get("region") != region or not _ok_source(r.get("source_url")):
            continue
        key = (r["item"], r["unit"])
        if key not in best or r["as_of"] > best[key]["as_of"]:
            best[key] = r

    def order(r):
        i = ITEM_ORDER.index(r["item"]) if r["item"] in ITEM_ORDER else len(ITEM_ORDER)
        return (i, r["item"], r["unit"])
    return sorted(best.values(), key=order)


def rent_rows(land_records, state: str) -> list:
    """Newest state-level cash rent records for one state (no county rows)."""
    best = {}
    for rec in land_records or []:
        if rec.state != state or rec.county or rec.item not in RENT_ITEMS:
            continue
        if not _ok_source(rec.source_url):
            continue
        if rec.item not in best or rec.year > best[rec.item].year:
            best[rec.item] = rec
    return [best[k] for k in RENT_ITEMS if k in best]


def _link(url: str, text: str) -> str:
    return f'<a href="{html.escape(url, quote=True)}">{html.escape(text)}</a>'


def short_source(name: str) -> str:
    """Short link text so the table fits a phone: 'USDA AMS', 'EIA', or the name as is."""
    if name.startswith("USDA AMS"):
        return "USDA AMS"
    if "EIA" in name or "Energy Information" in name:
        return "EIA"
    return name


def _price_table(rows: list[dict]) -> str:
    esc = html.escape
    lines = ['<table class="sheet"><tr><th>Item</th><th>Price</th><th>Report date</th><th>Source</th></tr>']
    for r in rows:
        lines.append(
            f"<tr><td>{esc(item_name(r['item']))}</td>"
            f"<td class=\"num\">{esc(money(r['price']) + per_unit(r['unit']))}</td>"
            f"<td>{esc(short_date(r['as_of']))}</td>"
            f"<td>{_link(r['source_url'], short_source(r['source_name']))}"
            f"<span class=\"url\"> {esc(r['source_url'])}</span></td></tr>")
    lines.append("</table>")
    return "\n".join(lines)


def _rent_table(recs) -> str:
    esc = html.escape
    lines = ['<table class="sheet"><tr><th>Measure</th><th>$/acre</th><th>Year</th><th>Source</th></tr>']
    for rec in recs:
        lines.append(
            f"<tr><td>{esc(RENT_ITEMS[rec.item])}</td><td class=\"num\">${rec.value:,.0f}</td>"
            f"<td>{rec.year}</td><td>{_link(rec.source_url, 'USDA NASS')}"
            f"<span class=\"url\"> {esc(rec.source_url)}</span></td></tr>")
    lines.append("</table>")
    return "\n".join(lines)


def newest_date(rows: list[dict]):
    dates = [r["as_of"] for r in rows if _ok_source(r.get("source_url"))]
    return max(dates) if dates else None


def render(rows: list[dict], land_records=None) -> str:
    """The sheet body (goes between the nav and </body>)."""
    newest = newest_date(rows)
    as_of = f"Newest report on this sheet: {short_date(newest)}." if newest else "No prices saved yet."
    parts = [
        '<p class="sample-tag">Pro / Team sample</p>',
        "<h1>2027 input cost sheet</h1>",
        f"<p>Published average prices by state, one page, ready to print for a budget or "
        f"operating-loan meeting. Every number shows its report date and source. {html.escape(as_of)}</p>",
        '<p class="noprint"><button class="buy" type="button" onclick="window.print()">'
        "Print or save as PDF</button></p>",
    ]
    for st in STATES:
        prices = newest_by_item(rows, st)
        rents = rent_rows(land_records, st)
        parts.append(f'<section class="state"><h2>{html.escape(region_name(st))}</h2>')
        if prices:
            parts.append(_price_table(prices))
        else:
            parts.append("<p>No published prices saved for this state yet.</p>")
        if rents:
            parts.append("<h3>Cash rent</h3>")
            parts.append(_rent_table(rents))
        parts.append("</section>")

    fuel = newest_by_item(rows, FUEL_REGION)
    parts.append(f'<section class="state"><h2>{html.escape(region_name(FUEL_REGION))} fuel</h2>')
    if fuel:
        parts.append("<p>Retail averages for the whole Midwest region, from the U.S. Energy Information Administration.</p>")
        parts.append(_price_table(fuel))
    else:
        parts.append("<p>No Midwest fuel prices saved yet.</p>")
    parts.append("</section>")

    if not any(rent_rows(land_records, st) for st in STATES):
        parts.append('<p class="note">Cash rent: not loaded yet, so it is left off this sheet. '
                     'See <a href="cash-rent.html">Cash rent</a>.</p>')

    parts.append(
        '<p class="noprint">A sample of what Pro and Team will include each week (not open yet). '
        '<a href="pricing.html">Farmer plans</a> · <a href="team.html">Team plan for lenders and co-ops</a></p>')
    parts.append(
        '<p class="note">Sources: USDA Agricultural Marketing Service, U.S. Energy Information '
        "Administration, USDA National Agricultural Statistics Service. Data, not advice. These are "
        "published averages, not quotes; your dealer's price may differ. The Cost Wire does not tell "
        "anyone what to buy or sell. Prepared by The Cost Wire.</p>")
    return "\n".join(parts)


SHEET_CSS = """
.sample-tag { display: inline-block; margin: 0; padding: 0.2rem 0.6rem; border-radius: 999px; background: #f3e3b3; color: #5c4508; font-weight: 700; font-size: 0.85rem; }
table.sheet { width: 100%; border-collapse: collapse; margin: 0.5rem 0 1rem; font-size: 0.95rem; }
table.sheet th, table.sheet td { text-align: left; padding: 0.35rem 0.5rem; border-bottom: 1px solid #e4dfd0; vertical-align: top; }
table.sheet td.num { font-weight: 700; white-space: nowrap; }
table.sheet .url { display: none; }
section.state { break-inside: avoid; }
@media (max-width: 560px) {
  table.sheet { font-size: 0.85rem; }
  table.sheet th:nth-child(3), table.sheet td:nth-child(3) { white-space: nowrap; }
  table.sheet td a { overflow-wrap: anywhere; }
}
@media print {
  .sitenav, .noprint, .hero, .signup { display: none !important; }
  body { margin: 0; max-width: none; font-size: 11pt; color: #000; }
  table.sheet .url { display: inline; font-size: 8pt; color: #333; overflow-wrap: anywhere; }
  a { color: #000; text-decoration: none; }
}
"""
