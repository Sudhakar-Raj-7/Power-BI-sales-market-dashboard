"""Generates the synthetic sales dataset used in the Power BI dashboard.
Run: python generate_sample_data.py   (needs pandas, numpy, openpyxl)
Output: PowerBI_Sales_Sample_Data.xlsx and a csv/ folder in the current directory.
The random seed is fixed, so the same data is produced each time.
"""
import pandas as pd, numpy as np, random
from datetime import date
np.random.seed(42); random.seed(42)

# Products
cats = {"Electronics":["Smartphone","Laptop","Tablet","Headphones","Smartwatch"],
        "Furniture":["Office Chair","Standing Desk","Bookshelf","Sofa","Bed Frame"],
        "Home Appliances":["Air Fryer","Microwave","Vacuum Cleaner","Mixer Grinder","Water Purifier"],
        "Fashion":["Sneakers","Jacket","Backpack","Sunglasses","Watch"],
        "Office Supplies":["Printer","Notebook Pack","Pen Set","Monitor Stand","Shredder"]}
base = {"Smartphone":(18000,0.14),"Laptop":(55000,0.12),"Tablet":(24000,0.15),"Headphones":(3500,0.30),"Smartwatch":(6000,0.25),
        "Office Chair":(9000,0.28),"Standing Desk":(22000,0.30),"Bookshelf":(7000,0.32),"Sofa":(35000,0.26),"Bed Frame":(18000,0.27),
        "Air Fryer":(6500,0.24),"Microwave":(9500,0.18),"Vacuum Cleaner":(12000,0.22),"Mixer Grinder":(4500,0.28),"Water Purifier":(13000,0.25),
        "Sneakers":(4200,0.40),"Jacket":(3800,0.42),"Backpack":(2200,0.45),"Sunglasses":(2800,0.50),"Watch":(7500,0.38),
        "Printer":(11000,0.16),"Notebook Pack":(450,0.35),"Pen Set":(350,0.40),"Monitor Stand":(1800,0.38),"Shredder":(8500,0.24)}
prod=[]; pid=1
for c,ps in cats.items():
    for p in ps:
        price,m=base[p]; prod.append([f"P{pid:03d}",p,c,price,round(price*(1-m),2)]); pid+=1
products=pd.DataFrame(prod,columns=["ProductID","ProductName","Category","UnitPrice","UnitCost"])

# Regions / stores
rg=[("South","Tamil Nadu","Chennai"),("South","Karnataka","Bengaluru"),("South","Telangana","Hyderabad"),("South","Kerala","Kochi"),
    ("West","Maharashtra","Mumbai"),("West","Maharashtra","Pune"),("West","Gujarat","Ahmedabad"),
    ("North","Delhi","New Delhi"),("North","Punjab","Chandigarh"),("North","Uttar Pradesh","Lucknow"),
    ("East","West Bengal","Kolkata"),("East","Odisha","Bhubaneswar")]
regions=pd.DataFrame([[f"R{i+1:02d}",*r] for i,r in enumerate(rg)],columns=["RegionID","Region","State","City"])
rw=np.array([14,13,11,6,16,8,7,12,4,4,7,3],float); rw/=rw.sum()

# Customers
seg=["Consumer","Corporate","Small Business"]
n=800; names_f=["Aarav","Priya","Karthik","Ananya","Rohit","Divya","Vikram","Sneha","Arjun","Meena","Suresh","Kavya","Imran","Neha","Rahul","Lakshmi"]
names_l=["Kumar","Sharma","Reddy","Iyer","Patel","Nair","Singh","Das","Gupta","Menon","Rao","Joshi"]
customers=pd.DataFrame({"CustomerID":[f"C{i:04d}" for i in range(1,n+1)],
  "CustomerName":[f"{random.choice(names_f)} {random.choice(names_l)}" for _ in range(n)],
  "Segment":np.random.choice(seg,n,p=[.55,.25,.20]),
  "RegionID":np.random.choice(regions.RegionID,n,p=rw)})
customers["JoinDate"]=pd.to_datetime("2022-01-01")+pd.to_timedelta(np.random.randint(0,1400,n),unit="D")
customers["JoinDate"]=customers["JoinDate"].dt.date

# Calendar
cal=pd.DataFrame({"Date":pd.date_range("2023-01-01","2026-10-31")})
cal["Year"]=cal.Date.dt.year; cal["Quarter"]="Q"+cal.Date.dt.quarter.astype(str)
cal["MonthNum"]=cal.Date.dt.month; cal["Month"]=cal.Date.dt.strftime("%b")
cal["MonthYear"]=cal.Date.dt.strftime("%b-%Y"); cal["YearMonth"]=cal.Date.dt.strftime("%Y-%m")
cal["Weekday"]=cal.Date.dt.strftime("%a"); cal["IsWeekend"]=cal.Date.dt.weekday>=5

# Sales fact
season={1:.85,2:.8,3:.9,4:.95,5:.95,6:.9,7:.95,8:1.0,9:1.05,10:1.35,11:1.4,12:1.2}  # Oct-Dec festive peak
N=12000
d=cal.Date.sample(N,replace=True,weights=[season[m]*(1+0.18*(y-2023)) for m,y in zip(cal.MonthNum,cal.Year)],random_state=1).sort_values().values
cust=customers.sample(N,replace=True,random_state=2).reset_index(drop=True)
pr=products.sample(N,replace=True,random_state=3).reset_index(drop=True)
qty=np.where(cust.Segment=="Corporate",np.random.randint(2,15,N),np.random.randint(1,4,N))
disc=np.random.choice([0,0.05,0.10,0.15,0.20],N,p=[.45,.2,.2,.1,.05])
ship=np.random.choice(["Standard","Express","Same Day"],N,p=[.6,.3,.1])
sales=pd.DataFrame({"OrderID":[f"ORD{100000+i}" for i in range(N)],"OrderDate":pd.to_datetime(d).date,
  "CustomerID":cust.CustomerID,"ProductID":pr.ProductID,"RegionID":cust.RegionID,
  "Quantity":qty,"UnitPrice":pr.UnitPrice,"UnitCost":pr.UnitCost,"DiscountPct":disc,"ShipMode":ship,
  "PaymentMode":np.random.choice(["UPI","Credit Card","Debit Card","Net Banking","COD"],N,p=[.38,.24,.15,.08,.15])})
sales["Revenue"]=(sales.Quantity*sales.UnitPrice*(1-sales.DiscountPct)).round(2)
sales["COGS"]=(sales.Quantity*sales.UnitCost).round(2)
sales["Profit"]=(sales.Revenue-sales.COGS).round(2)
sales["Returned"]=np.random.choice(["Yes","No"],N,p=[.04,.96])

# Market trends (monthly, by category)
rows=[]
for c in cats:
    mkt=np.random.uniform(180,420)*1e6; gr=np.random.uniform(.004,.012)
    for i,dt in enumerate(pd.date_range("2023-01-01","2026-10-01",freq="MS")):
        size=mkt*(1+gr)**i*season[dt.month]*np.random.uniform(.97,1.03)
        our=sales[(pd.to_datetime(sales.OrderDate).dt.to_period("M")==dt.to_period("M"))&(sales.ProductID.isin(products[products.Category==c].ProductID))].Revenue.sum()
        comp=lambda: np.random.uniform(.08,.22)
        rows.append([dt.date(),c,round(size,0),round(our,0),round(our/size*100,2),round(comp()*100,2),round(comp()*100,2),
                     round(np.random.uniform(-3,6)+i*0.05,2),round(np.random.uniform(55,95),1)])
market=pd.DataFrame(rows,columns=["Month","Category","IndustryMarketSize","OurRevenue","OurMarketSharePct","CompetitorA_SharePct","CompetitorB_SharePct","IndustryGrowthPct","ConsumerSentimentIndex"])

# Targets
tg=sales.assign(Y=pd.to_datetime(sales.OrderDate).dt.year,M=pd.to_datetime(sales.OrderDate).dt.month).merge(products[["ProductID","Category"]],on="ProductID")
t=tg.groupby(["Y","M","Category"]).Revenue.sum().reset_index()
t["TargetRevenue"]=(t.Revenue*np.random.uniform(.9,1.12,len(t))).round(0)
t["Month"]=[date(y,m,1) for y,m in zip(t.Y,t.M)]
targets=t[["Month","Category","TargetRevenue"]]

sheets={"Sales":sales,"Products":products,"Customers":customers,"Regions":regions,"Calendar":cal,"MarketTrends":market,"Targets":targets}
with pd.ExcelWriter("PowerBI_Sales_Sample_Data.xlsx",engine="openpyxl",datetime_format="yyyy-mm-dd",date_format="yyyy-mm-dd") as w:
    for k,v in sheets.items():
        v.to_excel(w,sheet_name=k,index=False)
        ws=w.sheets[k]; ws.freeze_panes="A2"
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width=max(12,len(str(col[0].value))+4)
import os
os.makedirs("csv",exist_ok=True)
for k,v in sheets.items(): v.to_csv(f"csv/{k}.csv",index=False)
print(sales.Revenue.sum(),sales.Profit.sum(),sales.Profit.sum()/sales.Revenue.sum())
print({k:len(v) for k,v in sheets.items()})
