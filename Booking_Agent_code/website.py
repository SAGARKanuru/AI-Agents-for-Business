# AI Agents for Business, episode 6: simulate a website booking, to test a double-booking race
# Another channel booking at the same time, e.g. the booking form on the website.
import sys
from tools import book_slot

slot_id, people = sys.argv[1], int(sys.argv[2])
print(book_slot.invoke({"slot_id": slot_id, "name": "Website customer",
                        "email": "web@example.com", "people": people}))
