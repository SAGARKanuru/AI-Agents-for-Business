# The one line that stops double bookings

Last month, two groups showed up for the same Saturday tasting at Kettle & Crate. Nobody meant to do it. Someone looked at the calendar, and booked a few minutes later, after it had already changed.

In this week's episode of AI Agents for Business, I built a booking agent that takes bookings by chat, checks the calendar, and never double-books.

The agent has two tools. One checks availability. The other books a slot. It can't touch the calendar directly, and the website books through the same tool, with the same rules: groups of one to eight, and an email that looks like an email.

The most important part isn't the prompt. It's one line of Python inside the booking tool: read the calendar file again, right before booking. Not what the agent saw a minute ago. What's true now.

Then I tested it with a real race. Priya asked for three seats on Saturday morning. While she was still reading the agent's reply, someone booked two seats on the website. Only one seat was left. When she said yes, the tool refused, the agent checked the calendar again, and offered 13:00 instead. Nobody was double-booked.

There's one more safety net. Only the tool can say booked. If the agent's reply claims a booking that never happened, Python flags it.

If you run bookings for a small business, three rules carry over to any tool you use:

- Check availability at booking time, not when someone looked.
- Confirm the details, and wait for a clear yes.
- Trust only the booking system's answer, never the chat.

Watch the full video: [VIDEO LINK]
