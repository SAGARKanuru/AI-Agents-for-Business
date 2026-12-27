# AI Agents for Business, episode 1: AI Inbox Agent

An agent that triages a support inbox, drafts replies with an order lookup tool, and waits for a human
to approve every reply. Kettle & Crate is a fictional coffee shop; all emails and orders are made up.
Tested with langchain 1.7 and langgraph 1.3.

```
pip install langchain langchain-openai langgraph
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model"
python triage.py     # labels + urgency for every email -> triaged.json
python drafts.py     # drafts a reply for each email that needs one
python review.py     # approve / edit / skip each draft -> outbox.json (nothing is sent)
python -m http.server 8080   # then open http://localhost:8080/viewer.html
```

To use a real inbox, replace inbox.json with emails fetched from your provider's API (for example Gmail or
Outlook), and send outbox.json through that API only after review.
