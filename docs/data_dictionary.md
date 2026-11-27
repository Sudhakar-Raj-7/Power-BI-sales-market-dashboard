# Data dictionary

All tables are in `data/PowerBI_Sales_Sample_Data.xlsx` (one sheet per table) and in `data/csv/`. The data is synthetic.

## Sales (fact table, 12,000 rows)
| Column | Description |
|---|---|
| OrderID | Unique order number |
| OrderDate | Date of the order (Jan 2023 to Oct 2026) |
| CustomerID | Links to Customers |
| ProductID | Links to Products |
| RegionID | Links to Regions |
| Quantity | Units ordered |
| UnitPrice | List price per unit |
| UnitCost | Cost per unit |
| DiscountPct | Discount applied (0, 5, 10, 15 or 20%) |
| ShipMode | Standard, Express or Same Day |
| PaymentMode | UPI, Credit Card, Debit Card, Net Banking or COD |
| Revenue | Quantity × UnitPrice × (1 − DiscountPct) |
| COGS | Quantity × UnitCost |
| Profit | Revenue − COGS |
| Returned | Yes or No |

## Products (25 rows)
| Column | Description |
|---|---|
| ProductID | Unique product code |
| ProductName | Product name |
| Category | Electronics, Furniture, Home Appliances, Fashion or Office Supplies |
| UnitPrice | List price |
| UnitCost | Cost |

## Customers (800 rows)
| Column | Description |
|---|---|
| CustomerID | Unique customer code |
| CustomerName | Customer name |
| Segment | Consumer, Corporate or Small Business |
| RegionID | Customer's region |
| JoinDate | Date the customer joined |

## Regions (12 rows)
| Column | Description |
|---|---|
| RegionID | Unique region code |
| Region | South, West, North or East |
| State | State |
| City | City |

## Calendar (1,400 rows)
| Column | Description |
|---|---|
| Date | Calendar date (Jan 2023 to Oct 2026) |
| Year, Quarter, MonthNum, Month, MonthYear, YearMonth | Date parts used for grouping and sorting |
| Weekday, IsWeekend | Day of week and weekend flag |

## MarketTrends (230 rows, monthly by category)
| Column | Description |
|---|---|
| Month | First day of the month |
| Category | Product category |
| IndustryMarketSize | Estimated total market revenue |
| OurRevenue | The company's revenue in that month and category |
| OurMarketSharePct | Our share of the market (%) |
| CompetitorA_SharePct, CompetitorB_SharePct | Competitor shares (%) |
| IndustryGrowthPct | Industry growth (%) |
| ConsumerSentimentIndex | Sentiment score (about 55 to 95) |

## Targets (230 rows, monthly by category)
| Column | Description |
|---|---|
| Month | First day of the month |
| Category | Product category |
| TargetRevenue | Revenue target |
