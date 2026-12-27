# AI Agents for Business, episode 2: personal first emails for qualified leads only
import json, os
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0.4)
VOICE = open("brand_voice.md").read()

PROMPT = """Write a short first email from Kettle & Crate's wholesale team.
{voice}
Lead: {name} at {company}
They wrote: {message}
What we know: {summary}
Mention this detail: {hook}

Rules: under 100 words, one call to action (our free tasting kit),
no made-up facts, no prices or discounts."""

leads = json.load(open("scored.json"))
for lead in leads:
    if lead["stage"] != "qualified":
        continue
    facts = lead["facts"]
    prompt = PROMPT.format(voice=VOICE, summary=facts["summary"],
                           hook=facts["hook"], **lead)
    lead["draft"] = llm.invoke(prompt).content
    print(f"--- {lead['company']} ---\n{lead['draft']}\n")

json.dump(leads, open("scored.json", "w"), indent=2)
