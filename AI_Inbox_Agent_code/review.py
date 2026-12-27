# AI Agents for Business, episode 1: human review: approve, edit or skip each draft
import json

emails = json.load(open("triaged.json"))
outbox = []

for email in [e for e in emails if e.get("status") == "draft"]:
    print(f"\nTo: {email['sender']}  |  {email['subject']}")
    print(email["draft"])
    choice = input("[a]pprove  [e]dit  [s]kip > ").strip().lower()
    if choice == "e":
        email["draft"] = input("New reply: ")
        choice = "a"
    if choice == "a":
        email["status"] = "approved"
        outbox.append({"to": email["sender"], "subject": "Re: " + email["subject"],
                       "body": email["draft"]})
    else:
        email["status"] = "skipped"

json.dump(emails, open("triaged.json", "w"), indent=2)
json.dump(outbox, open("outbox.json", "w"), indent=2)
print(f"\n{len(outbox)} replies approved. Nothing was sent automatically.")
