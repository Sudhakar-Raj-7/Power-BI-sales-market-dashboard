# Sales and Market Performance Dashboard (Power BI)

An interactive Power BI dashboard that tracks sales, profit, customers and market trends for a retail company, built on a star-schema data model with DAX measures and a dedicated insights page.

> **Note:** the data in this project is synthetic (generated with Python for practice). It does not belong to any real company. Amounts are sample figures, shown in the report with Power BI's default currency symbol.

---

## Table of contents
1. [Project description](#1-project-description)
2. [Dashboard preview](#2-dashboard-preview)
3. [Headline numbers](#3-headline-numbers)
4. [Key insights](#4-key-insights)
5. [Dataset and data model](#5-dataset-and-data-model)
6. [Tools used and why](#6-tools-used-and-why)
7. [Dashboard pages](#7-dashboard-pages)
8. [Challenges and how I solved them](#8-challenges-and-how-i-solved-them)
9. [Summary and recommendations](#9-summary-and-recommendations)
10. [Limitations and future work](#10-limitations-and-future-work)
11. [Repository structure](#11-repository-structure)
12. [How to open the project](#12-how-to-open-the-project)
13. [About me](#13-about-me)

---

## 1. Project description

**Business problem.** A retail company sells five product categories across twelve cities in India. Management wants one place to answer questions such as:

- How much are we selling, and how much of it is profit?
- Which categories, products, cities and customer segments drive the results?
- Are we hitting our targets?
- How do we compare with the market and our competitors?

**Objective.** Build an end-to-end Power BI report, from raw tables to a finished dashboard, that answers those questions and ends with clear, data-backed insights.

**What the project covers**
- A multi-table dataset with 12,000 orders from January 2023 to October 2026
- A star-schema data model with six relationships
- More than 20 DAX measures (KPIs, time intelligence, share of total, targets and market share)
- Five report pages with page navigation and Year, Region and Category slicers
- A Key Insights page where each finding sits next to the table or chart that proves it

---

## 2. Dashboard preview

### Executive Summary
![Executive Summary](screenshots/01_executive_summary.png)

### Sales and Product Analysis
![Sales and Product Analysis](screenshots/02_sales_and_product_analysis.png)

### Customer and Region Analysis
![Customer and Region Analysis](screenshots/03_customer_and_region_analysis.png)

### Market Trends
![Market Trends](screenshots/04_market_trends.png)

### Key Insights
![Key Insights](screenshots/05_key_insights.png)

A PDF export of the full report is in [`exports/`](exports/Sales_Market_Performance_Dashboard.pdf).

---

## 3. Headline numbers

| Metric | Value |
|---|---|
| Total revenue | 449.5 M |
| Total profit | 80.7 M |
| Profit margin | 17.95% |
| Orders | 12,000 |
| Customers | 800 |
| Target achievement (all periods) | 99% |
| Top cities by revenue | Mumbai (63 M), Chennai (62 M), Bengaluru (55 M) |
| Top products by profit | Sofa, Standing Desk, Bed Frame, Laptop |

---

## 4. Key insights

**1. Electronics sells the most, but Furniture earns the most.**
Electronics brings in 37% of revenue but only 19% of profit, because its margin is 9% (laptops are under 7%). Furniture makes 31% of revenue and 41% of profit at a 24% margin.

**2. Heavy discounts remove the profit.**
Full-price orders earn a 23% margin. The margin drops to 13% at a 10% discount, 9% at 15% and 4% at 20%. Orders discounted by 15% or more are 13% of revenue but only about 5% of profit.

**3. The last quarter is the peak.**
In the full years 2023 to 2025, October to December produced about 33% of annual revenue, against 25% if sales were spread evenly.

**4. A few large corporate orders carry the business.**
Corporate customers place 24% of orders but generate 56% of revenue. Their average order is about 88,000, against about 22,000 for consumers.

---

## 5. Dataset and data model

The dataset was generated with Python (`scripts/generate_sample_data.py`). The random seed is fixed, so running the script reproduces the same files. Revenue, cost and discounts were set per product, and seasonality, yearly growth and larger corporate orders were built in so the analysis has patterns to find.

| Table | Rows | Role |
|---|---|---|
| Sales | 12,000 | Fact table: one row per order (quantity, price, cost, discount, revenue, profit, return flag) |
| Products | 25 | Dimension: product, category, unit price and cost |
| Customers | 800 | Dimension: name, segment, region, join date |
| Regions | 12 | Dimension: region, state, city |
| Calendar | 1,400 | Date dimension, marked as the date table |
| MarketTrends | 230 | Monthly industry size, our share, two competitors' shares, growth, sentiment index, by category |
| Targets | 230 | Monthly revenue target by category |

**Relationships (all one-to-many, single direction)**

```
Calendar[Date]        →  Sales[OrderDate]
Products[ProductID]   →  Sales[ProductID]
Customers[CustomerID] →  Sales[CustomerID]
Regions[RegionID]     →  Sales[RegionID]
Calendar[Date]        →  MarketTrends[Month]
Calendar[Date]        →  Targets[Month]
```

Column details are in [`docs/data_dictionary.md`](docs/data_dictionary.md).

---

## 6. Tools used and why

| Tool | Used for | Why I chose it |
|---|---|---|
| **Power BI Desktop** | Data model, measures, visuals and layout | Widely used in business analytics, free to download, and it combines modelling, DAX and interactive reporting in one tool |
| **DAX** | Measures: KPIs, year-over-year, share of total, target achievement, market share | Measures react to slicers and filters, so one formula works in every visual |
| **Microsoft Excel** | Data source (one workbook with one sheet per table) | Easy to inspect and edit, and it loads into Power BI as separate tables |
| **Power Query** | Promoting header rows on two tables | The data was already clean, so this was the only transformation needed |
| **Python (pandas, NumPy)** | Generating the synthetic dataset | Gave me control over patterns such as seasonality, discounts and segments, and avoided using real company data |
| **GitHub** | Hosting the project | Version control, and a public place to show the work |

I used a **star schema** (one fact table surrounded by dimensions) because it keeps filters predictable, avoids ambiguous relationships and is the standard recommendation for Power BI models.

DAX formulas are listed in [`docs/dax_measures.md`](docs/dax_measures.md).

---

## 7. Dashboard pages

| Page | Contents |
|---|---|
| **Executive Summary** | KPI cards (revenue, profit, margin, orders), revenue and profit trend, revenue by category, revenue by city, slicers |
| **Sales and Product Analysis** | Revenue vs margin scatter plot, top 10 products by profit, category treemap, profit waterfall, category-by-month matrix with colour scale |
| **Customer and Region Analysis** | Customer count, revenue per customer, revenue by segment, payment mode, return rate by ship mode, region and category chart, map |
| **Market Trends** | Our market share vs two competitors, target achievement gauge, revenue vs target by month, consumer sentiment |
| **Key Insights** | Four written findings, each placed beside its supporting table or chart |

All pages share the same page navigator, and the Year, Region and Category slicers.

---

## 8. Challenges and how I solved them

| # | Challenge | What I found | How I solved it |
|---|---|---|---|
| 1 | Column names showed as `Column1`, `Column2`… in two tables | Power BI did not treat the first row of the Regions and Customers sheets as headers | Used **Use First Row as Headers** in Power Query and applied the change. I then rechecked the relationships because the column names had changed |
| 2 | "Table already has a connection" and a relationship that stayed inactive | Power BI auto-detected relationships, and Regions was linked to both Customers and Sales, which created two filter paths | Deleted the extra link, kept one one-to-many relationship from each dimension to Sales, and used single-direction filtering |
| 3 | Map visual showed an error | Map visuals were switched off in the security settings | Enabled **Map and filled map visuals** under Options → Security, then restarted Power BI |
| 4 | Trend charts showed only 12 points instead of 46 months | The date axis was drilled down to the month level of a date hierarchy, so all years were merged | Used the `MonthYear` field directly on the axis instead of the hierarchy |
| 5 | Discount table showed one total row | `DiscountPct` was being summed, so there was nothing to split rows by | Set the field to **Don't summarize**, which gave one row per discount level, and sorted it |
| 6 | The Q4 chart did not match the insight text | The chart included 2026, which only runs to October, so November and December looked smaller | Filtered the chart to the full years 2023 to 2025. For growth, I compared January to October of each year, so 2026 is not compared with full years |
| 7 | Dashboard opened already filtered | Slicers had saved selections (a region and a category) from testing | Cleared every selection before saving |
| 8 | Visuals overlapped and pages looked uneven | Visuals were placed by hand at different sizes | Set one canvas size (1400 × 950) and typed exact positions and sizes in **Size and position**, using a 20 px margin and gap |
| 9 | Share of total returned 100% on every row | A plain division only sees the current row | Used `ALLSELECTED()` inside `CALCULATE` so the denominator respects slicers but ignores the row |
| 10 | Overwrote a project file during PDF export | The PDF was saved with a `.pbix` name in the same folder | Recovered the project from a backup copy. Since then, I keep exports in a separate folder and keep dated backups |

---

## 9. Summary and recommendations

The dashboard turns about 12,000 orders into a clear picture: the business earns an 18% margin overall, but that average hides large differences by category and discount level.

Based on the analysis, I would recommend that the company:

1. **Cap routine discounts at 10%.** Margins fall sharply above that level, and orders discounted 15% or more contribute very little profit.
2. **Push Furniture and review Electronics pricing.** Furniture earns more than twice the margin of Electronics, while Electronics carries the most revenue.
3. **Plan stock and campaigns around October to December,** which brings in about a third of annual revenue.
4. **Protect corporate accounts.** They generate more than half of revenue from a quarter of the orders.
5. **Look at the East region.** It has the lowest share of revenue, so it has the most room to grow.

Building the project taught me how to design a star schema, write measures that respond to filters, check numbers against the report, and present findings next to their evidence.

---

## 10. Limitations and future work

**Limitations**
- The data is synthetic, so the patterns reflect how it was generated and not a real business.
- The data stops in October 2026, so 2026 is a partial year.
- Our market share is about 0.7% against about 15% for each competitor. This comes from how the sample market data was built and is not a real finding.

**Possible next steps**
- Drill-through pages from city to product detail
- Field parameters to switch charts between revenue, profit and quantity
- A forecast on the revenue trend
- Row-level security by region
- Publishing to the Power BI Service with a scheduled refresh

---

## 11. Repository structure

```
├── README.md
├── report/
│   └── Sales_Market_Performance_Dashboard.pbix
├── data/
│   ├── PowerBI_Sales_Sample_Data.xlsx
│   └── csv/                      (the same seven tables as CSV)
├── exports/
│   └── Sales_Market_Performance_Dashboard.pdf
├── screenshots/                  (five report pages)
├── docs/
│   ├── dax_measures.md
│   └── data_dictionary.md
└── scripts/
    ├── generate_sample_data.py
    └── requirements.txt
```

---

## 12. How to open the project

1. Download or clone the repository.
2. Install [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free, Windows).
3. Open `report/Sales_Market_Performance_Dashboard.pbix`.
4. If Power BI asks for the data source, point it to `data/PowerBI_Sales_Sample_Data.xlsx`. Use **Home → Transform data → Data source settings** to change the file path.
5. To rebuild the data, run `pip install -r scripts/requirements.txt`, then `python scripts/generate_sample_data.py`.

---

## 13. About me

**Sudhakar Raj**
www.linkedin.com/in/sudhakar-raj-31a1b5324 · sudhakar280406@gmail.com · Chennai, India
