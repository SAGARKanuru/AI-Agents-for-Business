# AI Agents for Business, episode 6: Booking Agent

A chat agent that books coffee tastings without double-booking. The agent has two tools,
`check_availability` and `book_slot`. The rules live in plain Python inside `book_slot`: groups of 1 to 8,
a valid email, and the calendar is read again right before every booking, so a slot that filled up a minute
ago is refused and the agent offers another time. The agent only says "booked" when the tool returned BOOKED,
and the chat loop flags any reply that claims otherwise. The shop and the calendar are fictional.
Tested with langchain 1.7 and langgraph 1.3.

```
pip install langchain langchain-openai langgraph
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model"
python tools.py              # test the tools without any AI
python booking_agent.py      # chat; an empty line quits
python -m http.server 8080   # open http://localhost:8080/calendar.html (refreshes every 2 seconds)
```

To try the race from the video: start a booking in the chat, and before you say yes, run
`python website.py jan09-1000 2` in a second terminal.

`slots.json` is changed as you book, so keep a copy if you want to start again.
For real use, keep bookings in a database and book inside a transaction: reading the file again stops the
"someone booked while we were chatting" problem, but not two bookings written in the same millisecond.
