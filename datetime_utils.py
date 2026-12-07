"""Date and time retrieval (FR-03, FR-04)."""
from datetime import datetime


def get_current_time(now: datetime | None = None) -> str:
    now = now or datetime.now()
    return f"It's currently {now.strftime('%I:%M %p').lstrip('0')}."


def get_current_date(now: datetime | None = None) -> str:
    now = now or datetime.now()
    return f"Today is {now.strftime('%A, %d %B %Y')}."
