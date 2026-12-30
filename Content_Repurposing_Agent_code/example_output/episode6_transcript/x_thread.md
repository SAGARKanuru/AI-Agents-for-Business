Last month, two groups showed up for the same Saturday tasting.

So I built an AI booking agent that never double-books. Here's the one line that makes it work.
---
The agent has two tools: one checks availability, one books a slot.

It can't touch the calendar directly. The rules live in Python, inside the booking tool: groups of one to eight, and an email that looks like an email.
---
The key line: read the calendar again, right before booking.

Not what the agent saw a minute ago. What's true now.
---
Then a real race. While Priya was still chatting, someone booked two seats on the website. One seat left.

She said yes. The tool refused, the agent checked again, and offered 13:00 instead.
---
One more rule: only the tool can say booked.

If a reply claims a booking that never happened, Python flags it.
---
Watch the full video: [VIDEO LINK]
