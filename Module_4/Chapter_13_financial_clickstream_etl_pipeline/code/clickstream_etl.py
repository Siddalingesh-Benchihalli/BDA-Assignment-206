import re, hashlib, sys
from pathlib import Path

p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "data/access.log"
pattern = re.compile(r'^(\S+).*?"(\w+) (\S+) HTTP/[^"]+" (\d+) (.+)$')
print("SHA256_IP METHOD URL STATUS USER_AGENT")
for line in p.read_text(encoding="utf-8").splitlines():
    match = pattern.search(line)
    if not match:
        continue
    ip, method, url, status, agent = match.groups()
    if 200 <= int(status) < 400 and url.startswith("/") and not re.search(r"bot|crawler|spider", agent, re.I):
        digest = hashlib.sha256(ip.encode()).hexdigest()
        print(digest, method, url, status, agent)
