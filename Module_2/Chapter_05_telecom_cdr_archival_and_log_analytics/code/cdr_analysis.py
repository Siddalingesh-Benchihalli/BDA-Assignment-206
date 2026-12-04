import csv,sys
from collections import Counter
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"data/cdr.csv"
counts=Counter()
with p.open(newline="",encoding="utf-8") as f:
 for row in csv.DictReader(f):
  if row["call_status"].strip().upper()=="DROPPED": counts[row["tower_id"]]+=1
print("Dropped calls by tower")
for tower,total in counts.most_common(): print(tower,total)
