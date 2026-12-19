# BestDaam Catalog Automation

Cloud-ready catalog refresh for BestDaam.

The automation defaults to refreshing existing Amazon offers through the
official Creators API. Flipkart browser collection is opt-in and stays off
unless `FLIPKART_SOURCE_AUTHORIZED=true` is explicitly configured after the
source and collection method have been verified as permitted.

When Flipkart collection is off, the job skips database hydration, Playwright
scraping, catalog export, and EarnKaro link conversion; this avoids rewriting
existing Flipkart offer data or its check timestamps. Amazon offers are still
refreshed when valid credentials and eligible API access are available.

With Flipkart authorization enabled, the automation:

1. Restores existing price history from the live catalog.
2. Refreshes Flipkart category listings with Playwright.
3. Refreshes existing Amazon matches through the official Creators API when the
   account is eligible. A 403 eligibility response safely preserves old data.
4. Preserves existing affiliate links and generates new EarnKaro links for
   product entries and curated limited-time offers when a token is available.
5. Optionally syncs products and price history to Supabase.

Secrets are supplied through GitHub Actions and are never committed. No
authorization setting is enabled by this repository by default.
