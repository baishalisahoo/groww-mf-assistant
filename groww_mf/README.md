# Groww Facts-Only MF Assistant
Independent NextLeap educational prototype, not affiliated with Groww. Scope: HDFC Large Cap, Flexi Cap and ELSS Tax Saver.

## Setup
Python 3.10+; run `pip install -r requirements.txt` then `streamlit run app.py`.

## Design
Curated official-source passages in corpus.csv; deterministic scheme/topic retrieval and extractive answer rendering. Optional LLM-assisted RAG mode: set OPENAI_API_KEY as an environment variable (or Streamlit secret) and optionally OPENAI_MODEL. llm.py sends only the retrieved public fact, never the user query, to the model. The model is instructed to reproduce the evidence verbatim; any deviation or API error falls back to the original fact. This conservative generation mode is not free-form synthesis. Without a key, the extractive baseline works. Live API execution has not been tested. No user query persistence is implemented; hosting infrastructure may process inputs. Regex privacy screening is best effort, not a guarantee. No transactions or performance comparisons.

## Sources
See sources.csv for unique official URLs and corpus.csv for evidence, dates and paraphrases. Reviewed via public search on 4 December 2026; not a live data feed. No third-party blogs. Current plan-specific TER and some scheme facts are missing; the app abstains rather than guessing. Refresh the corpus before production use.

## Disclaimer
Facts-only. No investment advice. Do not share personal identifiers. Mutual funds are subject to market risks.

## Deployment
Create a public GitHub repository, upload these files (not the ZIP itself), commit, then sign in at https://share.streamlit.io/ and create an app from the repository with app.py as the entry point. Copy the deployed URL and repository URL to NextLeap. No hosting has been performed here.

## Sample Q&A
See sample_qa.md for actual engine outputs and citations.

## Sample outputs
# Sample Q&A

## What is the ELSS lock-in period?
The statutory lock-in period is three years.

[Official source](https://www.hdfcfund.com/explore/mutual-funds/hdfc-elss-tax-saver-fund/regular)

Last updated from sources: Reviewed 2026-12-04; effective date not specified

## Minimum SIP for HDFC Flexi Cap Fund?
For online monthly SIP, the minimum is ₹100 with six instalments; daily SIP has a ₹20 minimum with 30 instalments.

[Official source](https://files.hdfcfund.com/s3fs-public/2026-10/SAI%20with%20updated%20Addendum%20dated%20September%2030%2C%202026_0.pdf?VersionId=lfGf17WvPBngQbX0cgJI7tzWW_z3AcG0#page=60)

Last updated from sources: SAI updated 2026-09-30

## Exit load for HDFC Large Cap Fund?
An exit load of 1% applies to units redeemed or switched out within one year of allotment.

[Official source](https://www.hdfcfund.com/explore/mutual-funds/hdfc-large-cap-fund/regular)

Last updated from sources: Reviewed 2026-12-04; effective date not specified

## ELSS benchmark?
The benchmark is Nifty 500 Total Returns Index.

[Official source](https://www.hdfcfund.com/explore/mutual-funds/hdfc-elss-tax-saver-fund/regular)

Last updated from sources: Reviewed 2026-12-04; effective date not specified

## Flexi Cap riskometer?
The scheme page labels its risk Very High.

[Official source](https://www.hdfcfund.com/explore/mutual-funds/hdfc-flexi-cap-fund/direct)

Last updated from sources: Reviewed 2026-12-04; effective date not specified

## How to download capital gains statement?
Open the official Request Statement page and select Capital Gains Statement. Complete any verification only on the official service.

[Official source](https://www.hdfcfund.com/services/additional-info/request-statement)

Last updated from sources: Reviewed 2026-12-04; effective date not specified

## What is expense ratio?
TER expresses total expenses charged to scheme investors relative to scheme assets under management.

[Official source](https://files.hdfcfund.com/s3fs-public/2026-03/1339-%20Addendum%20-%20Changes%20in%20Expense%20Ratio%20Limits%20%20-%20w.e.f%20April%201%2C%202026.pdf#page=1)

Last updated from sources: Effective 2026-04-01

## Should I buy ELSS?
I provide facts only, not investment recommendations or portfolio advice.

[Official source](https://www.amfiindia.com/investor)

Last updated from sources: Reviewed 2026-12-04; effective date not specified

## Compare returns of these funds
I cannot calculate, forecast or compare returns. See the official factsheets.

[Official source](https://www.hdfcfund.com/mutual-funds/factsheets)

Last updated from sources: Reviewed 2026-12-04; effective date not specified

## Large cap expense ratio?
I do not have a verified answer for that specific scheme and fact in this snapshot. Please check the official factsheet.

[Official source](https://www.hdfcfund.com/mutual-funds/factsheets)

Last updated from sources: Reviewed 2026-12-04; effective date not specified

## Source list
- Large Cap regular: https://www.hdfcfund.com/explore/mutual-funds/hdfc-large-cap-fund/regular
- Large Cap direct: https://www.hdfcfund.com/explore/mutual-funds/hdfc-large-cap-fund/direct
- Flexi Cap direct: https://www.hdfcfund.com/explore/mutual-funds/hdfc-flexi-cap-fund/direct
- ELSS regular: https://www.hdfcfund.com/explore/mutual-funds/hdfc-elss-tax-saver-fund/regular
- ELSS category: https://www.hdfcfund.com/explore/mutual-funds/tax-saver
- HDFC scheme directory: https://www.hdfcfund.com/explore
- HDFC SAI: https://files.hdfcfund.com/s3fs-public/2026-10/SAI%20with%20updated%20Addendum%20dated%20September%2030%2C%202026_0.pdf?VersionId=lfGf17WvPBngQbX0cgJI7tzWW_z3AcG0#page=60
- HDFC factsheets: https://www.hdfcfund.com/mutual-funds/factsheets
- HDFC statement request: https://www.hdfcfund.com/services/additional-info/request-statement
- HDFC account statement: https://www.hdfcfund.com/services/consolidated-account-statement
- SEBI riskometer: https://investor.sebi.gov.in/riskometer.html
- AMFI SIP: https://www.amfiindia.com/mutual-fund
- AMFI investor corner: https://www.amfiindia.com/investor
- SEBI mutual fund education: https://www.sebi.gov.in/sebi_data/commondocs/siep_h.html
- HDFC TER addendum: https://files.hdfcfund.com/s3fs-public/2026-03/1339-%20Addendum%20-%20Changes%20in%20Expense%20Ratio%20Limits%20%20-%20w.e.f%20April%201%2C%202026.pdf#page=1
- ELSS fund facts: https://files.hdfcfund.com/s3fs-public/Others/2026-10/Fund%20Facts%20-%20HDFC%20ELSS%20-%20Tax%20Saver%20Fund.pdf?VersionId=VTGpRMq3c30AZpD.dPdmmBIjJCmUTwFt#page=2
- HDFC tax savings listing: https://www.hdfcfund.com/explore/mutual-funds/tax-savings
