# Mailroom: subscribers and dates. See docs/SIGNUP-RULES.md for the import rules.
from datetime import date, timedelta
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, ValidationError


class Subscriber(BaseModel):
    # One subscriber: one line of a subscriber CSV file. Pydantic checks every field when one is made.
    model_config = ConfigDict(str_strip_whitespace=True)  # take spaces off both ends of text before checking

    first_name: str
    last_name: str
    email: EmailStr
    group: Literal["tea-curious", "gift-buyers", "daily-drinkers"]
    joined_on: date
    consent: str = Field(min_length=1)  # not a starting value: at least 1 character


# The reason for each column whose rule is broken.
reasons: dict[str, str] = {
    "email": "email is not a valid email address",
    "group": "group must be tea-curious, gift-buyers or daily-drinkers",
    "joined_on": "joined_on must be a real date written YYYY-MM-DD",
    "consent": "consent is empty",
}


def row_from_line(line: str) -> dict[str, str]:
    # One CSV line as a record, with a name for each column. Nothing is checked yet.
    parts: list[str] = line.split(",")
    row: dict[str, str] = {
        "first_name": parts[0],
        "last_name": parts[1],
        "email": parts[2],
        "group": parts[3],
        "joined_on": parts[4],
        "consent": parts[5],
    }
    return row


def read_subscribers() -> list[Subscriber]:
    file = open("Data/subscribers.csv", encoding="utf-8")
    text: str = file.read()
    file.close()

    lines: list[str] = text.splitlines()
    subscribers: list[Subscriber] = []
    position: int = 1  # line 0 is the header, not a subscriber
    while position < len(lines):
        row: dict[str, str] = row_from_line(lines[position])
        subscriber: Subscriber = Subscriber.model_validate(row)
        subscribers = subscribers + [subscriber]
        position += 1
    return subscribers


def signups_from_text(text: str, run_date: date) -> list[str]:
    # One result line per sign-up, in file order: accepted, or rejected with the reason.
    lines: list[str] = text.splitlines()
    results: list[str] = []
    position: int = 1  # line 0 is the header, not a sign-up
    while position < len(lines):
        row: dict[str, str] = row_from_line(lines[position])
        name: str = row["first_name"] + " " + row["last_name"]
        try:
            subscriber: Subscriber = Subscriber.model_validate(row)
            if subscriber.joined_on > run_date:
                results = results + [name + ": rejected - joined_on is after the run date"]
            else:
                results = results + [name + ": accepted"]
        except ValidationError as error:
            # One line per broken rule, in column order.
            for detail in error.errors():
                column: str = str(detail["loc"][0])
                results = results + [name + ": rejected - " + reasons[column]]
        position += 1
    return results


def import_signups(path: str, run_date: date) -> list[str]:
    file = open(path, encoding="utf-8")
    text: str = file.read()
    file.close()
    return signups_from_text(text, run_date)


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
