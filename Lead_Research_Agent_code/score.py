# AI Agents for Business, episode 2: scoring rules in plain Python (no AI, no API key needed)
import csv, json

TYPE_POINTS = {"cafe": 3, "restaurant": 3, "bakery": 3, "hotel": 3,
               "office": 2, "other": 1, "individual": 0}

def score(facts: dict) -> int:
    points = TYPE_POINTS[facts["business_type"]]
    points += min(facts["locations"], 5)                 # up to 5 for locations
    if facts["monthly_kg"] >= 20: points += 2
    elif facts["monthly_kg"] >= 5: points += 1
    return min(points, 10)

def stage(facts: dict, points: int) -> str:
    if facts["in_crm"]: return "account manager"
    if facts["business_type"] == "individual": return "disqualified"
    return "qualified" if points >= 6 else "nurture"

leads = json.load(open("research.json"))
for lead in leads:
    lead["score"] = score(lead["facts"])
    lead["stage"] = stage(lead["facts"], lead["score"])
leads.sort(key=lambda lead: lead["score"], reverse=True)
json.dump(leads, open("scored.json", "w"), indent=2)

with open("pipeline.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["company", "contact", "score", "stage"])
    for lead in leads:
        writer.writerow([lead["company"], lead["contact_email"], lead["score"], lead["stage"]])

for lead in leads:
    print(f"{lead['score']:>2}/10  {lead['stage']:<16} {lead['company']}")
