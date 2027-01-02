# AI Agents for Business

Code for the **AI Agents for Business** series on YouTube. Every episode builds an AI agent for a real business
job, with tested code and a human always in control.

| # | Episode | What the agent does | Code |
|---|---------|---------------------|------|
| 1 | AI Inbox Agent | Sorts a support inbox, drafts replies with an order lookup tool, and waits for a human to approve | [AI_Inbox_Agent_code](AI_Inbox_Agent_code/) |
| 2 | Lead Research Agent | Researches sales leads with tools, scores them with rules in code, and drafts personal emails for the best ones | [Lead_Research_Agent_code](Lead_Research_Agent_code/) |
| 3 | Invoice Extraction Agent | Turns PDF invoices into an Excel file, and flags duplicates, math errors and changed bank accounts | [Invoice_Agent_code](Invoice_Agent_code/) |
| 4 | Meeting Notes Agent | Turns a transcript into decisions, owned tasks and follow-ups, with an exact quote behind every task | [Meeting_Notes_Agent_code](Meeting_Notes_Agent_code/) |
| 5 | Review Analysis Agent | Tags 500 reviews with exact quotes, ranks complaints and spikes in Python, and answers questions with review IDs | [Review_Analysis_Agent_code](Review_Analysis_Agent_code/) |
| 6 | Booking Agent | Takes bookings by chat with two tools, checks the calendar again before every booking, and never double-books | [Booking_Agent_code](Booking_Agent_code/) |
| 7 | Content Repurposing Agent | A Claude Code skill that turns one video into a LinkedIn post, an X thread and a newsletter, with a Python check for invented numbers | [Content_Repurposing_Agent_code](Content_Repurposing_Agent_code/) |
| 8 | Data Analyst Agent | Ask a spreadsheet questions: the agent runs pandas code, shows its work, and Python flags any number not from the data | [Data_Analyst_Agent_code](Data_Analyst_Agent_code/) |
| 9 | An AI Operations Team | A manager agent asks three specialist agents and writes a Monday brief, says so when data is missing, and every number is traced | [AI_Operations_Team_code](AI_Operations_Team_code/) |
| 10 | Automate and Measure | *Coming soon* | |

## Setup

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export OPENAI_API_KEY="sk-..."                        # never commit your key
export MODEL="your-chat-model"
```

Then open an episode's folder and follow its README. The code works with any OpenAI-compatible API: set
`OPENAI_BASE_URL` to use another provider.

## Notes

- The businesses, customers, emails and orders in this repo are fictional sample data.
- Tested with Python 3.12, langchain 1.7 and langgraph 1.3. Model outputs vary, so your results may differ from the videos.
- New to AI engineering? Start with the [AI Engineering Course](https://github.com/SAGARKanuru/AI-Engineering-Course).
