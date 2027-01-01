# AI Agents for Business, episode 8: ask your sales data questions; every number is checked
import contextlib, io, os, re
import pandas as pd
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool

df = pd.read_csv("sales.csv", parse_dates=["date"])
COLUMNS = ", ".join(f"{c} ({t})" for c, t in df.dtypes.astype(str).items())

@tool
def run_python(code: str) -> str:
    """Run pandas code on the sales data. The DataFrame is called df. Use print() to show results."""
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):     # runs code the model wrote: your own data, your own machine
            exec(code, {"df": df.copy(), "pd": pd})
    except Exception as e:
        return f"ERROR: {type(e).__name__}: {e}"
    return out.getvalue()[:3000] or "(nothing printed)"

SYSTEM = f"""You are a data analyst for Kettle & Crate. The orders are in a pandas DataFrame df
with these columns: {COLUMNS}.
Answer by running code with run_python, and use only numbers from its output.
Say which metric and period you used. If the data can't answer the question, say so."""

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)
agent = create_agent(llm, tools=[run_python], system_prompt=SYSTEM)

def numbers(text):
    return set(re.findall(r"\d+(?:\.\d+)?", text.replace(",", "")))

def from_data(n, seen):                          # allow rounding, nothing else
    return any(abs(float(n) - float(s)) <= 0.5 for s in seen)

messages = []
while True:
    question = input("\nAsk the data: ").strip()
    if not question:
        break
    start = len(messages)
    messages = agent.invoke({"messages": messages + [{"role": "user", "content": question}]})["messages"]
    new = messages[start:]
    for m in new:
        for call in getattr(m, "tool_calls", None) or []:
            print("  [code]  ", call["args"]["code"].replace("\n", "\n           "))
        if m.type == "tool":
            print("  [result]", m.content.strip().replace("\n", "\n           "))
    answer = messages[-1].content
    print("Analyst:", answer)
    seen = numbers(question) | numbers(" ".join(m.content for m in new if m.type == "tool"))
    made_up = sorted(n for n in numbers(answer) if not from_data(n, seen))
    if made_up:
        print("!! numbers not from the data:", ", ".join(made_up))
