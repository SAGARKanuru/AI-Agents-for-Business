# AI Agents for Business, episode 6: the two tools, with the booking rules in plain Python
import json, re
from langchain.tools import tool

SLOTS_FILE = "slots.json"
MAX_PEOPLE = 8

def load():
    return json.load(open(SLOTS_FILE))

def save(slots):
    json.dump(slots, open(SLOTS_FILE, "w"), indent=1)

def seats(n):
    return f"{n} seat" if n == 1 else f"{n} seats"

@tool
def check_availability(day: str) -> str:
    """List the tasting slots on a day (YYYY-MM-DD) and how many seats are left."""
    slots = [s for s in load() if s["start"].startswith(day)]
    if not slots:
        return f"CLOSED on {day}. Tastings run Monday to Saturday."
    return "\n".join(f'{s["id"]}  {s["start"]}  {seats(s["capacity"] - s["booked"])} left'
                     for s in slots)

@tool
def book_slot(slot_id: str, name: str, email: str, people: int) -> str:
    """Book seats in a slot. Only call this after the customer said yes to the details."""
    if not 1 <= people <= MAX_PEOPLE:
        return f"REFUSED: groups of 1 to {MAX_PEOPLE}. Bigger groups: events@kettleandcrate.example"
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return "REFUSED: that email address doesn't look right"
    slots = load()                            # read again: someone may have booked since
    slot = next((s for s in slots if s["id"] == slot_id), None)
    if slot is None:
        return f"REFUSED: there is no slot {slot_id}"
    left = slot["capacity"] - slot["booked"]
    if people > left:
        return f"REFUSED: only {seats(left)} left in {slot_id}"
    slot["booked"] += people
    slot.setdefault("guests", []).append(dict(name=name, email=email, people=people))
    save(slots)
    return f"BOOKED {slot_id} for {name}, {people} people. Confirmation to {email}."

if __name__ == "__main__":                    # test the tools without any AI
    print(check_availability.invoke({"day": "2027-01-09"}))
    print(book_slot.invoke({"slot_id": "jan09-1000", "name": "Test", "email": "t@example.com", "people": 12}))
