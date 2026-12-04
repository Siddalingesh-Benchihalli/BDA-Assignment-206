import csv,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"data/sales.csv"
print("Products with sales above Rs. 10,000")
with p.open(newline="",encoding="utf-8") as f:
 for r in csv.reader(f):
  if int(r[3])>10000: print(r)
