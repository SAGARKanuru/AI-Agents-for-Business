# AI Agents for Business, episode 6: chat with the booking agent in your terminal
import os
from datetime import date
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from tools import check_availability, book_slot

today = date.today()
SYSTEM = f"""You book coffee tastings for Kettle & Crate. Today is {today:%A %Y-%m-%d}.
Tastings run Monday to Saturday at 10:00, 13:00 and 16:00, for up to 8 people.
Always check availability before you offer a time.
Before booking, repeat the slot, name, email and number of people, and wait for a clear yes.
Never say a booking is confirmed unless book_slot returned BOOKED."""

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)
agent = create_agent(llm, tools=[check_availability, book_slot], system_prompt=SYSTEM)

messages = []
while True:
    text = input("\nCustomer: ").strip()
    if not text:
        break
    start = len(messages)
    messages = agent.invoke({"messages": messages + [{"role": "user", "content": text}]})["messages"]
    results = [m.content for m in messages[start:] if m.type == "tool"]
    for r in results:
        print("  [tool]", r.split("\n")[0] + (" ..." if "\n" in r else ""))
    reply = messages[-1].content
    print("Agent:", reply)
    claims = ("you're booked", "you are booked", "confirmed")
    if any(c in reply.lower() for c in claims) and not any(r.startswith("BOOKED") for r in results):
        print("!! the agent says it's booked, but book_slot did not book anything")
