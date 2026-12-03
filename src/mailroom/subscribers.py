# Mailroom: subscribers and dates.
from dataclasses import dataclass
from datetime import date, timedelta


@dataclass
class Subscriber:
    # One subscriber: one line of Data/subscribers.csv, with a name for each column.
    first_name: str
    last_name: str
    email: str
    group: str
    joined_on: date
    consent: str


def read_subscribers() -> list[Subscriber]:
    file = open("Data/subscribers.csv", encoding="utf-8")
    text: str = file.read()
    file.close()

    lines: list[str] = text.splitlines()
    subscribers: list[Subscriber] = []
    position: int = 1  # line 0 is the header, not a subscriber
    while position < len(lines):
        parts: list[str] = lines[position].split(",")
        subscriber: Subscriber = Subscriber(parts[0], parts[1], parts[2], parts[3], date.fromisoformat(parts[4]), parts[5])
        subscribers = subscribers + [subscriber]
        position += 1
    return subscribers


def count_subscribers(subscribers: list[Subscriber]) -> int:
    return len(subscribers)


def count_daily_drinkers(subscribers: list[Subscriber]) -> int:
    count: int = 0
    for subscriber in subscribers:
        if subscriber.group == "daily-drinkers":
            count += 1
    return count


def count_group(subscribers: list[Subscriber], group: str) -> int:
    count: int = 0
    for subscriber in subscribers:
        if subscriber.group == group:
            count += 1
    return count


def count_joined_since(subscribers: list[Subscriber], run_date: date, days: int) -> int:
    start: date = run_date - timedelta(days=days)
    count: int = 0
    for subscriber in subscribers:
        if subscriber.joined_on >= start and subscriber.joined_on <= run_date:
            count += 1
    return count


def next_send_date(run_date: date) -> date:
    year: int = run_date.year
    month: int = run_date.month + 1
    if month > 12:  # after December comes January of the next year
        month = 1
        year += 1

    day: date = date(year, month, 1)
    while day.weekday() != 0:  # 0 means Monday
        day = day + timedelta(days=1)
    return day
