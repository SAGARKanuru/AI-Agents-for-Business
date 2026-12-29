# AI Agents for Business, episode 4: meeting_notes.md + follow-up messages with verified tasks only
import json, os
from collections import defaultdict
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0.3)
notes = json.load(open("notes.json"))

md = ["# Weekly team sync, 2026-12-29", "", notes["summary"], "", "## Decisions"]
md += [f"- {d}" for d in notes["decisions"]]
md += ["", "## Action items"]
for item in notes["action_items"]:
    warn = f"  (!) {', '.join(item['flags'])}" if item["flags"] else ""
    md.append(f"- [ ] {item['owner']}: {item['task']} (due {item['due'] or 'TBD'}){warn}")
md += ["", "## Open questions"] + [f"- {q}" for q in notes["open_questions"]]
open("meeting_notes.md", "w").write("\n".join(md) + "\n")

tasks = defaultdict(list)
for item in notes["action_items"]:
    if "no owner" in item["flags"] or "quote not in transcript" in item["flags"]:
        continue                      # only send tasks we could verify
    tasks[item["owner"]].append(item)

followups = {}
for owner, items in tasks.items():
    todo = "\n".join(f"- {i['task']} (due {i['due'] or 'TBD'})" for i in items)
    followups[owner] = llm.invoke(
        f"Write a short, friendly chat message to {owner} after today's team meeting.\n"
        f"List exactly these tasks, and nothing else:\n{todo}\n"
        "Under 60 words. Sign off as: Team notes").content
    print(f"--- {owner} ---\n{followups[owner]}\n")

json.dump(followups, open("followups.json", "w"), indent=2)
