# Build Log — The Cost Wire

Newest first.

## 2026-12-10 (3rd run) — Step 26b: real "Since early March" numbers (Illinois)
**Why this step:** 26b was the only open plan step. MyMarketNews (USDA's archive) kept timing out from GitHub, so I added a backup source instead of waiting.
**Built:** `src/costwire/archive_report.py`: if the MyMarketNews listing fails, it asks the Internet Archive's Wayback Machine for copies of USDA's own report link (https://www.ams.usda.gov/mnreports/ams_<n>.pdf) saved before Mar 4, 2026, tries the newest 3, and keeps the first whose printed report date is before Mar 4. Same parser, same checks; the saved source link is the dated Wayback copy, so anyone can open the exact file. `.github/workflows/fetch-archive.yml` now rebuilds the newest brief before the accuracy check (the first run today failed on that, nothing saved). 6 new tests, 385 pass.
**Result:** Action run https://github.com/aatten01-netizen/the-cost-wire/actions/runs/48551267635 saved the Illinois report dated Feb 6, 2026 (7 prices). The Dec 7 brief, home page and Illinois edition now show e.g. "Illinois urea: $770.00/ton (Nov 27, 2026) vs $579.00/ton (Feb 6, 2026), +$191.00 (+33.0%)", both sources linked. Accuracy check passes. Iowa: no Wayback copy before March exists, so Iowa is still missing (new step 26c). QA agent (fresh, sonnet): PASS round 1 (nit: the Feb 6 link text says "USDA AMS" but goes to the archived copy).
**Try it:** open `briefs/2026-12-07.md`, section "Since early March"; `PYTHONPATH=src python3 -m pytest -q tests/test_archive_report.py`.
**Andy:** (1) Iowa (26c): download the last Iowa report dated before Mar 4, 2026 from https://mymarketnews.ams.usda.gov/viewReport/2863 and drop the PDF or its link in chat. (2) Signup still the #1 blocker: add GitHub variables `SIGNUP_EMAIL` + `SIGNUP_LIVE=yes` (docs/signup-by-email.md).
Marketing: none new this run (3rd run today); the ready farm-media pitch marketing/since-march-media-pitch.md can now quote the real Illinois numbers - Andy: reply SEND/POST in chat to have it sent
**Next:** 26c once Andy sends the Iowa PDF; otherwise a new market-scan step.

## 2026-12-10 (2nd run, Bot Fixer retry) — Step (Dec 9 scan): "USDA 2027 cost forecast" context line
**Why this step:** it was the last unchecked plan step that is not blocked (26b still waits on the pre-March PDFs).
**Got the numbers from ERS itself:** the ERS page (https://www.ers.usda.gov/data-products/commodity-costs-and-returns) only links a data file ("Cost-of-production forecasts for major U.S. field crops, 2026F-2027F", last updated 11/10/2026, next update 6/17/2027). This container can't download it, so I added that CSV to the "Fetch sample reports" Action and ran it (https://github.com/aatten01-netizen/the-cost-wire/actions/runs/48530811531). It is now saved as `tests/samples/ers_cop_forecasts_2026f_2027f.csv`.
**Built:** a new fact in `src/costwire/context.py`: "USDA's Economic Research Service forecasts 2027 U.S. corn costs at $983.73 per planted acre (all costs listed), up from $956.65 for 2026; operating costs are $505.98 per acre, with fertilizer at $203.40 (2026: $203.43)." It is credited, dated Nov 10, 2026 and linked, and it shows until Jun 16, 2027, the day before ERS's next update. The "revised up ~14%" claim from the news story is **left out**: the ERS file has no earlier forecast to compare against, so the 14% can't be checked there. A new test checks every number in the line against ERS's CSV. I rebuilt the Dec 7 brief and site; the only change is this one line, and the accuracy check passes. 380 tests pass. QA agent (fresh, sonnet): PASS on round 1.
**Fixed along the way:** the Action also downloaded new copies of the three USDA test PDFs. That broke 5 tests that are pinned to the October reports, so I put the old PDFs back. The new reports still parsed fine.
**Andy:** (1) Signup: add GitHub variables `SIGNUP_EMAIL` + `SIGNUP_LIVE=yes` (docs/signup-by-email.md). (2) 26b: send the pre-Mar 4, 2026 Iowa/Illinois report PDFs (links in the Dec 8 entry).
Marketing: none new this run (second run of the day; loan-sheet posts from the morning run are ready).
**Next:** 26b once the PDFs arrive; otherwise a new market-scan step.

## 2026-12-10 — Step (Dec 9 scan, money): Printable 2027 input cost sheet
**Why this step:** 26b is still blocked on USDA's archive (LOG Dec 8) and the two PDFs from Andy. The next unchecked step was this money step: farmers are budgeting 2027 and sitting down with lenders now, and lenders are the Team plan's buyers.
**Built:** `src/costwire/loan_sheet.py` makes `site/loan-sheet.html`, labeled "Pro / Team sample". For Iowa, Illinois, Minnesota and Wisconsin it lists the newest saved price of every item we have for that state, then Midwest (PADD 2) diesel and propane from EIA. Every line shows its report date and a source link (on paper the full link prints). A row without an https source is left out, a state with nothing saved says so, and cash rent shows only once `data/land.csv` is loaded (it isn't yet, so the sheet says "not loaded yet"). One "Print or save as PDF" button; when printed, the nav and button are hidden. Linked from pricing.html and team.html. It says Pro and Team are "not open yet". No advice wording. 8 new tests, 379 pass. Site rebuilt (new page + one link each on pricing/team), and the accuracy check passes. Checked in Chromium at 375px: no sideways scroll, no errors. QA agent (fresh, sonnet): PASS on round 1. It checked every number against data/fertilizer.csv.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_loan_sheet.py`; open `site/loan-sheet.html` and press the button.
**Andy:** (1) Still the fastest way to start a list (2 min): add GitHub variables `SIGNUP_EMAIL` (a separate inbox) and `SIGNUP_LIVE` = `yes` at https://github.com/aatten01-netizen/the-cost-wire/settings/variables/actions (docs/signup-by-email.md). (2) For cash rent on the sheet, the NASS pull needs the free `NASS_API_KEY` (if it is not set yet). (3) 26b: download the last Iowa (https://mymarketnews.ams.usda.gov/viewReport/2863) and Illinois (https://mymarketnews.ams.usda.gov/viewReport/3195) reports dated before Mar 4, 2026 and drop the PDFs in chat.
Marketing: "Input cost sheet for your loan meeting" posts: Facebook, forum reply, lender note, brief P.S. (marketing/loan-sheet-share-posts.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** "USDA 2027 cost forecast" context line (Dec 9 scan), confirmed on the ERS page itself; or 26b once the PDFs arrive.

## 2026-12-08 — Step 28: Site look refresh + home page hero
**Why this step:** 26b is still blocked: I started the "Fetch archived reports" Action again this morning (https://github.com/aatten01-netizen/the-cost-wire/actions/runs/48064421830); it failed again at "Load archived pre-March reports" (USDA's archive, same as before), so nothing was saved. Every other plan step is done. The site looked plain (default serif, gray boxes, no button at the top), and every share post and the coming signup link land on the home page. Andy's Dec 4 rule says a plain page is worth fixing, so this is today's step.
**Built:** `src/costwire/site.py`: new brand look on every page (field green + harvest gold, clean sans type, green nav bar, white rounded price cards on phones with the price in big green type, gold-edged headline, styled signup box). Home page gets a hero: "What fertilizer, fuel and feed cost this week, on one page." plus one button. Before signup is live the button says "See this week's prices" and jumps to the table; once `SIGNUP_LIVE=yes` it says "Get it free every Monday" and jumps to the signup (it replaces the old green bar). The hero only claims what the site already does (USDA/EIA, linked and dated, data not advice). `src/costwire/pricing.py`: plan cards and buttons restyled to match. No numbers changed; the accuracy check passes. 5 new tests (`tests/test_hero.py`), 371 pass. Checked 8 pages in Chromium at 375px: no sideways scroll, no errors.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_hero.py`; open `site/index.html` on your phone-size browser window.
**Andy:** (1) Fastest way to start a list (2 min): add GitHub variables `SIGNUP_EMAIL` (a separate inbox) and `SIGNUP_LIVE` = `yes` at https://github.com/aatten01-netizen/the-cost-wire/settings/variables/actions (docs/signup-by-email.md). The hero button then becomes "Get it free every Monday". (2) Before emailing any reader, set the unsubscribe link and mailing address (docs/unsubscribe.md). (3) 26b: if today's Action fails again, download the last Iowa (https://mymarketnews.ams.usda.gov/viewReport/2863) and Illinois (https://mymarketnews.ams.usda.gov/viewReport/3195) reports dated before Mar 4, 2026 and drop the PDFs in chat.
Marketing: share card image + 4 captions (marketing/share-card.png, marketing/share-card.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** 26b once the archive loads or Andy sends the PDFs; otherwise a new market-scan step.

## 2026-12-07 — Step 27: "Email me to join" signup (no setup)
**Why this step:** 26b is still blocked. I re-ran the "Fetch archived reports" Action today and USDA's archive timed out again for both Iowa and Illinois (https://github.com/aatten01-netizen/the-cost-wire/actions/runs/47824834137). Every other plan step is done. The signup form has been the #1 blocker to a first dollar for 3 weeks, and the Google Sheet setup takes several steps. So I built a signup that needs only one email address.
**Built:** `src/costwire/site.py`: when `SIGNUP_EMAIL` is a plain email address and `SIGNUP_LIVE=yes` (and there is no form link), the signup box becomes a green "Email me to join" button. It opens the reader's email app with "Subscribe to The Cost Wire" / "Please add me to the free Monday brief. State: IL" (the state they picked in the dropdown). The home page also gets a green "Get this every Monday, free. Sign up by email" bar at the top that jumps to the box (it was only at the very bottom). The bar shows only when signup is live. The Google Sheet form still wins if `SIGNUP_FORM_URL` is set. Addresses with spaces, quotes, `?`, `&` or anything that could change the link are refused. The launch check now counts either option. Both Actions and `.env.example` pass `SIGNUP_EMAIL`. New how-to: `docs/signup-by-email.md`. Rebuilt the site: only 3 CSS lines per page changed, and the box still says "coming soon" until you switch it on. Accuracy check passes. 8 new tests, 365 pass, 1 skipped. I checked it in Chromium at 375px: no sideways scroll, no errors, and the link updates when the state changes.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_signup_email.py`; `SIGNUP_EMAIL=you@example.com SIGNUP_LIVE=yes PYTHONPATH=src python3 -m costwire.site`, open `site/index.html` (rebuild without the vars after).
**Andy:** (1) **Fastest way to start a list (2 min):** make a separate inbox for The Cost Wire, then add GitHub variables `SIGNUP_EMAIL` = that address and `SIGNUP_LIVE` = `yes` at https://github.com/aatten01-netizen/the-cost-wire/settings/variables/actions (steps in docs/signup-by-email.md). (2) Before emailing any reader, set the unsubscribe link and mailing address (docs/unsubscribe.md). (3) 26b: the USDA archive keeps timing out from GitHub. Download the last Iowa (https://mymarketnews.ams.usda.gov/viewReport/2863) and Illinois (https://mymarketnews.ams.usda.gov/viewReport/3195) reports dated before Mar 4, 2026 and drop the PDFs in chat.
Marketing: "Email me to join" launch notes: Facebook post, forum reply, neighbor text, new-subscriber reply (marketing/email-to-join-launch.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** 26b once Andy sends the PDFs; otherwise a new market-scan step.

## 2026-12-06 — Step (Dec 2 scan): "Vs the 2027 budget" compare on the cost-per-acre worksheet
**Why this step:** 26b (pre-March USDA reports) is still blocked on USDA's archive and the two PDFs from Andy. The next unchecked step was the 2027-budget line. It also helps sell Pro: farmers are building 2027 budgets right now, and the worksheet is a Pro feature.
**Changed from the plan (on purpose):** I opened farmdoc's 2027 Illinois Crop Budgets PDF (released August 2026; https://farmdoc.illinois.edu/assets/management/crop-budgets/crop_budgets_2026_Aug.pdf) and the farmdoc daily article (Sep 1, 2026). Neither publishes a per-ton price for anhydrous, urea, UAN, DAP, MAP or potash. They give fertilizer as one $/acre figure per region and rotation. A per-product line on the brief would have had no numbers, and we never guess. So the honest version goes on the worksheet: the farmer's own fertilizer $/acre beside farmdoc's.
**Built:** `src/costwire/budget.py` holds farmdoc's "Fertilizers" row from Tables 1-4 for corn after soybeans, corn after corn, soybeans after corn and soybeans after soybeans (N IL $249/$259/$71/$71, Central high $263/$273/$77/$77, Central low $260/$270/$74/$74, S IL $264/$274/$77/$77). I typed them exactly and matched them on two separate reads of the PDF. When Illinois is picked, `site/worksheet.html` now shows "Vs the 2027 farmdoc budget (Illinois)". The farmer picks a region and rotation and sees "Your fertilizer: $X per acre (N products) vs farmdoc's 2027 budget: $Y per acre. Difference: +/-$Z (N%)." It counts only the fertilizer lines the farmer typed, not diesel, and says so. It shows the source link and date, includes a no-JavaScript list, and adds farmdoc to the Sources list. The box hides for Iowa and disappears by itself after Dec 31, 2027. No advice wording. 8 new tests (including Node vs Python math), 359 pass. The site is rebuilt (only worksheet.html changed), and the accuracy check passes. I checked it in Chromium at 375px: hidden for Iowa, shown for Illinois, $89.30 vs $263.00 = -$173.70 (-66.0%), no sideways scroll, no errors.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_budget.py`; open `site/worksheet.html`, pick Illinois, type an anhydrous rate.
**Andy:** (1) Optional: open the farmdoc PDF above and glance at the "Fertilizers" row in Tables 1-4 to confirm the numbers. (2) Still needed for 26b: download the last Iowa (https://mymarketnews.ams.usda.gov/viewReport/2863) and Illinois (https://mymarketnews.ams.usda.gov/viewReport/3195) reports dated before Mar 4, 2026 and drop the PDFs in chat. (3) Biggest blocker to a first dollar: turn on the signup form (docs/signup-google-sheet.md).
Marketing: "Vs the 2027 budget" worksheet share posts: brief P.S., Facebook post, forum reply, reader reply (marketing/budget-compare-share-posts.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** 26b once Andy sends the PDFs; otherwise a new market-scan step.

## 2026-12-05 — Step (Dec 2 scan, money): "vs paid services" box on the pricing page + MyDTN price check (Nov 25 scan)
**Why this step:** 26b (pre-March USDA reports) is still blocked: I re-ran the "Fetch archived reports" Action today and USDA's archive timed out again for Iowa (https://github.com/aatten01-netizen/the-cost-wire/actions/runs/47522080233). The next two steps were tied together (check DTN's price, then show it next to ours), and the box is a money step: it gives a farmer a reason to pay $9.
**Checked (on DTN's own pages today):** MyDTN is listed at **$1,500 a year** (https://ag.dtn.com/25-ag-mydtn-signup, undated page). DTN's Nov 4, 2026 fertilizer article: "MyDTN subscribers can access the full DTN Fertilizer Index, which includes state averages" (https://www.dtnpf.com/agriculture/web/ag/crops/article/2026/11/04/uan28-continues-lead-fertilizer-week). Written up in the Andy-only note `docs/competitor-prices.md`.
**Built:** `src/costwire/compare.py`: a "State numbers without the $1,500 bill" box on `site/pricing.html` (Pro $9/mo vs MyDTN listed price, both DTN facts linked and dated, plus a fair note that MyDTN includes grain bids and market data we don't). **Hidden** unless `COMPARE_LIVE=yes`, and it hides itself 120 days after the check date so a stale price never sits on the page. Added to `.env.example` and both Actions. Today's live site only got the CSS (box hidden). Checked the box on at 375px in Chromium: no sideways scroll, no errors. 8 new tests, 351 pass. Accuracy check passes.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_compare.py`; `COMPARE_LIVE=yes PYTHONPATH=src python3 -m costwire.site`, open `site/pricing.html` (rebuild without it after).
**Andy:** (1) open the two DTN links in docs/competitor-prices.md; if they still say $1,500 and "state averages", add GitHub variable `COMPARE_LIVE` = `yes` (Settings > Secrets and variables > Actions > Variables). (2) Still needed for 26b: download the last Iowa (https://mymarketnews.ams.usda.gov/viewReport/2863) and Illinois (https://mymarketnews.ams.usda.gov/viewReport/3195) reports dated before Mar 4, 2026 and drop the PDFs in chat. (3) Biggest blocker to a first dollar: turn on the signup form (docs/signup-google-sheet.md).
Marketing: "Why pay $9?" price replies: brief P.S., Facebook post, two reader replies (marketing/price-objection-replies.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** "Vs the 2027 budget" line (Dec 2 scan, farmdoc 2027 Illinois budget), or 26b once Andy sends the PDFs.

## 2026-12-01 — Step (Nov 25 scan): "Context" line on the brief (AFBF fertilizer survey)
**Why this step:** the first unchecked step (26b, load the pre-March USDA reports) is blocked: USDA's archive timed out from GitHub on Nov 24 and this container can't reach it; LOG already asks Andy for the two PDFs. The next step that doesn't depend on it was this one. It gives the free brief a share-worthy reason to sign up, which is what the first dollar needs.
**Built:** `src/costwire/context.py`: a short list of sourced facts from outside our price data. A fact only shows if it has text, a source name, an https link and a publish date, and only until its `show_until` date (so it drops off by itself; this one runs to Mar 31, 2027). First fact, checked word for word against AFBF's own page today: "In an American Farm Bureau Federation survey of more than 5,700 farmers (April 3-11, 2026), around 70% said they were unable to afford all the fertilizer they needed for the 2026 season; in the Midwest it was 48%." Source: https://www.fb.org/intel/markets/farm-bureau-survey-reveals-real-impact-of-fertilizer-availability-and-price (Apr 14, 2026). The brief (Markdown, HTML, every state edition) gets a "Context" section with the note "Not our numbers." New accuracy check `check_context` (main check + every state edition) fails if the line is changed, missing or extra. 10 new tests, 342 pass, 1 skipped. Rebuilt the Nov 30 brief and site (only the new section added), accuracy check passes.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_context.py`; open `site/index.html` and look under the nitrogen section.
**Andy:** (1) still the fastest unblock for step 26b: download the last Iowa (https://mymarketnews.ams.usda.gov/viewReport/2863) and Illinois (https://mymarketnews.ams.usda.gov/viewReport/3195) reports dated before Mar 4, 2026 and drop the PDFs in chat. (2) Biggest blocker to a first dollar is still turning on the signup form (docs/signup-google-sheet.md).
Marketing: "Can't afford all the fertilizer" context share posts: brief P.S., Facebook, forum reply, video hook (marketing/context-share-posts.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** 26b once Andy sends the PDFs; otherwise the MyDTN price check (Nov 25 scan) for the Team/Pro price decision.

## 2026-11-24 — Step 26a: Archived pre-March report loader + "Fetch archived reports" Action
**Why split:** step 26 needs the late-Feb 2026 USDA PDFs, but this container can't reach USDA's sites (proxy refuses www.ams.usda.gov and mymarketnews.ams.usda.gov). So I split it: 26a (the code + an Action that runs on GitHub, which can reach USDA) is done; 26b is running it and checking the numbers.
**Built:** `src/costwire/archive_report.py`. For Iowa (report 2863) and Illinois (3195) it reads the USDA MyMarketNews file repository listing (newest first, up to 30 pages), collects each PDF link and the date in its path, picks the newest dated before Mar 4, 2026, downloads it, reads it with the same parser as the weekly pull, and **refuses it unless the date printed in the report itself is before Mar 4** (never trusts the link alone; no number typed by hand). Saved to `data/fertilizer.csv` with the archive PDF as the source link; re-running adds nothing. One state failing doesn't stop the other. New Action `.github/workflows/fetch-archive.yml` (run by hand): loads both, rebuilds the site, runs the accuracy check and tests, commits. Optional inputs `state` + `url` to load one exact archive PDF if the automatic search misses. 9 new tests (no network), 332 pass, 1 skipped. Accuracy check passes.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_archive_report.py`; on GitHub: Actions > Fetch archived reports > Run workflow.
**Ran it:** triggered the Action once this run (https://github.com/aatten01-netizen/the-cost-wire/actions/runs/45398593402). It failed safely: mymarketnews.ams.usda.gov timed out (60 s read timeout) for both Iowa and Illinois, so nothing was saved and the site is unchanged. USDA's archive site seems slow or blocks GitHub's servers.
**Andy:** (1) easiest: open https://mymarketnews.ams.usda.gov/viewReport/2863 and /viewReport/3195 in your browser, open "Previous reports", download the last Iowa and Illinois report dated before Mar 4, 2026, and drop both PDFs in the chat (or upload to tests/samples/). A bot then loads them with `python -m costwire.iowa_cost --pdf` / `illinois_cost --pdf`. Or copy each PDF's link and run the Action with `state` = IA (or IL) and `url` = that link: https://github.com/aatten01-netizen/the-cost-wire/actions/workflows/fetch-archive.yml (2) Biggest blocker to a first dollar is still turning on the signup form (docs/signup-google-sheet.md).
Marketing: "Since early March" story pitch to 3 farm news desks + follow-up (marketing/since-march-media-pitch.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** Step 26b: run the Action, confirm the section shows real IA/IL numbers; fix the link finder if the real listing differs.

## 2026-11-18 — Step (Nov 18 scan): "Since early March" section on the brief and state editions
**Built:** `src/costwire/since_march.py`. For each Iowa/Illinois fertilizer (anhydrous, urea, UAN 28/32, DAP, MAP, potash) it compares the newest saved USDA AMS price with the newest saved report from the SAME AMS report dated before March 4, 2026, in $ and %. The brief (and every state edition) gets a "Since early March" section, one line per fertilizer, e.g. "Iowa anhydrous ammonia: $X/ton (Nov 13, 2026) vs $Y/ton (Feb 26, 2026), +$Z (+N%). Sources: [USDA AMS, Nov 13, 2026](link), [USDA AMS, Feb 26, 2026](link)." A fertilizer with no pre-March report is left out; no report dated exactly Mar 4 or later counts as the baseline. New accuracy check `check_since_march` runs in the main accuracy check and on every state edition. 7 new tests, 323 pass, 1 skipped.
**Today:** our saved data starts Oct 30, 2026, so there is no pre-March report yet and the section correctly does not show (site rebuilt: no changes, accuracy check passes). It turns on by itself once an older report is saved.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_since_march.py`
**Andy:** (1) optional, to make the section show real numbers: download one late-Feb 2026 Iowa Production Cost Report (ams_2863) and Illinois report (ams_3195) PDF from the USDA MyMarketNews archive (https://mymarketnews.ams.usda.gov/), drop them in the chat or run `PYTHONPATH=src python3 -m costwire.iowa_cost --pdf <file>` and `... illinois_cost --pdf <file>`. Added as PLAN step 26 so a bot can do it if it can reach the archive. (2) Still the biggest blocker to a first dollar: turn on the signup form (docs/signup-google-sheet.md). (3) Pick a Team price.
Marketing: "Since early March" share posts: brief P.S., Facebook, forum reply, "good time to buy?" reply (marketing/since-march-share-posts.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** Step 26: load an archived pre-March IA/IL AMS report so the section shows real numbers.

## 2026-11-18 — Step (Nov 18 scan, money): Team plan page for ag businesses (night shift)
**Why this step:** the first unchecked step ("since early March" line) is a nice-to-have on the free brief. The Team plan step is a new pricing page aimed at business buyers who already pay more than $9 (Pro Farmer, DTN), so it gets the product closer to a first, bigger dollar (money rule). I did it first; "since early March" is next.
**Built:** `src/costwire/team.py` writes `site/team.html` on every site build: who it's for (ag lenders, agronomists/CCAs, co-ops and ag retailers), what they get (state editions to share with clients, price-move alerts, the worksheet, sourced numbers, one bill), price shown as **"Price: ask"** (`TEAM_MONTHLY = None` until Andy picks one; no made-up number), FAQ (data not advice; never a farmer's quote or a dealer name). Checkout is a mock (disabled "Team is not open yet") unless Andy sets a price AND `TEAM_CHECKOUT_URL` (Stripe link) AND `TEAM_CHECKOUT_LIVE=yes`. When the free signup is live, a "Tell me when Team opens" form posts `plan=team`, `team_role` and `team_size` (client-count range) to the same Google Sheet. `python -m costwire.team signups.csv` prints counts only by role and size. The pricing page now links to it ("Lender, agronomist or co-op?"). Apps Script in `docs/signup-google-sheet.md` saves columns H-J; `.env.example` and the weekly Action pass the Team checkout switch. 12 new tests, 316 pass, 1 skipped. Site rebuilt (only pricing.html +1 line and the new team.html), accuracy check passes; team page checked in Chromium at 375px with the form on and off: no sideways scroll, no errors.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_team.py`; `PYTHONPATH=src python3 -m costwire.site`, open `site/team.html`. To see the form: add `SIGNUP_FORM_URL=https://example.com/exec SIGNUP_LIVE=yes` (rebuild without them after).
**Andy:** (1) when you set up the signup Sheet, use the updated Apps Script and add `plan`, `team_role`, `team_size` in H1-J1. (2) Decision: a Team price (e.g. per office per month); until then the page says "ask". (3) Still the biggest blocker: turn on the signup form.
Marketing: Team plan outreach, 4 messages to ag lenders, agronomists, co-ops, farm consultants + follow-up (marketing/team-plan-outreach.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** "Since early March" line on the brief and state editions (Nov 18 scan).

## 2026-11-17 — QA (the-cost-wire, 11:43 AM run)
**Checked:** 302 tests pass, 1 skipped (in a clean venv; this container's system `cryptography` package is broken, which made 7 PDF tests fail outside a venv; that is the container, not the code, and GitHub Actions installs fresh). Rebuilt the site in a scratch copy: no unexpected changes, accuracy check passes, launch check 8 of 12 (the 4 open items are Andy's keys/sign-ups). Opened all 16 pages in Chromium at 375px, plus home and pricing with the signup + Pro waitlist turned on: no page errors, no broken local links, no sideways scroll, disclaimer on every page. Read the new waitlist tally code: no bugs found.
**Found:** the pricing page's "Pro (coming soon)" label and FAQ were hard-coded. The day Andy turns on Stripe checkout (PRO_CHECKOUT_URL + PRO_CHECKOUT_LIVE=yes), the page would show a working "Start Pro, $9/month" button right next to "(coming soon)", "Is Pro open now? Not yet... Nothing on this page charges you." That is misleading to a paying farmer. Also, today's answer said "Pro opens once its features are built", but every Pro feature is already built.
**Fixed:** `src/costwire/pricing.py`: the "(coming soon)" label and the "Is Pro open now?" / "Can I cancel?" answers now follow the checkout switch. Not live: "Not yet... Pro opens once enough farmers tell us they'd pay for it. Nothing on this page charges you." Live: "Yes. Pro is $9/month or $90/year, paid through Stripe. The free brief stays free." and "Cancel any time." Rebuilt `site/pricing.html` (only that one FAQ sentence changed today). 3 new tests, 305 pass, 1 skipped.
**Verify:** `PYTHONPATH=src python3 -m pytest -q tests/test_pricing.py`; to see the live version: `PRO_CHECKOUT_URL=https://buy.stripe.com/test_x PRO_CHECKOUT_LIVE=yes PYTHONPATH=src python3 -m costwire.site`, open `site/pricing.html`, then rebuild without the vars so it isn't committed.

## 2026-11-17 — Step 25: Pro waitlist on the pricing page
**Why this step:** every PLAN step was done. The last thing between "Pro is built" and "open checkout" is BRIEF.md's test: 5 farmers say they'd pay. The pricing page had only a disabled button, so it couldn't collect that answer. A waitlist that asks "would you pay?" is the closest step to a first dollar (money rule), so I added it as Step 25.
**Built:** `src/costwire/pro_waitlist.py`. The pricing page (Pro plan) now shows a "Tell me when Pro opens" form: one question (Yes $9/month / Yes $90/year / Maybe, at a lower price), email, optional state, bot trap. It posts `pro_plan` to the same Google Sheet as the free signup. It only appears when the signup is live (SIGNUP_FORM_URL + SIGNUP_LIVE=yes) and Pro checkout is NOT live; once Stripe checkout is on, it disappears. Today (signup not live) the page looks the same, just a little extra CSS. `python -m costwire.pro_waitlist signups.csv` prints counts only (no emails, writes no file): clear yes (monthly + yearly) vs the goal of 5, maybe, clear yes per state; newest answer per reader wins and a later plain signup never wipes it. `docs/signup-google-sheet.md`: Apps Script saves column G `pro_plan`, plus how to run the tally. 10 new tests, 303 pass. Checked the live form in Chromium at 375px: no sideways scroll, no errors.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_pro_waitlist.py`; to see the form: `SIGNUP_FORM_URL=https://example.com/exec SIGNUP_LIVE=yes PYTHONPATH=src python3 -m costwire.site` then open `site/pricing.html` (rebuild without the vars after, so it isn't committed).
**Andy:** (1) when you set up the signup Sheet, use the updated Apps Script in docs/signup-google-sheet.md and type `pro_plan` in G1 (already deployed? Manage deployments > New version). (2) Turn on the signup (SIGNUP_FORM_URL + SIGNUP_LIVE=yes): that is still the biggest blocker, and it now turns on the waitlist too. (3) From the earlier run: unsubscribe form + mailing address (docs/unsubscribe.md).
Marketing: "Tell me when Pro opens" waitlist push: brief P.S., Facebook post, reader reply (marketing/pro-waitlist-push.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** new PLAN step or market scan; candidate: a "manage my email" form (change state / alerts off) on the same Sheet.

## 2026-11-17 — Step 24: Unsubscribe link + mailing address on every email (night shift)
**Why this step:** every PLAN step was done. Before any real reader can get the brief, a state edition or a Pro alert (and so before anyone can pay), US email law (CAN-SPAM) needs a working unsubscribe and a mailing address in every email, and opt-outs must be honored. None of our emails had either. This is deploy-readiness for the paid product (money rule), so I added it as Step 24.
**Built:** `src/costwire/unsubscribe.py`. Every email we build (weekly brief `email_brief`, state editions `state_email`, price alerts `alerts`) now ends with a footer: "You get this because you signed up for The Cost Wire. Unsubscribe: <link>. The Cost Wire, <address>", plus a `List-Unsubscribe` header so Gmail/Outlook show their own unsubscribe button. The link comes from `UNSUBSCRIBE_URL` (only https:// or mailto: accepted) and the address from `MAIL_POSTAL_ADDRESS`, both env only, never committed. If one is missing the footer says "[... not set]" instead of guessing, and the launch check lists it. `UNSUBSCRIBES_FILE` (a CSV outside the repo) is read by the state-edition email and the alerts, and everyone on it is skipped before anything is sent. Still test-address-only everywhere; nothing was emailed. `docs/unsubscribe.md` is the how-to; `.env.example` updated. 15 new tests, 292 pass, 1 skipped.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_unsubscribe.py`; `PYTHONPATH=src python3 -m costwire.launch_check` (now 12 items).
**Andy:** (1) make the free unsubscribe Google Form (docs/unsubscribe.md, 5 minutes) and (2) decide which mailing address goes in every email (PO box or business address; it is public). Biggest blocker to a first dollar is still turning on the signup form (docs/signup-google-sheet.md).
Marketing: unsubscribe form text + one-question exit survey (marketing/unsubscribe-exit-survey.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** code is ahead of readers. Next run: a new PLAN step or market scan; candidate: a one-page "manage my email" form (change state / switch to the main brief / alerts off) using the same Sheet.

## 2026-11-16 — Step 23: Email each reader their state edition (test address only)
**Why this step:** every PLAN step was done. Step 22 lets readers pick a state, but nothing used that choice. Turning it into the email each reader gets is the delivery side of the "your state's brief" Pro feature, so it makes Pro sellable sooner (money rule). Added as Step 23.
**Built:** `src/costwire/state_email.py`. `python -m costwire.state_email` reads `READERS_FILE` (the `email,state` file from Step 22, kept outside the repo), groups readers: Iowa/Illinois/Minnesota/Wisconsin readers get their state edition (same builder and accuracy check as the site's state pages); readers with no state, or a state with no published prices, get the main brief. **Default is a dry run**: it prints how many readers would get each edition and sends nothing. Only with `STATE_EMAIL_LIVE=yes` + `RESEND_API_KEY` + `BRIEF_TEST_EMAIL` does it send real email, and then just ONE test email per edition (max 5) to Andy's test address, with a note saying how many readers it would go to and that none were emailed. Reader emails are never printed or put in the email. `.env.example` and `docs/signup-google-sheet.md` updated. 9 new tests (Resend never called), 277 pass. Dry run on the real data with a 4-reader scratch file: Iowa, Illinois and Minnesota editions + main brief, 1 each, nothing sent.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_state_email.py`; make `readers.csv` outside the repo (`email,state` + `you@example.com,IA`), then `READERS_FILE=/path/readers.csv PYTHONPATH=src python3 -m costwire.state_email`.
**Andy:** optional: (1) add `STATE_EMAIL_LIVE=yes RESEND_API_KEY=... BRIEF_TEST_EMAIL=you@example.com` to the command above to see each state edition in your inbox. Biggest blocker to a first dollar is still turning on the signup form (docs/signup-google-sheet.md); there are no readers to send to until then.
Marketing: "Your state's edition is here" launch note: email intro, Facebook post, forum reply (marketing/state-edition-email-launch.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** sending to real readers stays off until Andy says so. Next code step needs a new PLAN step (e.g. a one-click "switch to full brief / change state" reply handler) or a market scan.

## 2026-11-16 — QA (the-cost-wire, 5:43 AM run)
**Checked:** all 266 tests pass, pyflakes clean. Rebuilt the site in a scratch copy (no unexpected changes) and opened all 15 pages (home, archive, 3 briefs, cash rent, alerts, pricing, pro sample, worksheet, 5 state pages) in Chromium at phone width (375px): no page errors, no broken local links, no sideways scroll, disclaimer on every page.
**Found:** the Sources list in the brief (and every state edition) showed "U.S. Energy Information Administration (EIA)" twice with two different links (one is the diesel page, one is the propane page). A reader couldn't tell which link backs which number.
**Fixed:** `src/costwire/brief.py` `sources()`: when one agency has more than one link, each line now says what it covers, e.g. "U.S. Energy Information Administration (EIA): on-highway diesel (retail)" and "...: residential propane". Sources with one link are unchanged. Rebuilt the Nov 9 brief, home page and state editions (only those 2 source lines changed; the older archive briefs were left as published). Accuracy check passes. 1 new test, 267 pass, 1 skipped.
**Verify:** `PYTHONPATH=src python3 -m pytest -q tests/test_brief.py`; open `site/index.html` and scroll to "Sources".

## 2026-11-16 — Step 22: State choice on the free signup (night shift)
**Why this step:** every PLAN step was done. The state editions (Step 21) exist, but nobody can tell us their state, so we could never email a reader their own state's brief. A state on the signup is the first piece of that Pro feature, so I added it as Step 22 (money rule).
**Built:** the free signup box now has an optional "Your state" dropdown (Iowa, Illinois, Minnesota, Wisconsin, Other / skip; nothing picked by default). On the "coming soon" box it is disabled like the rest; on the live box it posts a `state` field. `docs/signup-google-sheet.md` has the updated Apps Script (saves a 6th column, `state`, only if it is IA/IL/MN/WI). New `src/costwire/state_list.py`: `python -m costwire.state_list signups.csv readers.csv` turns the downloaded Sheet into `email,state`, one row per reader (newest signup wins; a later alert-only row doesn't wipe their state; bad emails skipped; works with an old Sheet that has no state column; refuses to write inside the repo; prints readers per state). Nothing is emailed. 8 new tests, 266 pass, 1 skipped. Site rebuilt (only the dropdown + one CSS line changed), accuracy check passes, live-mode form checked at 375px in Chromium: no sideways scroll, no errors.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_state_list.py`; `PYTHONPATH=src python3 -m costwire.site`, open `site/index.html` and scroll to "Get the brief by email".
**Andy:** when you set up the signup Sheet, use the NEW Apps Script in `docs/signup-google-sheet.md` and add `state` in cell F1 (already deployed? Manage deployments > New version). Biggest blocker to a first dollar is still turning on the signup form.
Marketing: welcome email for new signups with the "which state?" question (marketing/welcome-email.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** a new PLAN step: email each reader their state edition (test address only, off unless a go-ahead switch is set), using `readers.csv`.

## 2026-11-15 — Step 21: State editions of the brief
**Why this step:** every PLAN step was done. The pricing page promises Pro readers "your state's numbers first, in a brief built for your state", the one Pro feature not built yet, so building it makes Pro sellable sooner (money rule). Added as step 21.
**Built:** `src/costwire/state_brief.py` writes `site/state/ia.html`, `il.html`, `mn.html`, `wi.html` and a `site/state/index.html` list on every site build, linked from the pricing page ("Preview your state's brief"). Each is the same brief template with only that state's published prices plus the Midwest-wide (PADD 2) EIA fuel prices, and its headline is that state's own biggest move. A state with no prices of its own gets no page. The accuracy check runs on every edition before it's written (a wrong or missing number stops the site build). Labeled "Pro preview: free to look at while Pro is not open". Small change in `brief.py`: the title can say "Iowa edition"; the main brief is unchanged. MN/WI editions only have distillers grains + Midwest fuel today (that's all USDA publishes for them in our data). 7 new tests, 259 pass. Site rebuilt, accuracy check passes, state pages and pricing checked at 375px: no sideways scroll, no errors.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_state_brief.py`; `PYTHONPATH=src python3 -m costwire.site`, open `site/state/index.html`. Live after the next deploy: https://aatten01-netizen.github.io/the-cost-wire/state/index.html
**Andy:** one decision: keep the state editions (and worksheet) free previews for signups, or Pro-only once checkout opens? Biggest blocker to a first dollar is still turning on the signup form (docs/signup-google-sheet.md).
Marketing: "Your state's brief" share posts (marketing/state-edition-share-posts.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** every Pro feature on the pricing page now exists. Next run: a new PLAN step, e.g. a state choice on the signup form so each reader can later get their state edition by email.

## 2026-11-15 — Step 20: Cost-per-acre worksheet (night shift)
**Why this step:** every PLAN step was checked off. The pricing page already promises Pro readers a "cost-per-acre worksheet", but it didn't exist. Building the missing paid feature makes Pro sellable sooner (money rule), so I added it as step 20.
**Built:** `src/costwire/worksheet.py` writes `site/worksheet.html` on every site build, linked from the pricing page ("Try the cost-per-acre worksheet"). Pick Iowa or Illinois. Each fertilizer (anhydrous, urea, UAN28/32, DAP, MAP, potash) and farm diesel shows the newest published USDA AMS price with its report date and source link. The farmer types their own rate (lb/acre, gal/acre for diesel) and gets $/acre per line plus a total. They can type their own quote on any line, and that line then says "(your quote)". There are no default rates (the rates belong to the farmer, so the page never guesses one), and a product with no published price is left out. Everything stays in the browser: no form, nothing is sent. If JavaScript is off, it shows a plain price list. Labeled "Pro preview: free to try while Pro is not open". 8 new tests, including one that runs the page's JavaScript math in Node and checks it matches Python. 251 pass, 1 skipped. Site rebuilt and the accuracy check passes. Checked in Chromium at 375px: 180 lb anhydrous at $902.33/ton = $81.21/acre, a $850 quote gives $76.50, no sideways scroll, no errors.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_worksheet.py`; `PYTHONPATH=src python3 -m costwire.site`, then open `site/worksheet.html`.
**Andy:** one decision: should the worksheet stay a free preview (good for signups) or go Pro-only once checkout opens? Biggest blocker to a first dollar is still turning on the signup form (docs/signup-google-sheet.md).
Marketing: cost-per-acre worksheet share posts (marketing/worksheet-share-posts.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** the last Pro feature on the pricing page that isn't built yet: "your state's numbers first" brief. It needs a new PLAN step (or a market scan).

## 2026-11-14 — Market-scan step: Cost per pound of N line
**Built:** `src/costwire/nitrogen.py` + a new "Cost per pound of nitrogen" section in the weekly brief (Markdown, web page and email). For Iowa and Illinois anhydrous, urea, UAN28 and UAN32: USDA AMS $/ton ÷ pounds of N in a ton (from the product grade: 82-0-0 = 1,640 lb, 46-0-0 = 920, 28-0-0 = 560, 32-0-0 = 640), each line showing the price, report date and the math. Any item with no saved price is left out (today: Iowa urea and UAN28 aren't in the saved Iowa report, so they're skipped). Numbers only, no "best buy". The accuracy check now also checks these lines against the data (a changed or missing line stops the build). Rebuilt the Nov 9 brief and site (only the new section added; accuracy check passes; 375px, no sideways scroll). 7 new tests, 244 pass.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_nitrogen.py`; open `briefs/2026-11-09.md` and look for "Cost per pound of nitrogen" (e.g. Iowa anhydrous $0.55/lb N).
**Andy:** nothing new. Biggest blocker to a first dollar is still turning on the signup form (docs/signup-google-sheet.md).
Marketing: "Cost per pound of N" share posts (marketing/n-cost-share-posts.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** every PLAN step is checked off. Next run needs a new market scan or PLAN step from Andy.

## 2026-11-14 — Market-scan step: Sample Pro alert page (night shift)
**Why this step first:** it was listed after the cost-per-pound-of-N line, but showing a buyer the alert they'd get helps sell Pro sooner (money rule).
**Built:** `src/costwire/pro_sample.py` writes `site/pro-sample.html` on every site build, linked from the pricing page ("See a sample Pro alert"). It uses the exact same move finder and email text as the real alerts, built only from `data/fertilizer.csv`: it picks the biggest real move (in %) of at least $5 between two saved reports (same source and unit, at most 45 days apart) and shows the email a Pro reader with the matching setting (e.g. "$25 or more") would have gotten, plus the source links. No reader email on the page. **Today it honestly says "No sample yet"**: every item has only one saved report date (Oct 30 / Nov 2), so there is no real move, and no number is made up. It fills in by itself after the next report is pulled. 8 new tests (237 pass, 1 skipped). Site rebuilt, accuracy check passes, page checked at 375px with no sideways scroll.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_pro_sample.py`; `PYTHONPATH=src python3 -m costwire.site`, open `site/pro-sample.html`.
**Andy:** nothing new. Biggest blocker to a first dollar is still turning on the signup form (docs/signup-google-sheet.md).
Marketing: "See a sample Pro alert" share posts (marketing/pro-sample-share-posts.md; post only once the page shows a real move) - Andy: reply SEND/POST in chat to have it sent
**Next:** market-scan step "cost per pound of N" line on the brief.

## 2026-11-13 — QA (the-cost-wire, 5:43 PM run)
**Checked:** 228 tests pass (`python3 -m pip install -r requirements.txt cffi pytest`). In a scratch copy ran the full weekly job offline (pulls fail on network as expected, then changes → brief → accuracy check → site all pass) and the launch check (8 of 11 ready; the 3 open items are Andy's). Opened all 6 pages at phone width (375px) in Chromium: no page errors, no broken local links, disclaimer on every page.
**Found:** on a phone, the weekly price table only showed Item, Region, Price and the two change columns. The **As of** date and **Source** link (the two things every number must show) were hidden off the right edge with no hint you could swipe, and the hidden Source column made every row about 3 lines tall.
**Fixed:** `src/costwire/brief.py`: on screens 600px or narrower, each price is now a small labeled card (Item, Region, Price, vs 2 weeks, vs 1 year, As of, Source), all on screen. Desktop table unchanged. Rebuilt the Nov 9 brief and the home page: same words and numbers, new layout only (accuracy check passes). 2 new tests: every cell carries its column label, plus a real-browser 375px check that the source link is on screen (skips if Python Playwright isn't installed, as it isn't here; I checked it by hand with Node Playwright). 229 pass, 1 skipped.
**Verify:** `PYTHONPATH=src python3 -m pytest -q tests/test_brief.py`; open `site/index.html` on your phone, or shrink the browser window narrow.

## 2026-11-13 — Step 19: Real alert sender (Resend, test address only)
**Built:** `src/costwire/alerts.py` now has a `ResendSender`. It sends real email through Resend, but EVERY alert goes to Andy's one test address (`BRIEF_TEST_EMAIL`), never to a reader. The subject says which reader it was meant for (`[TEST for reader@farm.com] ...`) and the first line says the reader was NOT emailed. It's off unless `ALERTS_LIVE=yes` AND `RESEND_API_KEY` AND `BRIEF_TEST_EMAIL` are all set; otherwise the mock sender is used and nothing is sent. Safety extras: max 10 test emails per run; only alerts that really went out are remembered (a failed send gets retried next run); if live is asked for but the key is missing, the dry run writes to `alerts_sent_mock.csv` so it can't block the real test later. Errors print the error type only, never the key. Still not in the weekly job (no reader list yet). `.env.example` has `ALERTS_LIVE`. 10 new tests, Resend never called (228 total, all pass).
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_alert_sender.py`. Real test (on your computer): make `alerts.csv` OUTSIDE the repo with `email,item,region,threshold` + a row like `you@example.com,anhydrous,IA,1`, then `ALERTS_LIVE=yes RESEND_API_KEY=... BRIEF_TEST_EMAIL=you@example.com ALERTS_FILE=/path/alerts.csv PYTHONPATH=src python3 -m costwire.alerts`. It only emails if the two newest saved reports moved at least your amount.
**Andy:** optional now: (1) free Resend key at https://resend.com/api-keys (same one as Step 11, if made), (2) run the real test above and check your inbox. Biggest blocker to a first dollar is still the signup form go-live (docs/signup-google-sheet.md).
Marketing: Pro alerts founding-tester invite (marketing/pro-alerts-beta-invite.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** market-scan step "Sample Pro alert page" (site/pro-sample.html), done before the cost-per-pound-of-N line because it helps sell Pro.

## 2026-11-13 — Step 18: Alert sign-up on the site (night shift)
**Built:** `src/costwire/alert_signup.py`. New page `site/alerts.html` ("Alerts" is in every page's nav, and the pricing page links to it): a reader picks an item + state (only ones we actually publish, from `data/fertilizer.csv`) and a dollar amount ($5-$100). It is a disabled "coming soon" preview unless `SIGNUP_FORM_URL` is set AND the new go-ahead `ALERTS_SIGNUP_LIVE=yes` (separate from the free signup, since alerts are Pro). It posts to the same Google Sheet. `docs/signup-google-sheet.md` now has a new Apps Script that saves `alert_item`, `alert_region`, `alert_threshold` columns, plus how to turn the Sheet into the alert list: `python -m costwire.alert_signup sheet.csv alerts.csv` writes the ALERTS_FILE format (newest choice wins, bad/unknown choices skipped, refuses to write inside the repo because it holds emails). Also fixed: the weekly Action never passed `PRO_CHECKOUT_URL`/`PRO_CHECKOUT_LIVE` to the site build, so Step 16's checkout switch could not have turned on; it does now (plus `ALERTS_SIGNUP_LIVE`). Nav wraps on phones. 8 new tests (217 total, all pass); accuracy check passes; alerts, home and pricing pages checked at 375px, no sideways scroll.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_alert_signup.py`; `PYTHONPATH=src python3 -m costwire.site`, open `site/alerts.html`.
**Andy:** nothing required now. When you turn on the signup form, paste the NEW Apps Script from `docs/signup-google-sheet.md` (and add the 3 new header columns). Add repo variable `ALERTS_SIGNUP_LIVE=yes` only when you want to take alert sign-ups.
Marketing: alert sign-up launch posts (marketing/alerts-page-launch-posts.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** Step 19, real alert sender through Resend (test address only, off unless ALERTS_LIVE=yes).

## 2026-11-12 — Step 17: Price-move alerts (mock sender) — extra run
**Why this step:** alerts are the one core Pro feature on the pricing page; nothing can be sold without them.
**Built:** `src/costwire/alerts.py`. A reader picks an item, a state and a dollar amount. After a pull, it compares the two newest published reports for that item and state (same USDA/EIA source and unit, at most 45 days apart; otherwise no alert, never a guess) and writes a short alert for every reader whose move hit their amount, up or down. Each alert has both prices, both dates, the source links, "Data, not advice" and "reply STOP". It remembers what it already alerted, so the same report never alerts twice. Sending is a MockSender only: no real email. Reader emails never go in this public repo: the list is a CSV outside it (`ALERTS_FILE`), and `alerts*.csv` is now git-ignored. 8 new tests (209 total, all pass). Dry run on real data: 0 alerts, correct (only one report date saved so far).
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_alerts.py`; make a CSV outside the repo with `email,item,region,threshold` (e.g. `you@example.com,anhydrous,IA,25`) and run `ALERTS_FILE=/path/alerts.csv PYTHONPATH=src python3 -m costwire.alerts` (prints what would go out, sends nothing).
**Andy:** nothing now. Not in the weekly job yet on purpose (no reader list exists).
Marketing: Pro alerts announcement (brief P.S. + sample alert) (marketing/pro-alerts-announcement.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** Step 18, alert sign-up on the site (item, state, amount).

## 2026-11-12 — Step 16: Pricing page (Free vs Pro, mock checkout)
**Why this step:** every PLAN step was done, and the new money-goal rule says pick what makes the product sellable sooner. A pricing page with checkout behind a mock is the first piece of a paid tier.
**Built:** `src/costwire/pricing.py` writes `site/pricing.html` on every site build: Free ($0, what's live today) vs Pro (coming soon, $9/month or $90/year per BRIEF.md's $9-15 range), plus a short Q&A and the data-not-advice line. "Pricing" is in every page's nav. The Pro button is disabled ("Pro is not open yet") unless `PRO_CHECKOUT_URL` is a Stripe Payment Link (https://buy.stripe.com/...) AND `PRO_CHECKOUT_LIVE=yes`; anything else stays a mock. The free signup box now has `id="signup"` so the pricing page can link to it. Launch check has a new "Pricing page built" line (8 of 11 ready). Added `REVENUE.md`. 8 new tests (201 total, all pass). Pricing and home pages checked at 375px: no sideways scroll.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_pricing.py`; `PYTHONPATH=src python3 -m costwire.site`, open `site/pricing.html`. Live after the next deploy: https://aatten01-netizen.github.io/the-cost-wire/pricing.html
**Andy:** nothing required now. Later: (1) turn on the signup form (docs/signup-google-sheet.md) — biggest blocker to a first dollar; (2) change the Pro price in `src/costwire/pricing.py` if you want something other than $9; (3) only once alerts exist, make a Stripe Payment Link (https://dashboard.stripe.com/payment-links) and add `PRO_CHECKOUT_URL` + `PRO_CHECKOUT_LIVE=yes` as repo variables. Don't sell Pro before its features work.
Marketing: Pro "would you pay?" reader survey (marketing/pro-interest-survey.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** Step 17, price-move alerts (core Pro feature) behind a mock sender.

## 2026-11-12 — QA (the-cost-wire)
**Checked:** 187 tests pass (needs `pip install -r requirements.txt cffi pytest`; without pdfplumber installed 7 Iowa PDF tests fail, which is a setup issue, not a bug). In a scratch copy ran changes → brief → accuracy check → site → launch check: all pass, `site/feed.xml` is valid XML (7 of 10 launch items ready; the 3 open ones are Andy's: NASS key, test email key, signup go-live). All 5 pages at 375px: no sideways scroll, disclaimer on each, no broken local links, no page errors.
**Fixed:** nothing was broken, so I added tests for the accuracy check (the guard that stops a bad number reaching farmers). 6 new tests cover paths that had none: a duplicated table row, a row missing a column, a source link downgraded to http, a source dropped from the Sources list, the disclaimer deleted, and the whole 12-week trend section deleted. All are caught. 193 tests, all pass.
**Verify:** `PYTHONPATH=src python3 -m pytest -q tests/test_accuracy.py`.

## 2026-11-12 — Step 15: RSS feed
**Built:** every PLAN step was already checked off, so I added step 15 and did it. `src/costwire/feed_rss.py` writes `site/feed.xml` (RSS 2.0) each time the site builds: one item per weekly brief, newest first (max 20), with the brief's own title and headline, its link and date. No new numbers: every word is copied from the brief, which already passed the accuracy check. Every page now has an "RSS" link in the nav and a feed tag in its `<head>` so feed readers find it. Site address comes from optional env var `SITE_URL` (default: the live GitHub Pages address; added to `.env.example`). 5 new tests (187 total, all pass). Site rebuilt; accuracy check passes; all 4 pages checked at 375px, no sideways scroll.
**Try it:** `PYTHONPATH=src python3 -m pytest -q tests/test_feed_rss.py`; `python -m costwire.site` then open `site/feed.xml`. Live after the next Monday job: https://aatten01-netizen.github.io/the-cost-wire/feed.xml
**Andy:** nothing needed. Optional: paste the feed link into a free reader (Feedly, Outlook) to see it.
Marketing: launch checklist (marketing/launch-checklist.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** every PLAN step and all 11 marketing assets are done. Next build needs a new market scan or a new PLAN step from Andy. Still open for Andy (from earlier logs): `NASS_API_KEY` secret, Resend test email, signup form go-live.

## 2026-11-12 — Marketing session (night shift, Cost Wire, asset 10)
**Build step:** none. Every PLAN step, including both "From market scan" items, is checked off. Tests: 182 pass (`pip install -r requirements.txt cffi pytest`, then `PYTHONPATH=src python3 -m pytest -q`).
**Made:** asset 10, `marketing/ad-test-plan.md`: a $0 free-channel baseline week, then a $20 Facebook/Instagram boost test (2 ads × $10, IA/IL/MN/WI farmers, no school/college/FFA targeting), honest measuring (static site has no analytics, so signups are counted in the Sheet), stop rules and win thresholds set ahead of time. Ad images use only real screenshots of the live brief. Meta's minimum daily budget not verified this run.
Marketing: $0-$20 ad test plan - Andy: reply SEND/POST in chat to have it sent
**Andy:** don't spend until the signup form is live; you make the Facebook Page and do the boost yourself.
**Next:** marketing asset 11 (launch checklist marketing piece). New build work needs a new market scan or PLAN step.

## 2026-11-11 — Market-scan step: 12-week price trend
**Built:** `src/costwire/trend.py` draws a small inline SVG line per fertilizer (anhydrous, urea, UAN, DAP, MAP, potash; each state) from every saved price in `data/fertilizer.csv` over the last 12 weeks. No new data source. Same item, state, unit and USDA AMS report only; needs 2+ saved dates, otherwise it is left out. Each chart has one plain sentence under it (first, newest, low, high, each with its date). That sentence is also in the Markdown brief, and the accuracy check now re-checks every trend line against the data. 10 new tests (182 total, all pass). Checked at phone width (375px): no sideways scroll.
**Try it:** `PYTHONPATH=src python -m pytest -q tests/test_trend.py`; `python -m costwire.brief` then open the HTML.
**Andy:** nothing. The section is hidden until the weekly job has saved 2+ report dates (right now each fertilizer has only Oct 30, 2026), so it should first show up after the next new USDA report is pulled.
Marketing: referral offer (forward-to-a-neighbor) (marketing/referral-offer.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** every PLAN step is checked off. Marketing asset 10 ($0-$20 ad test plan).

## 2026-11-11 — QA (the-cost-wire)
**Checked:** 170 tests pass (needs `pip install -r requirements.txt cffi`); built changes → brief → accuracy check → site in a scratch copy (passes); all 4 site pages at 375px: no sideways scroll, disclaimer on each, no broken local links, no page errors. Tried the new bushels-of-corn line with sample NASS rows: renders and passes the accuracy check. (Iowa shows only anhydrous because the Iowa AMS report has no urea or UAN 28% row. The parser is correct.)
**Fixed:** a 0 in `data/corn_price.csv` crashed the whole brief (divide by zero), and a "nan" printed "nan bushels of corn per ton" in the brief. Now `affordability.py` skips any corn price that isn't a real number above zero (uses an older good month if there is one, otherwise leaves the line out). The accuracy check still flags the bad row. 2 new tests (172 total, all pass).
**Verify:** `PYTHONPATH=src python3 -m pytest -q tests/test_affordability.py`.

## 2026-11-11 — Market-scan step: bushels of corn to buy 1 ton (night shift)
**Built:** the affordability line. `src/costwire/corn_price.py` pulls the USDA NASS monthly corn price received for Iowa and Illinois (Quick Stats, key from `NASS_API_KEY`, skips cleanly without it) into `data/corn_price.csv`. `src/costwire/affordability.py` divides the AMS anhydrous, urea and UAN 28% price by that state's newest NASS corn month (no later than the fertilizer date, at most 3 months older), and does the same for 1 year ago (year-ago AMS price ÷ same month a year earlier). The brief gets a "Bushels of corn to buy 1 ton" section, NASS links in Sources and NASS in the credit line. Missing either number = the line (or the year-ago part) is left out. The accuracy check now also re-checks every bushels line and the NASS links. The weekly job runs the corn pull after cash rents; a failure never stops the brief. 13 new tests (170 total, all pass).
**Try it:** `PYTHONPATH=src python -m pytest -q`; with a key: `NASS_API_KEY=... PYTHONPATH=src python -m costwire.corn_price` then `python -m costwire.brief`.
**Andy:** the section stays hidden until `NASS_API_KEY` is set as a repo secret (same key as cash rent; still not set as far as this log shows). The year-ago part also needs ~1 year of saved AMS prices, so it will show "n/a"-style omission for now. Not verified against a live NASS reply (no key in the sandbox): first real run, glance at the section.
Marketing: Commodity Wire cross-promo offer (marketing/cross-promo-commodity-wire.md) - Andy: reply SEND/POST in chat to have it sent
**Next:** market-scan step 2: 12-week price trend SVG per fertilizer on the brief page. Marketing asset 9 (referral offer).

## 2026-11-10 — Marketing session (Cost Wire, asset 7)
**Build step:** none. All PLAN steps are done and there is no "From market scan" section.
**Made:** asset 7, `marketing/seo-fertilizer-vs-last-year.md`: SEO article on Iowa/Illinois fertilizer. Uses only Oct 30, 2026 USDA prices (from the Nov 9 brief, each sourced). No year-ago numbers exist in our data, so it has a marked spot for a year-ago table and a how-to for finding last year's report. No up/down claims.
Marketing: SEO fertilizer vs last year article - Andy: reply SEND/POST in chat to have it sent
**Andy:** confirm the USDA Market News click path; year-ago rows must come from the archived 2025 reports.
**Next:** asset 8 (cross-promo offer for the Commodity Wire list).

## 2026-11-10 — Marketing session (night shift, Cost Wire)
**Build step:** none. All PLAN steps are done and there is no "From market scan" section.
**Made:** asset 6, `marketing/seo-cash-rent-article.md`: SEO article on finding NASS cash rent by county. No dollar figures, because the cash rent page has no data loaded yet (never guess a number). It has a marked spot for a sourced table.
Marketing: SEO cash rent article - Andy: reply SEND/POST in chat to have it sent
**Andy:** set `NASS_API_KEY` so the table can be filled; confirm the Quick Stats click path.
**Next:** asset 7 (SEO article on Iowa/Illinois fertilizer vs last year).

## 2026-11-09 — Marketing session (Cost Wire, asset 5)
**Build step:** none. All PLAN steps are done and there is no "From market scan" section.
**Made:** `marketing/video-script.md`: 30-second script using only Nov 8 brief numbers (Iowa/Illinois anhydrous, EIA diesel), each sourced. No week-over-week change exists yet, so Version A shows price + source only; Version B (for the 2-week change) is ready once the Nov 22 brief has one.
Marketing: short-video script - Andy: reply SEND/POST in chat to have it sent
**Andy:** record in your own voice; swap in the newest brief's numbers if later.
**Next:** asset 6 (SEO article on cash rent by county).

## 2026-11-09 — Marketing session (night shift, Cost Wire)
**Build step:** none. All PLAN steps are done and there is no "From market scan" section.
**Made:** asset 4, `marketing/reddit-post.md`: value-first r/farming post using only Nov 8 brief numbers (USDA/EIA, each sourced), with disclosure line and reply prep. Reddit was unreachable from the sandbox, so r/farming's self-promo rules are NOT verified; the file has a check-before-posting list.
Marketing: Reddit r/farming post - Andy: reply SEND/POST in chat to have it sent
**Andy:** read r/farming's rules before posting.
**Next:** asset 5 (short-video script).

## 2026-11-08 — QA (the-cost-wire)
**Checked:** 156 tests pass; accuracy check passes; all 5 site pages at 375px (no sideways scroll, disclaimer on each, no broken local links); no advice wording; no duplicate rows in `data/fertilizer.csv`.
**Fixed:** brief table sorted regions by code, so Wisconsin feed landed after the Midwest (PADD 2) fuel rows. Now states first (IA, IL, MN, WI), regional averages last. Added 1 test (157 total). Rebuilt the Nov 8 brief and site; accuracy check still passes.
**Verify:** `PYTHONPATH=src python3 -m pytest` (needs `pip install pytest requests pdfplumber pyyaml cffi`).

## 2026-11-08 — LIVE (Andy + Claude in chat)
**Live:** https://aatten01-netizen.github.io/the-cost-wire/ . Andy made the repo public (fixes the Actions billing block; free Actions + Pages) and set Pages to GitHub Actions; Claude added `PAGES_ENABLED=true`, ran "Fetch sample reports" (success) and "Weekly brief" #1 (success: build + deploy). First brief shows Iowa/Illinois fertilizer + diesel + propane, DDGS for IA/IL/MN/WI, and EIA Midwest diesel/propane, all sourced and dated.
**Still open for Andy:** cash rent (needs `NASS_API_KEY` secret if not added yet), email test (Resend), signup form. Step 10b (feed line) can run now that sample reports were fetched.

## 2026-11-08 — Marketing session (Cost Wire, asset 3)
**Build step:** none. All PLAN steps are done.
**Made:** `marketing/agtalk-post.md`: value-first AgTalk post using only numbers from the Nov 2 brief, each with its USDA source link. I could not open AgTalk, so its self-promo rules are NOT verified; the file has a "check before posting" list.
Marketing: AgTalk post - Andy: reply SEND/POST in chat to have it sent
**Andy:** same launch-checklist items (site must be live for [LINK]); read AgTalk's rules before posting.
**Next:** asset 4 (Reddit r/farming post).

## 2026-11-08 — Marketing session (night shift, Cost Wire)
**Build step:** none. All PLAN steps are done and there is no "From market scan" section yet.
**Made:** asset 2, `marketing/outreach-messages.md`: 5 drafts (Brownfield, Farm Week, RFD-TV, Wisconsin State Farmer, Iowa Farmer Today). No FFA/schools. Sandbox couldn't open the sites, so Andy must confirm each contact page; no addresses guessed.
Marketing: outreach messages - Andy: reply SEND/POST in chat to have it sent
**Andy:** same launch-checklist items (site must be live for [LINK]).
**Next:** asset 3 (AgTalk post).

## 2026-11-07 — QA (the-cost-wire)
**Checked:** full test suite (153 passed; sandbox needed `pip install cffi` for pdfplumber, not a repo bug), all 4 site pages at phone width (no sideways scroll, viewport tag + disclaimer on each), advice-wording search (none found).
**Fixed/added:** removed an unused variable in `nass_land.main()`; added 3 tests (exit codes, API key never printed in errors). Now 156 tests.
**Verify:** `python -m pytest`

## 2026-11-07 — Marketing session (Cost Wire)
**What I did:** All PLAN steps were already done, so no build step. Created `marketing/MARKETING-PLAN.md` (buyer, communities, competitors, offer, 11-asset checklist) and asset 1: `marketing/landing-page-copy.md`.
**Note:** Competitor prices are NOT verified (not found online); the plan says not to quote them until checked.
Marketing: landing page copy - Andy: reply SEND/POST in chat to have it sent
**Andy:** same launch-checklist items; please check DTN/farmdoc pricing pages so we can fill competitor prices.
**Next:** asset 2 (outreach messages).

## 2026-11-07 — Step 10b: Check the feed parser against the real PDF (night shift)
**What I built**
- Ran the feed parser on the real `tests/samples/ams_3618.pdf` (report for 10/26-10/30/2026, released Nov 2). It read the real layout correctly with no changes: dried distillers grains 10% = IL $195.00, IA $170.65, MN $175.00, WI $174.00 per ton (not the wet table, not the $/bu column).
- Added a real-PDF test (`tests/test_feed.py`). 153 tests pass.
- Loaded the 4 real prices into `data/fertilizer.csv` (dated 2026-11-02, the report's release date) and rebuilt the Nov 2 brief and site. The feed row now shows in the brief; accuracy check passes.

**How to try it**
`python -m pytest`, then `PYTHONPATH=src python -m costwire.launch_check` (feed line should now be ready).

**What Andy needs to do**
Same open items: GitHub billing, `EIA_API_KEY` and `NASS_API_KEY` secrets, Resend test settings, signup sheet. See `docs/launch-checklist.md`.

**Next:** All PLAN steps are done. Remaining work is Andy's keys; there is no "From market scan" section yet.

## 2026-11-06 — Step 14: Polish + launch checklist
**What I built**
- `src/costwire/launch_check.py`: prints a ready / not-ready list for launch (Iowa + Illinois prices, EIA fuel, feed line, cash rent data, a brief, accuracy check, website pages, test-email settings, signup form live). Each missing item says what to do. `--strict` exits 1 if anything is missing.
- `docs/launch-checklist.md`: the numbered list of everything only you can do, with links, in order.
- README mentions both. 4 new tests (`tests/test_launch_check.py`). 152 pass.

**Right now the check says 5 of 10 ready.** Missing: EIA fuel (no key), feed line (no PDF, Step 10b), cash rent data (no NASS key), test-email settings, signup live.

**How to try it**
`PYTHONPATH=src python -m costwire.launch_check`

**What Andy needs to do**
Follow `docs/launch-checklist.md`. The top three: (1) fix GitHub Actions billing https://github.com/settings/billing (2) add secrets `EIA_API_KEY` and `NASS_API_KEY` https://github.com/aatten01-netizen/the-cost-wire/settings/secrets/actions (3) upload `tests/samples/ams_3618.pdf` https://github.com/aatten01-netizen/the-cost-wire/upload/main/tests/samples

**Next:** Step 10b once the PDF is uploaded. All other steps are done.

## 2026-11-06 — QA (Cost Wire)
**Checked:** full test suite (147 pass; the 6 "real PDF" failures in the old log were a broken system `cryptography`/`cffi` in the sandbox, fixed with `pip install cffi cryptography`, not a code bug), accuracy check passes, site rebuilt, all 4 pages checked at phone width (375px, no sideways scroll, disclaimer present).
**Fixed:** the committed `site/` was out of date: no `cash-rent.html` page and no "Cash rent" nav link on the other pages. Rebuilt it and added a test that every page links to it.
**Verify:** `PYTHONPATH=src python -m costwire.site` should leave `git status` clean; `python -m pytest`.
**Andy:** nothing new. Still open: Step 10b PDF, NASS key (cash rent page says "not loaded yet").

## 2026-11-06 — Step 13: Accuracy check script (night shift)
**What I built**
- `src/costwire/accuracy.py`: checks the saved prices (item, unit, real price above zero, real date not in the future, source name and https source link) and then checks the newest brief row by row against the data: price, date, 2-week and 1-year change and source link must match exactly. It also fails if a row is missing, invented or duplicated, if an earlier price used for a change has no source or date, or if the Sources section or disclaimer is missing. Problems print in plain English and it exits 1.
- `weekly.py`: the check now runs after the brief and before the site build, so a bad number stops the build and nothing is published.
- 11 new tests (`tests/test_accuracy.py`, plus one in `test_weekly.py`). 141 pass; the same 6 real-PDF tests fail in this sandbox only (PDF library problem, see Step 9). The check passes on the current real brief.

**How to try it**
`python -m costwire.accuracy` (checks the newest brief), or `--brief briefs/2026-11-02.md`.

**What Andy needs to do**
1. Step 10b still needs `tests/samples/ams_3618.pdf`: https://github.com/aatten01-netizen/the-cost-wire/upload/main/tests/samples
2. Still open: GitHub billing, EIA/NASS/Resend keys, Pages decision, signup sheet (Step 12).

**Next:** Step 14 (polish + launch checklist), or 10b once the PDF is uploaded.

## 2026-11-05 — Step 12: Signup form wired to a free Google Sheet (stays OFF until you say go)
**What I built**
- `site.py`: the signup box is still the "coming soon" placeholder. It turns into a real email form ONLY when both build settings are present: `SIGNUP_FORM_URL` (an https link) and `SIGNUP_LIVE=yes`. Missing either one, or a non-https link, keeps the placeholder. The live form has a hidden bot-trap field and stores only an email.
- `docs/signup-google-sheet.md`: copy-paste Google Apps Script that saves signups to a Google Sheet (free, no new service).
- Weekly workflow passes the two settings as repo Variables; `.env.example` updated.
- 6 new tests in `tests/test_signup.py`. 130 pass; the same 6 old real-PDF tests fail in this sandbox only (PDF library crash, see Step 9).

**Not verified live:** no Google Sheet exists, so the form post has not been tried for real.

**How to try it**
`SIGNUP_FORM_URL=https://example.com/x SIGNUP_LIVE=yes python -m costwire.site`, open `site/index.html`.

**What Andy needs to do**
1. Follow `docs/signup-google-sheet.md` (about 5 minutes) and add the repo variable `SIGNUP_FORM_URL`: https://github.com/aatten01-netizen/the-cost-wire/settings/variables/actions
2. Test it with one of your own emails, then add variable `SIGNUP_LIVE` = `yes` when you approve.
3. Step 10b still needs `tests/samples/ams_3618.pdf`: https://github.com/aatten01-netizen/the-cost-wire/upload/main/tests/samples
4. Still open: GitHub billing, EIA/NASS/Resend keys, Pages decision.

**Next:** Step 10b if the PDF is uploaded; otherwise Step 13 (accuracy check script).

## 2026-11-05 — Step 11: Test email via Resend (night shift)
**What I built**
- `src/costwire/email_brief.py`: sends the newest brief (HTML plus Markdown as plain text) through Resend to ONE test address, subject starts "[TEST]". Key only from `RESEND_API_KEY`, address from `BRIEF_TEST_EMAIL` (or `--to`). No key or address = skips and sends nothing. More than one address is refused. There is no subscriber sending anywhere in the code.
- `--dry-run` shows what would be sent without sending. `.env.example` updated.
- 8 new tests with a fake sender (Resend never called). 124 pass; the same 6 old real-PDF tests fail in this sandbox only (PDF library crypto crash, noted in Step 9), not caused by this step.

**Not verified live:** no Resend key here, so the real send is untested. Sender is Resend's shared `onboarding@resend.dev`, which only delivers to your own Resend account email until you verify a domain.

**How to try it**
`python -m costwire.email_brief --to you@example.com --dry-run`, then with the key: `RESEND_API_KEY=... BRIEF_TEST_EMAIL=you@x.com python -m costwire.email_brief`

**What Andy needs to do**
1. Add a Resend API key as env var (you already use Resend) and pick your test address.
2. Step 10b still needs `tests/samples/ams_3618.pdf` (my sandbox can't reach usda.gov): https://github.com/aatten01-netizen/the-cost-wire/upload/main/tests/samples
3. Still open: GitHub billing, EIA/NASS secrets, Pages decision.

**Next:** Step 10b if the PDF is uploaded; otherwise Step 12 (signup form wired to a free list, Andy approves before live).

## 2026-11-04 — Step 10a: Feed line (DDGS)
**What I built**
- `src/costwire/feed.py`: reads the USDA AMS **National Weekly Grain Co-Products Report** (https://www.ams.usda.gov/mnreports/ams_3618.pdf, report page https://mymarketnews.ams.usda.gov/viewReport/3618) and keeps the **dried distillers grains (10% moisture), $/ton** price for Iowa, Illinois, Minnesota and Wisconsin. Saved to `data/fertilizer.csv` as item `ddgs` with the report date and link, so the change calculator and brief pick it up like any other item. Wet distillers grains and the report's own $/bushel columns are ignored. A state with no price is left out, never guessed.
- The weekly pull now runs the feed puller too (if it fails, the rest still runs). The brief shows it as "Dried distillers grains (10%)" with Minnesota/Wisconsin names; credit stays "USDA AMS".
- Small fix: saving rows now treats the state as part of "is this row already saved?". Before, four states from one report on the same date would have been squashed into one row.
- The "Fetch sample reports" Action now also downloads `ams_3618.pdf`.
- 13 new tests (120 total, all pass).

**Why only 10a (split the step):** my sandbox can't reach USDA, so I couldn't test against the real PDF. I built the parser from the layout of the Oct 26, 2026 report (seen through a web reader) and tested with made-up numbers. No feed prices are in the data yet. Step 10b checks it against the real PDF and loads real prices.

**How to try it**
`python -m pytest`. Then `python -m costwire.feed` (on a computer that can reach usda.gov) or `python -m costwire.feed --pdf ams_3618.pdf`, then `python -m costwire.brief` and look for the distillers grains rows.

**What Andy needs to do**
1. For Step 10b, either run Actions > "Fetch sample reports" > Run workflow (once billing is fixed): https://github.com/aatten01-netizen/the-cost-wire/actions , or download https://www.ams.usda.gov/mnreports/ams_3618.pdf and upload it to `tests/samples/ams_3618.pdf`: https://github.com/aatten01-netizen/the-cost-wire/upload/main/tests/samples
2. Still open: GitHub billing block, `EIA_API_KEY` and `NASS_API_KEY` secrets, public-repo/Pages decision (see Steps 8 and 9).

**Next:** Step 10b — check the feed parser against the real Grain Co-Products PDF (needs the PDF above). If it isn't there yet, Step 11 (email via Resend to a test address) can go ahead, since it doesn't depend on 10b.

## 2026-11-04 — Step 9: NASS cash rents + land values
**What I built**
- `src/costwire/nass_land.py`: pulls yearly USDA NASS numbers for WI, IA, IL, MN into `data/land.csv`: cash rent (non-irrigated cropland, pasture; state and county) and land value (cropland, farm real estate; state). County numbers NASS withheld "(D)" are left out, never filled in. Key comes only from `NASS_API_KEY`; with no key it skips cleanly. The key is never saved or printed; each row's source link is the exact query without the key.
- `src/costwire/rentpage.py` + `site.py`: new page `site/cash-rent.html` ("Cash rent" in the nav): state table with change vs the year before (only when both years exist), county tables, source links, USDA NASS credit, "data, not advice".
- The weekly job now also runs the NASS pull (a failure there never stops the brief) and passes the `NASS_API_KEY` secret.
- 13 new tests (all pass). 6 older tests that read the real PDFs fail in THIS sandbox only: the PDF library crashes on a broken system crypto package (not caused by this step; they passed in earlier runs). Please check the Actions run is green once billing is fixed.

**Not verified against the live NASS API**: my sandbox can't reach it and there is no key yet. The query names (`short_desc`, `agg_level_desc`, etc.) follow NASS's published Quick Stats format, but the first real run could show a mismatch. The page will say "not loaded yet" rather than show anything wrong.

**How to try it**
`NASS_API_KEY=yourkey python -m costwire.nass_land`, then `python -m costwire.site` and open `site/cash-rent.html`.

**What Andy needs to do**
1. Get the free NASS key: https://quickstats.nass.usda.gov/api and add it as GitHub secret `NASS_API_KEY`: https://github.com/aatten01-netizen/the-cost-wire/settings/secrets/actions
2. Still open: `EIA_API_KEY` secret, GitHub billing block, and the public-repo/Pages decision (see Step 8 entry).

**Next:** Step 10 — feed line (USDA AMS distillers grains / feedstuffs weekly report).

## 2026-11-03 — Step 8: Weekly GitHub Actions job + GitHub Pages
**What I built**
- `src/costwire/weekly.py`: one command that does the whole week: pull prices, work out changes, write the brief, build the site. If every price pull fails (USDA site down), it still rebuilds from the real prices already saved; it never makes numbers up. If there are no saved prices at all, it stops with an error.
- `.github/workflows/weekly.yml` ("Weekly brief"): every Monday at 6 AM Central it installs the code, runs all the tests, runs the weekly build (EIA key from the `EIA_API_KEY` secret), commits any new data/brief/site files, then publishes `site/` to GitHub Pages. You can also start it by hand from the Actions tab.
- 6 AM Central all year: GitHub's timer only knows UTC, so it fires at 11:00 and 12:00 UTC on Mondays and a small check lets through only the one that's 6 AM or later in Chicago (works for both CDT and CST).
- The publish step waits for you: it skips cleanly until a repo variable `PAGES_ENABLED` is set to `true`.
- Tested end to end here (my sandbox can't reach USDA, so it correctly fell back to the saved Oct 30 prices). 12 new tests (97 total, all pass), including checks on the workflow file itself. Added `pyyaml` to requirements (tests only).

**How to try it**
`python -m pytest`. Then `python -m costwire.weekly` and open `site/index.html`. On GitHub (once billing is fixed): Actions > Weekly brief > Run workflow.

**What Andy needs to do**
1. Fix the GitHub billing block (already noted; nothing on Actions runs until it's sorted): https://github.com/settings/billing
2. NEW, a decision: GitHub Pages on a free account only works for **public** repos. This repo is private. Pick one: (a) make the repo public (Settings > General > Danger Zone > Change visibility: https://github.com/aatten01-netizen/the-cost-wire/settings). Nothing secret is in the repo (keys live only in GitHub secrets), but the code and data become visible to anyone. Or (b) keep it private and host the `site/` folder somewhere free later (I'd set that up as a separate step once you say so). Paid GitHub plans also allow private Pages, but I won't add anything paid without your OK.
3. If you pick (a): turn on Pages at https://github.com/aatten01-netizen/the-cost-wire/settings/pages > Source: **GitHub Actions**. Then add a repo variable at https://github.com/aatten01-netizen/the-cost-wire/settings/variables/actions > New repository variable: name `PAGES_ENABLED`, value `true`.
4. Still open: free EIA key as secret `EIA_API_KEY` (https://www.eia.gov/opendata/register.php, then https://github.com/aatten01-netizen/the-cost-wire/settings/secrets/actions). Without it the brief just leaves out EIA diesel/propane.

**Next:** Step 9 — NASS Quick Stats puller: cash rents + land values for WI, IA, IL, MN (key from `NASS_API_KEY`), cash rent page.

## 2026-11-03 — Step 7: Static site
**What I built**
- `src/costwire/site.py` turns the weekly briefs in `briefs/` into a small website in `site/`:
  - `site/index.html` is the latest brief, with a nav bar (Latest / Archive) and a signup box.
  - `site/archive.html` lists every brief, newest first.
  - `site/briefs/<date>.html` holds each brief with the nav bar.
  - `site/.nojekyll` so GitHub Pages serves the files as they are.
- The signup box is a placeholder: the field and button are switched off and it says "coming soon". Nothing is collected or sent (Step 12 wires it up, after you approve).
- The build wipes and rewrites `site/briefs/` each time, so deleted briefs don't linger. No briefs yet gives a simple "coming soon" home page.
- The site shows the Nov 2, 2026 brief already built. No new numbers: the pages reuse the brief HTML.
- 6 new tests (85 total, all pass). README has the new command.

**How to try it**
`python -m pytest`. Then `python -m costwire.site` and open `site/index.html` in your browser.

**What Andy needs to do**
Nothing new for this step. (Still open: the free EIA key as GitHub secret `EIA_API_KEY`, and the GitHub billing block that stops Actions; both matter for Step 8. Step 8 will also need GitHub Pages turned on: repo Settings > Pages > Source: GitHub Actions.)

**Next:** Step 8 — GitHub Actions: weekly Monday 6 AM CT job that pulls data, builds the brief and site, commits, and deploys to GitHub Pages.

## 2026-11-01 — Step 6: Brief writer
**What I built**
- `src/costwire/brief.py` writes the weekly brief from the saved prices, as Markdown and HTML (a plain template, no AI). Output: `briefs/<date>.md` and `briefs/<date>.html`.
- What's in it: a headline (the biggest % move vs 2 weeks ago; if there are none yet, vs a year ago; if there's no history at all, it says so plainly), a table (every price, change vs 2 weeks and 1 year, date, source link), one "what changed" line per item, the sources with dates, a credit line naming only the agencies whose numbers are in that brief (USDA AMS, EIA), and the disclaimer (data, not advice; dealer prices differ; we never say buy or sell).
- Every number comes straight from `data/fertilizer.csv` through the Step 5 change calculator. Missing changes show "n/a", never a guess.
- First real brief is in `briefs/2026-11-02.md` / `.html` (Iowa + Illinois prices from the Oct 30 reports). All changes are "n/a" for now because we only have one week of saved prices; they fill in on their own as weekly pulls add history.
- 16 new tests (79 total, all pass).

**How to try it**
`python -m pytest`. Then `python -m costwire.brief --date 2026-11-02` and open `briefs/2026-11-02.html` in your browser.

**What Andy needs to do**
Nothing new. (Still open from before: the free EIA key as a GitHub secret `EIA_API_KEY`, and the GitHub billing block that stops Actions; both matter for Step 8.)

**Next:** Step 7 — static site (`site/` with latest brief, archive list, signup form placeholder, build script).

## 2026-11-01 — Step 5: Change calculator
**What I built**
- `src/costwire/changes.py` works out, for every price in `data/fertilizer.csv`, how much it moved vs about 2 weeks ago and vs about 1 year ago, in dollars and percent. Results go to `data/changes.csv` (one row per item + region).
- It only compares a price with an earlier real saved price from the same report, same state, same item and same unit (Iowa anhydrous is never compared with Illinois anhydrous). The earlier price must be dated close to the target: within 4 days of "2 weeks ago", within 7 days of "1 year ago". If there isn't one, the change is left blank, never estimated. Each comparison keeps the earlier price's date and source link.
- Right now every change is blank: we've only saved one week of prices (Oct 30, 2026). The 2-week numbers fill in on their own once the weekly pulls build up history; the 1-year numbers need a year of history (or older report data loaded later).
- 11 new tests (63 total, all pass).
- README: added `export PYTHONPATH=src` to the setup steps (without it, `python -m costwire...` can't find the code) and the new command.

**How to try it**
`python -m pytest`. Then `python -m costwire.changes` and open `data/changes.csv`.

**What Andy needs to do**
Nothing new. (Still open from before: the free EIA key as a GitHub secret, and the GitHub billing block that stops Actions; both matter for Step 8.)

**Next:** Step 6 — brief writer (weekly brief as Markdown + HTML: headline = biggest move, table, one line per item, sources, disclaimer).

## 2026-10-31 — Step 4: EIA Midwest diesel + propane
**What I built**
- `src/costwire/eia_fuel.py` pulls two weekly Midwest (PADD 2) prices from the free EIA API:
  - On-highway diesel, retail $/gal (weekly): https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=EMD_EPD2D_PTE_R20_DPG&f=W
  - Residential propane, $/gal (weekly, Oct–Mar only): https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=W_EPLLPA_PRS_R20_DPG&f=W
- They go into `data/fertilizer.csv` with region `PADD2` and their own names (`onhwy_diesel`, `res_propane`), so they never get mixed up with USDA "farm diesel"/"propane" (on-highway diesel includes road taxes). Source credited as U.S. Energy Information Administration (EIA), with the public EIA page as the link.
- Key comes only from `EIA_API_KEY`. No key = prints a note and skips cleanly. The key is never saved or printed (even in error messages).
- Propane missing in summer is expected and noted, not guessed. Warns if EIA data is more than 2 weeks old. Running twice adds no duplicate rows.
- `python -m costwire.pull_fertilizer` now runs Iowa, Illinois and EIA together.
- 9 new tests with fake EIA replies (52 total, all pass).
- No EIA numbers are in the data file yet: my build sandbox can't reach api.eia.gov and there's no key here. They'll load the first time it runs with your key (your computer, or the Step 8 weekly job).

**How to try it**
`python -m pytest`. On your computer: `EIA_API_KEY=yourkey python -m costwire.eia_fuel`.

**What Andy needs to do** (same as noted in the last entry; needed before Step 8 can publish EIA prices)
1. Get a free EIA key: https://www.eia.gov/opendata/register.php (it's emailed to you).
2. Add it as a GitHub secret named `EIA_API_KEY`: https://github.com/aatten01-netizen/the-cost-wire/settings/secrets/actions > New repository secret. Never paste it into a file in the repo.

**Next:** Step 5 — change calculator (price vs 2 weeks ago and vs 1 year ago, $ and %).

## 2026-10-31 — Step 3b: Illinois parser checked on the real report
**What I built**
- Ran the Illinois parser on the real report you uploaded (`tests/samples/ams_3195.pdf`, week ending Oct 30, 2026). It read every row correctly with no code changes: the current Illinois report uses the newer USDA layout that Step 3a already handled.
- Added a test on the real PDF (checks all 8 prices, the date, region IL and the source link) and a test that "Biodiesel" is never read as farm diesel. 43 tests, all pass.
- Loaded the Illinois prices into `data/fertilizer.csv` (source: USDA AMS Illinois Production Cost Report, https://www.ams.usda.gov/mnreports/ams_3195.pdf): anhydrous $981.11/ton, DAP $932.14, UAN28 $467.86, UAN32 $540.00, MAP $948.00, red potash $517.73, urea $770.00, farm diesel $5.71/gal. This report has no propane row, so Illinois propane is left out.

**How to try it**
`python -m pytest`. `python -m costwire.illinois_cost --pdf tests/samples/ams_3195.pdf` (re-running adds no duplicate rows).

**What Andy needs to do**
Nothing new. Thanks for uploading the PDF. Step 4 will need a free EIA key (see below).

**Next:** Step 4 — EIA Midwest (PADD 2) diesel + propane. Needs a free key in `EIA_API_KEY` (sign up: https://www.eia.gov/opendata/register.php); it will be built to skip cleanly without one.

## 2026-10-30 — Step 3a: Illinois Production Cost Report puller
**What I built**
- `src/costwire/illinois_cost.py` reads the Illinois Production Cost Report (USDA AMS + Illinois Dept. of Ag, bi-weekly): https://www.ams.usda.gov/mnreports/ams_3195.pdf. It takes the "Average" price for anhydrous, urea, UAN28/32, DAP, MAP, potash, farm diesel and propane. "NA" = left out. An average outside its low–high range = skipped with a warning.
- I can't download the current Illinois PDF from my build sandbox (usda.gov is blocked here), so I don't know its exact layout yet. The parser reads both layouts I could confirm: the older Illinois table (2022) and the newer USDA layout that the current Iowa report uses.
- `data/fertilizer.csv` now has a `region` column (IA / IL) so Iowa and Illinois anhydrous don't get mixed up. Your existing Iowa rows were tagged IA.
- New `python -m costwire.pull_fertilizer` pulls Iowa and Illinois in one go. If one state's site is down, the other still runs.
- The "Fetch sample reports" Action now also grabs the Illinois PDF (still hand-run only).
- 13 new tests (41 total, all pass). No Illinois numbers were added to the data file yet: I won't publish numbers until the parser is checked on a real report.

**Split:** Step 3 is now 3a (done) and 3b (check against a real Illinois PDF).

**How to try it**
`python -m pytest`. On your computer: `python -m costwire.pull_fertilizer` (downloads both reports), or `python -m costwire.illinois_cost --pdf ams_3195.pdf` for a saved file.

**What Andy needs to do** (for Step 3b, same steps as the Iowa PDF)
1. Open https://www.ams.usda.gov/mnreports/ams_3195.pdf and save it.
2. Upload it on GitHub to `tests/samples/` named `ams_3195.pdf`: https://github.com/aatten01-netizen/the-cost-wire/tree/main/tests/samples > Add file > Upload files.

**Next:** Step 3b once the PDF is uploaded. Until then the bot can skip ahead to Step 4 (EIA diesel + propane), which doesn't depend on it. Step 4 needs a free EIA key (`EIA_API_KEY`, link in `.env.example`); it will be built to skip cleanly without one.

## 2026-10-30 — Step 2b: Iowa puller, PDF edition
**What I built**
- `src/costwire/iowa_cost.py` now reads the current Iowa Production Cost Report PDF (https://www.ams.usda.gov/mnreports/ams_2863.pdf) with pdfplumber (free). It takes the "Average" price on each row, the "week ending" date as the date, and the PDF link as the source. Missing prices ("NA") are left out. A row whose average isn't between its low and high is skipped with a warning (that would mean we read it wrong).
- `pull()` tries the old CSV first; if it's more than 3 weeks old or won't download, it uses the PDF. Same output file as before: `data/fertilizer.csv`.
- New: `python -m costwire.iowa_cost --pdf FILE` reads a report PDF you saved by hand.
- Loaded your uploaded report (week ending Oct 30, 2026) into `data/fertilizer.csv`: anhydrous $902.33/ton, UAN32 $510.00, MAP $976.00, red potash $499.80, farm diesel $5.65/gal, propane $1.69/gal. That week's report had no urea, UAN28 or DAP prices, so those are left out.
- 6 new tests (28 total, all pass), including the real PDF.

**How to try it**
`pip install -r requirements.txt` then `python -m pytest`. `python -m costwire.iowa_cost` downloads the latest report (works on your computer or GitHub; my build sandbox can't reach usda.gov).

**What Andy needs to do**
Nothing new. Thanks for uploading the PDF. (The GitHub billing block from the entry below still matters for Step 8's weekly auto-run.)

**Next:** Step 3 — add the Illinois Production Cost Report to the same puller.

## 2026-10-30 — Fix: "Fetch sample reports" Action failed
**What happened**
The Action never ran a single step. GitHub refused to start it: "recent account payments have failed or your spending limit needs to be increased." That is a GitHub account billing block, not a code bug. It hits every private repo on the account (market-sentry's GitHub jobs have been refused the same way since Oct 22). The live Commodity Wire 10:00 and 2:00 emails are NOT affected; they don't run on GitHub Actions.

**What I changed**
- `fetch-samples.yml` now runs by hand only, so it stops failing on every push.

**What Andy needs to do** (pick ONE)
1. Fastest: on your phone or computer, open https://www.ams.usda.gov/mnreports/ams_2863.pdf, save it, then upload it on GitHub to `tests/samples/` named `ams_2863.pdf` (repo page > tests/samples > Add file > Upload files). That unblocks Step 2b.
2. Or fix GitHub: go to https://github.com/settings/billing and check for a failed payment or Actions minutes used up. Then run the Action by hand from https://github.com/aatten01-netizen/the-cost-wire/actions.

**Note for the build bot:** until `tests/samples/ams_2863.pdf` exists, build Step 2b's PDF parser with pdfplumber and tests against a small text fixture shaped like the report table; don't check 2b off until it passes on the real PDF.

## 2026-10-29 — Step 2a: Iowa fertilizer + fuel puller (CSV edition)
**What I found**
USDA used to publish the Iowa Production Cost Report as a CSV on ESMIS, but that CSV stopped updating in April 2024. The current report (latest is dated Oct 16, 2026) is only a PDF. So I split Step 2 in PLAN.md: 2a = CSV parser (done today), 2b = PDF parser (next).

**What I built**
- `src/costwire/iowa_cost.py`: finds the newest Iowa CSV on ESMIS, reads anhydrous, urea, UAN 28%/32%, DAP, MAP, red potash, propane and farm diesel (the report's "Average" price), and saves them to `data/fertilizer.csv` with the report date and source link. If the report says "NA", that item is left out, never guessed. Running it twice doesn't duplicate rows. It prints a warning if the newest data is more than 3 weeks old.
- A real sample report (Apr 2, 2024) in `tests/samples/` and 10 new tests (22 total, all pass). No real network calls in tests.
- `.github/workflows/fetch-samples.yml`: a free GitHub Action that downloads the current report PDF into `tests/samples/ams_2863.pdf`. My build sandbox can't reach usda.gov, but GitHub can, so this gets us a real PDF to build Step 2b against. It should run on its own when this push lands.

**How to try it**
`python -m pytest` (22 pass). `python -m costwire.iowa_cost` downloads the latest CSV edition (will warn that it's old).

**What Andy needs to do**
Nothing required. If `tests/samples/ams_2863.pdf` doesn't show up in the repo, check the "Fetch sample reports" run in the repo's Actions tab: https://github.com/aatten01-netizen/the-cost-wire/actions

**Next:** Step 2b — parse the current Iowa report PDF.

## 2026-10-29 — Step 1: Project skeleton
**What I built**
- Folders: `src/costwire/` (code), `data/`, `site/`, `tests/`.
- `requirements.txt` (requests, pytest), `pyproject.toml` (test settings), `.gitignore` (keeps `.env` out of git), `.env.example` (lists the free keys later steps need).
- `src/costwire/records.py`: a `PriceRecord` — one price number. It refuses to exist without a source URL, source name and date, so a number with no source can never get into the brief ("never guess a number" rule, built in from day one).
- `src/costwire/paths.py`: one place that says where data and site files live.
- README now explains how to set up and run.

**How to try it**
`pip install -r requirements.txt` then `python -m pytest` — 12 tests pass.

**What Andy needs to do**
Nothing this week. Heads-up for later (free, no rush): an EIA API key (Step 4) and a NASS Quick Stats key (Step 9). Links are in `.env.example`.

**Next:** Step 2 — fertilizer + fuel puller from the USDA AMS Iowa Production Cost Report.

## 2026-10-29 — Setup
Created BRIEF.md, PLAN.md and CLAUDE.md. Next: Step 1 in PLAN.md.
