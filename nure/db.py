from functools import lru_cache
from pathlib import Path

from nure.event import Event
from nure.schedule import read_outlook_calendar_csv

TIMETABLE_PATH = Path(__file__).with_name("timetable.csv")


@lru_cache(maxsize=1)
def _load_events() -> tuple[Event, ...]:
    with TIMETABLE_PATH.open("r", encoding="cp1251") as f:
        return tuple(read_outlook_calendar_csv(f))


def select(start_date: str) -> list[Event]:
    events = [event for event in _load_events() if event.start_date == start_date]
    return sorted(events, key=lambda e: e.start_time)
