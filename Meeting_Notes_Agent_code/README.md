# AI Agents for Business, episode 4: Meeting Notes Agent

Turns a meeting transcript into notes: summary, decisions, action items with owners and due dates, and open
questions. Every action item carries the exact sentence it came from, and plain Python checks that the owner
attended, that there is a due date, and that the quote really is in the transcript. Only verified tasks are
sent as follow-ups. The team and meeting are fictional. Tested with langchain 1.7.

```
pip install langchain langchain-openai
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model"
python notes.py      # transcript.txt -> notes.json (with flags)
python followup.py   # -> meeting_notes.md + followups.json (nothing is sent)
python -m http.server 8080   # then open http://localhost:8080/notes.html
```

Change the meeting date in notes.py for your own transcripts, and always tell people before you record a meeting.
