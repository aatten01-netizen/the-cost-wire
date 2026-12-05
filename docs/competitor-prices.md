# Competitor prices (Andy-only note)

Not shown on the site unless Andy turns on `COMPARE_LIVE=yes`. Re-check before any price decision.

## MyDTN (DTN) — checked Dec 5, 2026
- **Price:** $1,500 a year, "invoiced by email after activation". One price, no monthly option or plan tiers shown.
  Source: https://ag.dtn.com/25-ag-mydtn-signup (page has no date; footer "Copyright 2026"; image files say "FY25", so it may be an older campaign page).
  The page itself talks about local grain bids and market data; it does not mention fertilizer.
- **Fertilizer state averages are for subscribers:** "MyDTN subscribers can access the full DTN Fertilizer Index, which includes state averages."
  Source: DTN Retail Fertilizer Trends, Nov 4, 2026, https://www.dtnpf.com/agriculture/web/ag/crops/article/2026/11/04/uan28-continues-lead-fertilizer-week
  DTN's free weekly article shows national averages.

## What this means for our price (numbers only, Andy decides)
- Pro at $9/month = $108/year if paid monthly, $90/year on the yearly plan; the MyDTN list price is about 14-17 times that.
- MyDTN is a bundle (grain bids, market data, fertilizer index). It is not a like-for-like product, so this supports "state numbers are cheap here", not "we replace DTN".
- Pro stays at $9/month in `src/costwire/pricing.py` until Andy changes it. The Team page still says "Price: ask".

## To turn on the pricing-page box
1. Open both links above yourself and confirm the $1,500 and the "state averages" sentence are still there.
2. GitHub repo > Settings > Secrets and variables > Actions > Variables: add `COMPARE_LIVE` = `yes`.
3. The box shows from the next site build and hides itself 120 days after Dec 5, 2026 (early April 2027) unless a bot re-checks the pages and updates `CHECKED` in `src/costwire/compare.py`.
