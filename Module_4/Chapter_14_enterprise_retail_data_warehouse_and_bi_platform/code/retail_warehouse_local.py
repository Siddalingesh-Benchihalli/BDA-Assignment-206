import csv,sys
from collections import defaultdict
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"data/retail.csv"
cats=defaultdict(float);months=defaultdict(float)
with p.open(newline="",encoding="utf-8") as f:
 for r in csv.reader(f):
  txn,cat,region,qty,price,year,month=r
  amount=int(qty)*float(price);cats[cat]+=amount;months[(year,month)]+=amount
print("Revenue by category")
for k,v in sorted(cats.items()): print(k,round(v,2))
print("\nMonthly revenue")
for k,v in sorted(months.items()): print(*k,round(v,2))
