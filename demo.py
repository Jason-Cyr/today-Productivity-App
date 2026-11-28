"""Render the fictional day with the Python standard library."""
import json
from pathlib import Path


def render(day):
    evidence = day["evidence"]
    priorities = day["priorities"]
    print(f"Today · {day['date']}\n")
    print("Priorities:", " · ".join(priorities))

    def rank(task):
        due = task["due"] or "9999-12-31"
        priority = task["priority"]
        order = priorities.index(priority) if priority in priorities else len(priorities)
        return due > day["date"], order, due

    for title, mine in [("Next actions", True), ("Waiting on", False)]:
        print(f"\n{title}")
        items = [task for task in day["tasks"] if (task["direction"] == "I owe") == mine]
        for task in sorted(items, key=rank):
            source = task["source"]
            print(f"- {task['action']} ({task['direction']}, due {task['due'] or 'unspecified'})")
            print(f"  {task['priority']} · [{source}] {evidence[source]}")
        if not items:
            print("No items.")
    print("\nMeeting prep")
    for event in sorted(day["meetings"], key=lambda item: item["time"]):
        source = event["source"]
        print(f"- {event['time']} {event['title']} · {event['priority']}")
        print(f"  {event['prep']} [{source}] {evidence[source]}")


if __name__ == "__main__":
    fixture = Path(__file__).parent / "examples" / "day.json"
    render(json.loads(fixture.read_text()))
