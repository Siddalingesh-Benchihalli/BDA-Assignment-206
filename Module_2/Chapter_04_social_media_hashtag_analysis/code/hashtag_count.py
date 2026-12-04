import re, sys
from collections import Counter
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"data/posts.txt"
tags=re.findall(r"#\w+",p.read_text().lower())
print("Hashtag frequency (local mapper/reducer demonstration)")
for tag,count in Counter(tags).most_common(): print(f"{tag}\t{count}")
