"""Load one archived pre-March 2026 USDA AMS report for Iowa and Illinois (PLAN step 26).

The "Since early March" section (since_march.py) needs a saved report dated
before March 4, 2026. USDA keeps every old Iowa (2863) and Illinois (3195)
Production Cost Report PDF in its MyMarketNews file repository:

    https://mymarketnews.ams.usda.gov/filerepo/reports?field_slug_id_value=2863

That listing links each PDF with its date in the path, e.g.
    /filerepo/sites/default/files/2863/2026-02-26/1234567/ams_2863_00123.pdf

What this does, per state:
  1. read the listing pages (newest first) and collect every PDF link + its date
  2. pick the newest link dated before the cutoff (Mar 4, 2026)
  3. download it, read it with the SAME parser as the weekly pull
  4. refuse it unless the date printed IN the report is also before the cutoff
     (never trust the link alone; never type a number in by hand)
  5. save the prices to data/fertilizer.csv with the archive PDF as source link

Run it:  python -m costwire.archive_report            (Iowa and Illinois)
         python -m costwire.archive_report IA         (one state)
         python -m costwire.archive_report IA --url <archive pdf url>
The "Fetch archived reports" GitHub Action runs it (this container can't reach
USDA's site).

Backup source (Dec 10, 2026): MyMarketNews timed out from GitHub on Dec 5, 7
and 8. If the listing can't be read, we look for the same USDA PDF
(https://www.ams.usda.gov/mnreports/ams_<slug>.pdf, the link USDA reuses for
each new report) as saved by the Internet Archive's Wayback Machine before
the cutoff. The bytes are USDA's own PDF; the same parser reads it and the
same "date printed in the report must be before Mar 4" check applies. The
saved source link is the dated Wayback copy, so anyone can open that exact file.
"""

import json
import re
import sys
from datetime import date
from urllib.parse import urljoin

from . import illinois_cost, iowa_cost
from .since_march import CUTOFF

BASE = "https://mymarketnews.ams.usda.gov"
LISTING = BASE + "/filerepo/reports?field_slug_id_value={slug}&page={page}"
MAX_PAGES = 30   # ~bi-weekly reports: 30 pages is far more than 9 months back

STATES = {
    "IA": {"slug": "2863", "name": "Iowa", "parse": iowa_cost.parse_report_pdf},
    "IL": {"slug": "3195", "name": "Illinois", "parse": illinois_cost.parse_report_pdf},
}

WAYBACK_CDX = ("https://web.archive.org/cdx/search/cdx?url=www.ams.usda.gov/mnreports/"
               "ams_{slug}.pdf&from=20250901&to={to}&output=json&filter=statuscode:200")
WAYBACK_FILE = "https://web.archive.org/web/{ts}id_/https://www.ams.usda.gov/mnreports/ams_{slug}.pdf"
WAYBACK_TRIES = 3   # newest few snapshots before the cutoff

_HREF = re.compile(r"""href\s*=\s*["']([^"']+?\.pdf)["']""", re.I)
_PATH_DATE = re.compile(r"/(\d{4})-(\d{2})-(\d{2})/")


def find_pdf_links(html: str, slug: str) -> list[tuple[date, str]]:
    """Every (date, absolute url) for this report's PDFs on one listing page."""
    out = []
    for href in _HREF.findall(html):
        if f"/{slug}/" not in href and f"ams_{slug}" not in href:
            continue                      # another report's file
        m = _PATH_DATE.search(href)
        if not m:
            continue                      # no date in the link: can't tell its week
        try:
            d = date(int(m[1]), int(m[2]), int(m[3]))
        except ValueError:
            continue
        url = urljoin(BASE, href)
        if (d, url) not in out:
            out.append((d, url))
    return out


def pick_before(links: list[tuple[date, str]], cutoff: date = CUTOFF):
    """Newest (date, url) dated before the cutoff, or None."""
    older = [x for x in links if x[0] < cutoff]
    return max(older) if older else None


def find_archive_url(slug: str, get, cutoff: date = CUTOFF, max_pages: int = MAX_PAGES):
    """Walk the listing pages until a PDF before the cutoff shows up. Returns (date, url)."""
    seen = []
    for page in range(max_pages):
        links = find_pdf_links(get(LISTING.format(slug=slug, page=page)), slug)
        if not links:
            break                         # ran past the last page (or the layout changed)
        seen += links
        best = pick_before(seen, cutoff)
        # listing is newest first: once a page holds an older file, we have the newest older one
        if best and min(d for d, _ in links) < cutoff:
            return best
    best = pick_before(seen, cutoff)
    if best:
        return best
    raise ValueError(f"no report {slug} PDF dated before {cutoff} found "
                     f"({len(seen)} PDF links read on the listing)")


def find_wayback_urls(slug: str, get, cutoff: date = CUTOFF) -> list[tuple[date, str]]:
    """Wayback Machine copies of USDA's report PDF saved before the cutoff, newest first."""
    text = get(WAYBACK_CDX.format(slug=slug, to=cutoff.strftime("%Y%m%d")))
    rows = json.loads(text) if text.strip() else []
    if not rows:
        return []
    head, body = rows[0], rows[1:]
    i_ts = head.index("timestamp") if "timestamp" in head else 1
    out = []
    for row in body:
        ts = str(row[i_ts])
        if not re.fullmatch(r"\d{14}", ts):
            continue
        try:
            d = date(int(ts[:4]), int(ts[4:6]), int(ts[6:8]))
        except ValueError:
            continue
        item = (d, WAYBACK_FILE.format(ts=ts, slug=slug))
        if d < cutoff and item not in out:
            out.append(item)
    return sorted(out, reverse=True)


def _check_and_parse(info, url, get_bytes, cutoff):
    """Download one PDF and return its records, or raise if it isn't a pre-cutoff report."""
    if not url.startswith("https://"):
        raise ValueError(f"archive link must be https: {url}")
    pdf = get_bytes(url)
    if not pdf[:5] == b"%PDF-":
        raise ValueError(f"{url} is not a PDF")
    records = info["parse"](pdf, url)
    if not records:
        raise ValueError(f"no prices read from {url}")
    as_of = records[0].as_of
    if as_of >= cutoff:
        raise ValueError(f"{info['name']} report says {as_of}, not before {cutoff}: not saved")
    return records


def _from_wayback(info, get, get_bytes, cutoff):
    """Try the newest few Wayback copies; the first one that passes the checks wins."""
    snaps = find_wayback_urls(info["slug"], get, cutoff)[:WAYBACK_TRIES]
    if not snaps:
        raise ValueError(f"no Wayback copy of report {info['slug']} saved before {cutoff}")
    errors = []
    for _, url in snaps:
        try:
            return _check_and_parse(info, url, get_bytes, cutoff)
        except Exception as exc:
            errors.append(str(exc))
    raise ValueError("Wayback copies refused: " + " | ".join(errors))


def load_state(state: str, get=None, get_bytes=None, url=None, out=None, cutoff: date = CUTOFF):
    """Find, check and save one archived pre-cutoff report. Returns the saved records."""
    info = STATES[state]
    get = get or iowa_cost._download
    get_bytes = get_bytes or (lambda u: iowa_cost._download(u, as_bytes=True))
    if url:
        records = _check_and_parse(info, url, get_bytes, cutoff)
    else:
        try:
            _, found = find_archive_url(info["slug"], get, cutoff)
            records = _check_and_parse(info, found, get_bytes, cutoff)
        except Exception as exc:
            print(f"{info['name']}: MyMarketNews archive failed ({exc}); "
                  f"trying the Wayback Machine copy", file=sys.stderr)
            try:
                records = _from_wayback(info, get, get_bytes, cutoff)
            except Exception as exc2:
                raise ValueError(f"MyMarketNews: {exc}; Wayback: {exc2}") from exc2
    url = records[0].source_url
    as_of = records[0].as_of
    added = iowa_cost.save_records(records, out or iowa_cost.OUTPUT_FILE)
    print(f"{info['name']} archived report dated {as_of}: {len(records)} prices, "
          f"{added} new rows ({url})")
    return records


def main(argv) -> int:
    states = [a.upper() for a in argv if a.upper() in STATES] or list(STATES)
    url = argv[argv.index("--url") + 1] if "--url" in argv else None
    if url and len(states) != 1:
        print("--url needs exactly one state (IA or IL)", file=sys.stderr)
        return 2
    failed = 0
    for s in states:  # one state failing doesn't stop the other
        try:
            load_state(s, url=url)
        except Exception as exc:
            failed += 1
            print(f"{STATES[s]['name']} archive load failed: {exc}", file=sys.stderr)
    return 1 if failed == len(states) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
