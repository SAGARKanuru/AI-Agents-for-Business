# AI Agents for Business, episode 4: meeting notes with evidence quotes, checked in Python
import json, os, re
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)

class ActionItem(BaseModel):
    task: str
    owner: str = Field(description="first name of the person responsible, or 'unassigned'")
    due: str = Field(description="YYYY-MM-DD, or empty if no date was given")
    evidence: str = Field(description="the exact sentence from the transcript")

class MeetingNotes(BaseModel):
    summary: str = Field(description="two sentences")
    decisions: list[str]
    action_items: list[ActionItem]
    open_questions: list[str]

extractor = llm.with_structured_output(MeetingNotes)

transcript = open("transcript.txt").read()
attendees = re.search(r"Attendees: (.+)", transcript).group(1).split(", ")

notes = extractor.invoke(
    "Write meeting notes for this transcript. The meeting date is 2026-12-29.\n"
    "Only include tasks someone agreed to or asked for. For each task, "
    "copy the exact sentence it comes from.\n\n" + transcript)

def norm(text: str) -> str:
    return " ".join(text.lower().split())

def check(item: dict) -> list[str]:
    flags = []
    if item["owner"] not in attendees:
        flags.append("no owner")
    if not item["due"]:
        flags.append("no due date")
    if norm(item["evidence"]) not in norm(transcript):
        flags.append("quote not in transcript")
    return flags

data = notes.model_dump()
for item in data["action_items"]:
    item["flags"] = check(item)
json.dump(data, open("notes.json", "w"), indent=2)

for item in data["action_items"]:
    mark = "!!" if item["flags"] else "ok"
    print(f"{mark} {item['owner']:<11} {item['due'] or '-':<11} {item['task'][:40]:<41} {', '.join(item['flags'])}")
