# AI Agents for Business, episode 5: count complaints and spot spikes, in plain Python
import json
from collections import Counter

rows = json.load(open("tags.json"))
complaints = [r for r in rows if r["sentiment"] == "negative"]
praise = Counter(r["topic"] for r in rows if r["sentiment"] == "positive")
MONTHS = ["2026-10", "2026-11", "2026-12"]

print("TOP COMPLAINTS        reviews  avg stars   Oct  Nov  Dec")
for topic, n in Counter(r["topic"] for r in complaints).most_common(5):
    hits = [r for r in complaints if r["topic"] == topic]
    stars = sum(r["stars"] for r in hits) / n
    month = Counter(r["date"][:7] for r in hits)
    trend = "".join(f"{month[m]:>5}" for m in MONTHS)
    spike = "  <- spike" if month[MONTHS[-1]] > 2 * max(1, month[MONTHS[-2]]) else ""
    print(f"{topic:<20} {n:>8} {stars:>10.1f}  {trend}{spike}")

print("\nMOST PRAISED:", ", ".join(f"{t} ({n})" for t, n in praise.most_common(3)))
