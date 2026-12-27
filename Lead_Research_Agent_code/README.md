# AI Agents for Business, episode 2: Lead Research Agent

An agent that researches wholesale leads, plain Python that scores them, and personal email drafts for the
qualified ones. Kettle & Crate and every lead, website and CRM record here are fictional.
Tested with langchain 1.7 and langgraph 1.3.

```
pip install langchain langchain-openai langgraph
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model"
python research.py   # reads each website, checks the CRM -> research.json
python score.py      # scoring rules in code -> scored.json + pipeline.csv
python outreach.py   # drafts emails for qualified leads (you send them yourself)
python -m http.server 8080   # then open http://localhost:8080/pipeline.html
```

`websites/` holds saved copies of each lead's website. One of them (tomscoffeecorner.example.txt) contains a
prompt injection on purpose, to show why website text must be treated as data. In a real project, fetch live
pages instead, and only use public business information.
