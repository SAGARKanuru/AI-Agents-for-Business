# AI Agents for Business, episode 9: a manager agent and three specialists write a Monday brief
import json, os, re
from pathlib import Path
import pandas as pd
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)
WEEK = ("2026-12-21", "2026-12-27")

# ---- one data tool per specialist: plain Python ----
@tool
def weekly_sales() -> str:
    """Orders, revenue, top products and refunds for the week."""
    df = pd.read_csv("sales.csv", parse_dates=["date"])
    w = df[df.date.between(*WEEK)]
    top = w["product"].value_counts().head(3).to_string()
    refunds = w[w.refunded == "yes"]["product"].value_counts().to_string()
    return f"orders: {len(w)}\nrevenue: {w.revenue.sum():.2f}\ntop products:\n{top}\nrefunds:\n{refunds}"

@tool
def open_tickets() -> str:
    """All open support tickets, with topic and age in days."""
    today = pd.Timestamp("2026-12-28")
    return "\n".join(f'{t["id"]}  {t["topic"]}  {(today - pd.Timestamp(t["opened"])).days} days old'
                     for t in json.load(open("tickets.json")))

@tool
def weekly_reviews() -> str:
    """New customer reviews for the week."""
    path = Path("reviews_week.csv")
    if not path.exists():
        return "ERROR: reviews_week.csv not found. No review data for this week."
    return path.read_text()

def specialist(role, data_tool):
    agent = create_agent(llm, tools=[data_tool], system_prompt=(
        f"You are the {role} for Kettle & Crate. Use your tool, then report in 2 or 3 short sentences. "
        "Use only numbers from the tool. If the tool returns an error, say so plainly."))
    return lambda question: agent.invoke({"messages": [{"role": "user", "content": question}]})["messages"][-1].content

sales, support, reviews = (specialist("sales analyst", weekly_sales), specialist("support lead", open_tickets),
                           specialist("reviews analyst", weekly_reviews))
REPORTS = []

def handoff(who, ask, question):
    answer = ask(question)
    REPORTS.append(answer)
    print(f"  [manager -> {who}] {question}\n  [{who}] {answer}")
    return answer

# ---- the specialists become the manager's tools ----
@tool
def ask_sales(question: str) -> str:
    """Ask the sales analyst about orders, revenue, products and refunds."""
    return handoff("sales", sales, question)

@tool
def ask_support(question: str) -> str:
    """Ask the support lead about open customer tickets."""
    return handoff("support", support, question)

@tool
def ask_reviews(question: str) -> str:
    """Ask the reviews analyst about this week's customer reviews."""
    return handoff("reviews", reviews, question)

manager = create_agent(llm, tools=[ask_sales, ask_support, ask_reviews], system_prompt=(
    "You are the operations manager of Kettle & Crate. Ask each specialist about last week, then write a "
    "Monday brief with four parts: Sales, Support, Reviews, and one Top action. Use only what the specialists "
    "told you. If a specialist had no data, say so in the brief. Never fill the gap yourself."))

task = f"Write the Monday brief for the week {WEEK[0]} to {WEEK[1]}."
brief = manager.invoke({"messages": [{"role": "user", "content": task}]})["messages"][-1].content
Path("monday_brief.md").write_text(brief)
print("\n" + brief)

# ---- every number in the brief must come from a specialist ----
def numbers(text):
    return set(re.findall(r"\d+(?:\.\d+)?", text.replace(",", "")))
seen = numbers(task + " " + " ".join(REPORTS))
untraced = sorted(n for n in numbers(brief) if not any(abs(float(n) - float(s)) <= 0.5 for s in seen))
print("\ncheck:", "!! not from any specialist: " + ", ".join(untraced) if untraced else "every number traced to a specialist")
