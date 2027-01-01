# AI Agents for Business, episode 8: Data Analyst Agent

Ask questions about a spreadsheet in plain English. The agent doesn't guess: it writes pandas code, the code runs
on the real data, and it answers from the output. You see the code and the result for every answer. Then plain
Python checks that every number in the answer appeared in the output (rounding allowed), and flags any that
didn't. If the data can't answer a question, like profit with no cost column, it says so.

`sales.csv` is a fictional year of orders for Kettle & Crate. Tested with langchain 1.7, langgraph 1.3, pandas 3.

```
pip install langchain langchain-openai langgraph pandas
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model"
python analyst.py      # ask questions; an empty line quits
```

Try: "What was our best month in 2026?", "Which product had the most refunds?", "Is wholesale worth it?",
"What was our profit last year?"

**Safety:** `run_python` executes code written by the model, with full Python access. Only run it on your own
machine with your own data. For anything shared or public, run the code in a proper sandbox.

To use your own data, replace `sales.csv` (or change the file name in `analyst.py`). The column list is read
from the file, so the model always knows what's there.
