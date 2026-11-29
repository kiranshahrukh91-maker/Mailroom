# Mailroom functions: the code that does the work. The checks live in test.py.
import sys
from datetime import date, timedelta


def read_subscribers() -> str:
    file = open("Data/subscribers.csv")
    text: str = file.read()
    file.close()
    return text


def output_is_string(text: str) -> bool:
    return type(text) == str


def count_subscribers(text: str) -> int:
    lines: list[str] = text.splitlines()
    return len(lines) - 1  # the first line is the header, not a subscriber


def count_daily_drinkers(text: str) -> int:
    lines: list[str] = text.splitlines()
    count: int = 0
    for line in lines:
        if "daily-drinkers" in line:
            count += 1
    return count


def count_group(text: str, group: str) -> int:
    lines: list[str] = text.splitlines()
    count: int = 0
    for line in lines:
        if group in line:
            count += 1
    return count


def count_joined_since(text: str, run_date: date, days: int) -> int:
    start: date = run_date - timedelta(days=days)
    lines: list[str] = text.splitlines()
    header: str = lines[0]
    count: int = 0
    for line in lines:
        if line != header:
            parts: list[str] = line.split(",")
            joined: date = date.fromisoformat(parts[4])  # joined_on is the 5th column
            if joined >= start and joined <= run_date:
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


def check_subject(issue_text: str) -> list[str]:
    lines: list[str] = issue_text.splitlines()

    # Rule 1: the issue must start with a "Subject:" line.
    if len(lines) == 0:
        return ["missing"]
    first_line: str = lines[0]
    if not first_line.startswith("Subject:"):
        return ["missing"]

    # The subject is what comes after "Subject:", without spaces around it.
    subject: str = first_line.removeprefix("Subject:").strip()
    if subject == "":
        return ["empty"]
    if len(subject) > 50:
        return ["too long"]
    return []


if __name__ == "__main__":
    word: str = sys.argv[1]

    # Only this command-line part may read today's date.
    run_date: date = date.today()
    since_days: int | None = None

    # Look through the words after the command for the options.
    position: int = 2
    while position < len(sys.argv):
        if sys.argv[position] == "--run-date":
            run_date = date.fromisoformat(sys.argv[position + 1])
        if sys.argv[position] == "--since-days":
            since_days = int(sys.argv[position + 1])
        position += 1

    if word == "subscribers":
        text: str = read_subscribers()
        if since_days is None:
            print("Total subscribers:", count_subscribers(text))
            print("Daily drinkers:", count_daily_drinkers(text))
            print("Tea curious:", count_group(text, "tea-curious"))
            print("Gift buyers:", count_group(text, "gift-buyers"))
        else:
            recent: int = count_joined_since(text, run_date, since_days)
            print("Joined in the last", since_days, "days:", recent)

    if word == "next-send":
        print("Next send:", next_send_date(run_date))
