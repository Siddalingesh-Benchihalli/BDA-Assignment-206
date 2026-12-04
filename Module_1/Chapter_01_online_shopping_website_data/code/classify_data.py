import csv, json, os, re
from pathlib import Path
data = Path(__file__).resolve().parents[1] / "data"
with (data/"customers.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print("STRUCTURED CSV records:", len(rows))
print("Average age:", round(sum(int(r["age"]) for r in rows)/len(rows), 2))
tx = json.loads((data/"transactions.json").read_text())
print("\nSEMI-STRUCTURED JSON records:", len(tx))
print("Successful payments:", sum(t["payment"]["status"]=="SUCCESS" for t in tx))
words = re.findall(r"\w+", (data/"reviews.txt").read_text().lower())
print("\nUNSTRUCTURED TEXT words:", len(words))
print("Positive keywords:", sum(w in {"excellent","good","fast","value"} for w in words))
print("Negative keywords:", sum(w in {"poor","damaged"} for w in words))
print("\nFILE SIZES")
for name in ["customers.csv","transactions.json","reviews.txt"]:
    print(name, os.path.getsize(data/name), "bytes")
