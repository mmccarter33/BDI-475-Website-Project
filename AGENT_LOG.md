# Agent log

Add a dated entry each time you work with your AI coding agent, with the newest entry at the bottom. Each entry records what you asked the agent, what it produced, and what you checked or changed. Paste your key prompts in exactly as you typed them. Include at least one time the agent got something wrong, and how you caught it.

Copy this outline for each entry:

```markdown
## 2026-11-17: Created the first tables and charts to publish first versions of the website

- **Asked:** "Read AGENTS.md and docs/data_description_sheet.md first. Then show the mean sale price by each city on index.html and round to whole dollars."
- **Agent produced:** A table broken down by each city in the left most column with the state abbreviations in the middle column and the mean sales price in the right most column for each city. It also included a title with a small description at the top and a small note at the bottom of the page.
- **Checked or changed:** I checked this by reading through the changes in the index.html file, which showed no flaws or inconsistencies.

- **Asked:** "Pull the latest main, read AGENTS.md, and read docs/data_description_sheet.md first. Then show two side by side bar charts where the first one is the median sales price broken down by city and the second is the average days on market broken down by city on index.html. For these bar charts round the sales price to whole numbers and the days on market to two decimal places. Also order both from highest to lowest with labels that show the city, state and the value. Include a dashed line for the overall median of sales prices and the overall average for days on market."
- **Agent produced:** This created two horizontal bar charts side by side displaying the median sales by city, state on the left and the average days on market on the right. Both charts contained a vertical dashed red line marking the overall average for the respective metrics with titles, descriptions, and labels of the figures along with a short note at the bottom. It also created two new files, the first was a new data file with all of the metrics used broken down by each city to use for reference rather then recalculating the values. It also created a script to generate the bar charts rather then doing so directly in index.html.
- **Checked or changed:** I checked this by reviewing the data file in depth which was used as the foundation for the script and index.html file. I then scanned through the script and the index.html files to find any flaws or inconsistencies and make sure that no lines of code were removed that should not have been. After this I looked at the output html in depth to ensure that the output matched what I wanted and as a final check to find any mistakes or errors that I had overlooked while looking through the files.
```

## 2026-12-14: Added city sale price report for Q1 and Q2

- **Asked:** "Read AGENTS.md and docs/data_description_sheet.md first." The requested site work was to answer only Q1 (city medians under the $10,000–$5,000,000 inclusive price rule) and Q2 (each city's mean versus median using every row), with each answer and chart in its own section.
- **Agent produced:** Replaced the old two-chart page with Q1 and Q2 sections. The page computes city results from the original CSV, shows all 18 cities in both charts, rounds prices to whole dollars and the gap to one decimal, and explains the largest Q2 gap.
- **Checked or changed:** The previous page used a $1,000 lower cutoff and included a days-on-market question; that did not match the website rule or the requested two-question scope. Checked the CSV calculations directly: Davis, CA has the top Q1 median ($889,000); Athens, GA has the top Q2 mean premium (32.8%), with mean $491,377 and median $370,000. The Athens rows include a $81,510,000 sale, which explains much of its high mean.

## 2026-12-14: Added city rank comparison and annual campus medians

- **Asked:** "**Q3.** Rank the cities by mean sale price twice: once using all rows, and once using only sales with a sale_price from $10,000 to $5,000,000, inclusive. Which cities change rank, and by how many positions? Rank 1 is the highest mean. **Q4.** For each campus area, what was the percent change in median sale price from 2024 to 2025? Which campus area had the largest increase, and which campus areas had a decrease?"
- **Agent produced:** Added Q3 rank comparison and Q4 year-to-year median comparison to index.html. The charts show all city ranks and mean prices in both Q3 scopes, and each campus area's 2024 and 2025 median and percent change in Q4.
- **Checked or changed:** Computed both questions from the source CSV. Athens moves from 9th to 11th, Madison from 10th to 9th, and State College from 11th to 10th when using only valid prices. The largest campus-area increase is University of Illinois Urbana-Champaign (+7.6%); decreases are University of North Carolina at Chapel Hill (-4.6%) and University of California, Davis (-1.7%). The Q4 calculation uses valid prices and sale_date year.

## 2026-12-14: Added campus-area days-on-market and tax comparisons

- **Asked:** "**Q5.** For each campus area, what is the median days on market? Which campus area is the slowest (highest median), and which is the fastest (lowest median)? **Q6.** For each campus area, what is the total annual property tax as a percent of the total sale price? Add up tax_annual_amount and add up sale_price for the campus area, then divide the first sum by the second. Use rows with a valid price and a tax_annual_amount greater than 0 and less than 10% of the sale price. A few tax amounts are obvious errors (one is $1,000,000,000), and a single one would distort a sum. Which campus area has the highest tax burden, and which has the lowest?"
- **Agent produced:** Added Q5 median days-on-market bars for all 11 campuses and Q6 eligible annual tax-to-sale-price percentage bars for all 11 campuses. Q5 uses rows with both dates; Q6 applies the specified valid-price and tax filters before aggregating.
- **Checked or changed:** Computed values from the CSV. Georgia is slowest at 27.0 days. Illinois Urbana-Champaign, Michigan, Virginia, and Wisconsin-Madison tie for fastest at 7.0 days. Illinois Urbana-Champaign has the highest Q6 ratio (1.9%; $19,456,633 tax over $1,008,225,786 sale price), and Purdue the lowest (0.6%; $8,969,536 over $1,423,523,850). Confirmed the Q5 duration is contract_date minus list_date and that blanks are omitted.

## 2026-12-14: Added interactive bedroom and price-range comparisons

- **Asked:** "**Q7.** For a selected number of bedrooms (exactly that number), which city has the lowest median sale price? Show every city's median sale price and number of sales for that bedroom count. **Q8.** For a selected price range, which city has the shortest median days on market? Show every city's median days on market and the number of sales used."
- **Agent produced:** Added Q7's data-driven exact-bedroom selector and Q8's open-ended minimum and maximum price inputs. Each control updates its written answer and chart. Both questions keep every city visible; a city without qualifying sales shows no median and a zero count.
- **Checked or changed:** Read the project rules and data description before editing. Confirmed Q7 uses the inclusive valid-price rule and exact bedroom match. Q8 intersects the visitor's inclusive range with $10,000–$5,000,000, requires both dates, and counts only the rows used for each median. From the CSV, the default Q7 selection is 3 bedrooms (most common among valid-price sales), with Champaign's median at $215,000 over 1,106 sales. The default Q8 range has a five-way shortest-median tie at 7.0 days; all cities recalculate when either bound changes.

## 2026-12-14: Added interactive monthly sales and campus distance sections

- **Asked:** "**Q9.** For a selected city and year, how many sales were recorded in each month, January to December? Use all rows with a sale date. Identify the month with the most sales. **Q10.** For a selected campus area, maximum budget, and minimum number of bedrooms, what is the median distance to campus (miles_to_campus), and how many sales meet the conditions?"
- **Agent produced:** Added Q9 city/year selectors with a 12-month sales chart and dynamic peak-month answer. Added Q10 campus, unrestricted maximum-budget input, and minimum-bedroom input; its answer and campus-distance histogram update when settings change.
- **Checked or changed:** Q9 uses all dated rows without a price filter. Q10 applies the inclusive $10,000–$5,000,000 price scope and inclusive budget ceiling, even when the entered budget exceeds $5,000,000. CSV-derived defaults: Gainesville, FL in 2025 has 223 June sales; University of Florida with a $400,000 budget and at least 3 bedrooms has 2,949 matching sales and a 3.8-mile median distance.
