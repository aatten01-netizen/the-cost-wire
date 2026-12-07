# Turn on signup in 2 minutes (email to join)

No Google Sheet, no Apps Script. Readers tap **Email me to join**, their own email app opens with a short note ("Please add me to the free Monday brief. State: IA"), and they hit send. You get the email and add them to your list.

## Turn it on
1. Pick the inbox readers will write to. It is shown on the public site, so use a separate address (for example a new free Gmail just for The Cost Wire), not your personal one.
2. GitHub: https://github.com/aatten01-netizen/the-cost-wire/settings/variables/actions > **New repository variable**
   - `SIGNUP_EMAIL` = that address
   - `SIGNUP_LIVE` = `yes` (your go-ahead; skip if it's already there)
3. Run the weekly Action once by hand (Actions > Weekly brief > Run workflow), or wait for Monday. The home page then shows a green "Get this every Monday, free" bar at the top and the "Email me to join" button at the bottom.

To turn it off: delete `SIGNUP_LIVE` (the box goes back to "coming soon").

## Keep the list
- Make a sheet with two columns: `email`, `state`. Add one row per "Subscribe to The Cost Wire" email (state = IA, IL, MN, WI, or blank).
- Download it as CSV to a folder **outside** the repo. `python -m costwire.state_list signups.csv readers.csv` works on it as-is (same as the Google Sheet export).
- Someone asks to stop? Delete their row and add them to your unsubscribe list (docs/unsubscribe.md).

## Later
When you want the full form (also needed for the Pro and Team waitlist forms on the pricing and team pages), follow docs/signup-google-sheet.md and add `SIGNUP_FORM_URL`. The form takes over automatically; you can leave `SIGNUP_EMAIL` set.

Before you email any reader: set the unsubscribe link and mailing address (docs/unsubscribe.md). That's the law (CAN-SPAM).
