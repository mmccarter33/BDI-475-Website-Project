# College-town home sales report

## What the site answers

The report analyzes 35,442 completed home sales across 18 cities near 11 university campuses. Its ten questions compare city sale prices, price distributions, campus-area market times and property-tax shares, and interactive results by bedroom count, sale-price range, city, year, campus area, budget, and bedroom minimum. A map, filterable summary metrics, two-city comparison, and sortable sales table provide additional ways to explore the data.

## Live site

[Open the college-town home sales report](https://mmccarter33.github.io/BDI-475-Website-Project/)

## Data and methods

The page reads the version 1.0 CSV in `data/college_town_home_sales.csv` in the browser. Unless a question explicitly says it uses all rows, price-based results use sales from $10,000 to $5,000,000, inclusive. Days on market is `contract_date` minus `list_date`; rows without both dates are excluded from those calculations. Sale year and month come from `sale_date`. Repeated street addresses remain separate sales, keyed by `listing_id`. Medians are used unless a question requests a mean; prices are rounded to whole dollars and other displayed measures to one decimal place. Missing feature flags are treated as Unknown.

The report cites the dataset and the U.S. state-boundary map source in its methods section. The data description and its notes about missing dates, implausible prices, repeated addresses, and other unusual values are in [`docs/data_description_sheet.md`](docs/data_description_sheet.md).

## How it was built

Built with OpenAI Codex as the coding agent using plain HTML, CSS, and JavaScript. The page parses the CSV in the browser and draws its charts with HTML and SVG; no build step or charting library is required. GitHub Actions publishes the repository root to GitHub Pages.

## Citation

College-town home sales dataset, version 1.0 (2026). University of Illinois-Deloitte Foundation Center for Business Emerging Technologies. Data collected March 2026.
