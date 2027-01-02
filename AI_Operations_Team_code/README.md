# AI Agents for Business, episode 9: An AI Operations Team

A manager agent and three specialist agents write a Monday brief. Each specialist has one job and one data
tool: sales (`sales.csv`), support (`tickets.json`) and reviews (`reviews_week.csv`). The specialists are given
to the manager as tools ("agents as tools"). The manager asks each one, then writes Sales, Support, Reviews and
one Top action. If a specialist has no data, the manager must say so, never fill the gap. At the end, plain
Python checks that every number in the brief came from one of the specialists.

`reviews_week.csv` is missing on purpose, to show how the team handles missing data. Add one (any CSV of
reviews) and run again to see a full brief. The shop and all data are fictional.
Tested with langchain 1.7, langgraph 1.3 and pandas 3.

```
pip install langchain langchain-openai langgraph pandas
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model"
python team.py        # prints every hand-off, the brief, and the check; saves monday_brief.md
```

The week and "today" are fixed in the code (`WEEK`, and the date in `open_tickets`) so the example is
repeatable. Change them to use your own data.
