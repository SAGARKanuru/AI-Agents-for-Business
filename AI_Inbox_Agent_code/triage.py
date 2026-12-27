# AI Agents for Business, episode 1: triage every email with structured output
import json, os
from typing import Literal
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)

class Triage(BaseModel):
    category: Literal["order_issue", "refund", "sales_lead",
                      "feedback", "account", "spam"]
    urgency: Literal["high", "normal", "low"]
    summary: str = Field(description="one short sentence")
    needs_reply: bool

classifier = llm.with_structured_output(Triage)

PROMPT = """You triage customer emails for Kettle & Crate, an online coffee shop.
High urgency: late or lost orders, changes before shipping, big sales leads.
Spam never needs a reply.

From: {name} <{sender}>
Subject: {subject}

{body}"""

emails = json.load(open("inbox.json"))
prompts = [PROMPT.format(**email) for email in emails]
results = classifier.batch(prompts, config={"max_concurrency": 4})

for email, result in zip(emails, results):
    email["triage"] = result.model_dump()
rank = {"high": 0, "normal": 1, "low": 2}
emails.sort(key=lambda e: rank[e["triage"]["urgency"]])
json.dump(emails, open("triaged.json", "w"), indent=2)

for email in emails:
    t = email["triage"]
    print(f"{t['urgency']:<7} {t['category']:<12} {email['subject'][:38]}")
