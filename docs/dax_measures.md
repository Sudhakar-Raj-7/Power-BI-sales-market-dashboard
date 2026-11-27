# DAX measures

All measures use these tables: `Sales`, `Products`, `Customers`, `Regions`, `Calendar`, `MarketTrends`, `Targets`.
A measure is recalculated for the current slicer and filter selection, so each formula below works in every visual. Names match the report; the measures are stored in the `Calendar` table.

## Core KPIs
```dax
Total Revenue = SUM(Sales[Revenue])
Total Profit = SUM(Sales[Profit])
Total COGS = SUM(Sales[COGS])
Total Orders = COUNTROWS(Sales)
Total Quantity = SUM(Sales[Quantity])
Profit Margin % = DIVIDE([Total Profit], [Total Revenue])
Average Order Value = DIVIDE([Total Revenue], [Total Orders])
```
`DIVIDE` returns blank instead of an error when the denominator is zero.

## Time intelligence
```dax
Last Year Revenue = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR(Calendar[Date]))
YoY Growth % = DIVIDE([Total Revenue] - [Last Year Revenue], [Last Year Revenue])
YTD Revenue = TOTALYTD([Total Revenue], Calendar[Date])
```
These need `Calendar` to be marked as the date table. 2023 shows blank for last-year values because the data starts in 2023.

## Targets
```dax
Target Revenue = SUM(Targets[TargetRevenue])
Target Achievement % = DIVIDE([Total Revenue], [Target Revenue])
```

## Market trends
```dax
Our Market Share % = DIVIDE(SUM(MarketTrends[OurRevenue]), SUM(MarketTrends[IndustryMarketSize]))
Competitor A Share % = AVERAGE(MarketTrends[CompetitorA_SharePct]) / 100
Competitor B Share % = AVERAGE(MarketTrends[CompetitorB_SharePct]) / 100
```

## Share of total
```dax
Revenue % of total = DIVIDE([Total Revenue], CALCULATE([Total Revenue], ALLSELECTED()))
Profit % of Total = DIVIDE([Total Profit], CALCULATE([Total Profit], ALLSELECTED()))
Orders % of Total = DIVIDE([Total Orders], CALCULATE([Total Orders], ALLSELECTED()))
```
`ALLSELECTED()` removes the filter from the current row or bar but keeps the slicer selection, so each share is measured against the visible total.

## Customers and returns
```dax
Total customers = DISTINCTCOUNT(Sales[CustomerID])
revenue per customer = DIVIDE([Total Revenue], [Total customers])
Return rate % = DIVIDE(CALCULATE(COUNTROWS(Sales), Sales[Returned] = "Yes"), [Total Orders])
```

## Ranking and status
```dax
Product Profit Rank = RANKX(ALLSELECTED(Products[ProductName]), [Total Profit])
margin status = IF([Profit Margin %] >= 0.2, "High", IF([Profit Margin %] >= 0.15, "Medium", "Low"))
```
