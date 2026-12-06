"""farmdoc's 2027 Illinois crop budget: fertilizer $/acre, for the worksheet.

Farmers are budgeting 2027 now. The University of Illinois farmdoc team
publishes the standard Illinois crop budgets (released August 2026). Those
budgets give fertilizer as ONE dollars-per-acre line per region and rotation;
they do NOT publish the per-ton price they assumed for anhydrous, urea, etc.
So we can't put "their anhydrous price vs ours" on the brief without guessing.
What we CAN do honestly: on the cost-per-acre worksheet, show a farmer's own
fertilizer $/acre next to farmdoc's budget $/acre for the same region and
rotation.

Product rules:
- Numbers typed exactly as the source prints them (checked against the PDF on
  Dec 6, 2026, two separate reads: Tables 1-4, "Fertilizers" row). Never
  rounded or changed.
- The figure shows only while `show_until` hasn't passed (end of the 2027
  budget year), so it never sits stale on the page.
- Data, not advice: the page shows a difference, never says if it's good or bad.
"""

from datetime import date

SOURCE_NAME = "farmdoc, University of Illinois: 2027 Crop Budgets (Schnitkey and Paulson)"
SOURCE_URL = "https://farmdoc.illinois.edu/assets/management/crop-budgets/crop_budgets_2026_Aug.pdf"
SOURCE_DATE_TEXT = "August 2026"
PUBLISHED = date(2026, 8, 1)       # "Original release: August 2026"
SHOW_UNTIL = date(2027, 12, 31)

ROTATIONS = [
    ("corn_after_soy", "Corn after soybeans"),
    ("corn_after_corn", "Corn after corn"),
    ("soy_after_corn", "Soybeans after corn"),
    ("soy_after_soy", "Soybeans after soybeans"),
]

# region key -> (label as farmdoc titles the table, table number, {rotation: $/acre})
REGIONS = {
    "north": ("Northern Illinois", 1,
              {"corn_after_soy": 249, "corn_after_corn": 259, "soy_after_corn": 71, "soy_after_soy": 71}),
    "central_high": ("Central Illinois, high-productivity farmland", 2,
                     {"corn_after_soy": 263, "corn_after_corn": 273, "soy_after_corn": 77, "soy_after_soy": 77}),
    "central_low": ("Central Illinois, low-productivity farmland", 3,
                    {"corn_after_soy": 260, "corn_after_corn": 270, "soy_after_corn": 74, "soy_after_soy": 74}),
    "south": ("Southern Illinois", 4,
              {"corn_after_soy": 264, "corn_after_corn": 274, "soy_after_corn": 77, "soy_after_soy": 77}),
}


def is_current(on: date) -> bool:
    return PUBLISHED <= on <= SHOW_UNTIL


def options() -> list[dict]:
    """One choice per region x rotation, each with its $/acre and table number."""
    names = dict(ROTATIONS)
    out = []
    for rkey, (rlabel, table, values) in REGIONS.items():
        for key, _ in ROTATIONS:
            v = values.get(key)
            if not isinstance(v, (int, float)) or v <= 0:
                continue  # never shown if not published
            out.append({"key": f"{rkey}:{key}", "label": f"{rlabel}, {names[key].lower()}",
                        "per_acre": v, "table": table})
    return out


def difference(mine: float, budget: float) -> tuple[float, float]:
    """(dollars, percent) of the farmer's $/acre vs the budget's. Not rounded."""
    if budget <= 0:
        raise ValueError("budget must be positive")
    return mine - budget, (mine - budget) / budget * 100


def diff_text(mine: float, budget: float) -> str:
    """Same wording and rounding as the page's JavaScript (budgetDiffText)."""
    d, p = difference(mine, budget)
    sign = "+" if d >= 0 else "-"
    return f"{sign}${abs(d):,.2f} ({sign}{abs(p):.1f}%)"


# Kept in step with diff_text() above; a test runs it in Node and compares.
DIFF_JS = """
function budgetDiffText(mine, budget) {
  var d = mine - budget, p = d / budget * 100;
  var s = d >= 0 ? "+" : "-";
  return s + money(Math.abs(d)) + " (" + s + Math.abs(p).toFixed(1) + "%)";
}
"""
