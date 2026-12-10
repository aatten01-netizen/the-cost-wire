"""Context lines: short, sourced facts from outside our price data.

Each fact is one sentence copied from a named, dated, published source, with
its link. A fact is only shown when it has an https:// link and a publish
date, and only up to its `show_until` date, so old context drops off the
brief by itself instead of going stale. Numbers here are typed exactly as the
source prints them (checked by hand against the source page); we never round
or change them. Data, not advice: these lines describe, they never tell
anyone to buy or sell.

To add one: append a dict to FACTS with text, source_name, source_url,
published (date) and show_until (date). Tests check every fact.
"""

from datetime import date

FACTS = [
    {
        # Primary page checked Dec 1, 2026: "Around 70% of respondents report being
        # unable to afford all the fertilizer they need" and "... compared to 48%
        # in the Midwest"; survey conducted April 3 through April 11; more than
        # 5,700 farmers responded. Author: Faith Parum, Ph.D., AFBF.
        "text": ("In an American Farm Bureau Federation survey of more than 5,700 farmers "
                 "(April 3-11, 2026), around 70% said they were unable to afford all the "
                 "fertilizer they needed for the 2026 season; in the Midwest it was 48%."),
        "source_name": "American Farm Bureau Federation, Market Intel",
        "source_url": ("https://www.fb.org/intel/markets/"
                       "farm-bureau-survey-reveals-real-impact-of-fertilizer-availability-and-price"),
        "published": date(2026, 4, 14),
        "show_until": date(2027, 3, 31),
    },
    {
        # Numbers copied from ERS's own file "Cost-of-production forecasts for major U.S.
        # field crops, 2026F-2027F" (last updated 11/10/2026, next update 6/17/2027),
        # saved as tests/samples/ers_cop_forecasts_2026f_2027f.csv; Corn, U.S. total,
        # Dollars per planted acre: "Total, costs listed" 2027F 983.73 / 2026F 956.65,
        # "Total, operating costs" 2027F 505.98, Fertilizer 2027F 203.40 / 2026F 203.43.
        # tests/test_context.py checks these against that file.
        "text": ("USDA's Economic Research Service forecasts 2027 U.S. corn costs at $983.73 "
                 "per planted acre (all costs listed), up from $956.65 for 2026; operating "
                 "costs are $505.98 per acre, with fertilizer at $203.40 (2026: $203.43)."),
        "source_name": "USDA Economic Research Service, Commodity Costs and Returns",
        "source_url": "https://www.ers.usda.gov/data-products/commodity-costs-and-returns",
        "published": date(2026, 11, 10),
        "show_until": date(2027, 6, 16),
    },
]


def is_valid(fact: dict) -> bool:
    """A fact needs text, a source name, an https link and both dates."""
    return (bool(fact.get("text")) and bool(fact.get("source_name"))
            and str(fact.get("source_url", "")).startswith("https://")
            and isinstance(fact.get("published"), date)
            and isinstance(fact.get("show_until"), date))


def current(on: date, facts=None) -> list[dict]:
    """The facts to show on a brief dated `on`: valid, already published, not past show_until."""
    return [f for f in (FACTS if facts is None else facts)
            if is_valid(f) and f["published"] <= on <= f["show_until"]]
