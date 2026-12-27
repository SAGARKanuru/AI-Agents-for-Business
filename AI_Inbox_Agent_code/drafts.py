# AI Agents for Business, episode 1: a drafting agent with an order lookup tool
import json, os
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)
ORDERS = json.load(open("orders.json"))
POLICIES = open("policies.md").read()

@tool
def lookup_order(order_id: str) -> str:
    """Look up the status of an order by its ID, like KC-1042."""
    order = ORDERS.get(order_id.strip().upper())
    return json.dumps(order) if order else f"No order found with ID {order_id}."

writer = create_agent(
    llm, tools=[lookup_order],
    system_prompt="You draft replies for Kettle & Crate's support inbox.\n"
                  "Follow these policies exactly:\n" + POLICIES +
                  "\nLook up every order number before you mention its status. "
                  "Keep replies short and warm. Never invent facts. "
                  "Sign off as: The Kettle & Crate team")

emails = json.load(open("triaged.json"))
for email in emails:
    if not email["triage"]["needs_reply"]:
        continue
    task = (f"Draft a reply to this email.\nFrom: {email['name']}\n"
            f"Subject: {email['subject']}\n\n{email['body']}")
    result = writer.invoke({"messages": [("user", task)]})
    email["draft"] = result["messages"][-1].content
    email["status"] = "draft"
    print("drafted:", email["subject"][:44])

json.dump(emails, open("triaged.json", "w"), indent=2)
