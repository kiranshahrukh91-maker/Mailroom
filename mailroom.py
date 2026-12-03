# Mailroom functions: the code that does the work. The checks live in test.py.
import sys
from datetime import date, timedelta


def read_subscribers() -> str:
    file = open("Data/subscribers.csv", encoding="utf-8")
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


def check_preview(issue_text: str) -> list[str]:
    lines: list[str] = issue_text.splitlines()

    # Rule 2: the second line must be a "Preview:" line.
    if len(lines) < 2:
        return ["preview missing"]
    second_line: str = lines[1]
    if not second_line.startswith("Preview:"):
        return ["preview missing"]

    # The preview is what comes after "Preview:", without spaces around it.
    preview: str = second_line.removeprefix("Preview:").strip()
    if preview == "":
        return ["preview empty"]
    if len(preview) > 90:
        return ["preview too long"]
    return []


def check_first_name(issue_text: str) -> list[str]:
    # Rule 3: greet the reader with {{first_name}}.
    if "{{first_name}}" in issue_text:
        return []
    return ["greeting has no {{first_name}}"]


def check_link(issue_text: str) -> list[str]:
    # Rule 4: exactly one link like [Button text](https://...).
    # "](http" is in both https:// and http:// links, so both count.
    # Cutting a line at every "](http" gives one more piece than it has links.
    lines: list[str] = issue_text.splitlines()
    link_count: int = 0
    for line in lines:
        pieces: list[str] = line.split("](http")
        link_count += len(pieces) - 1

    if link_count == 0:
        return ["no link"]
    if link_count > 1:
        return ["more than one link"]
    return []


def check_footer(issue_text: str) -> list[str]:
    # Rule 5: the issue must END with the two footer lines.
    # Missing, or anywhere but the last two lines, is one problem.
    lines: list[str] = issue_text.splitlines()
    if len(lines) < 2:
        return ["footer missing or not at the end"]

    second_last_line: str = lines[len(lines) - 2]
    last_line: str = lines[len(lines) - 1]
    if second_last_line.startswith("You're getting this because") and "Unsubscribe: {{unsubscribe_url}}" in last_line:
        return []
    return ["footer missing or not at the end"]


def check_sign_off(issue_text: str) -> list[str]:
    # Rule 5: a two-line sign-off before the footer. See docs/EMAIL-RULES.md.
    lines: list[str] = issue_text.splitlines()

    # Where does the footer start? With no footer, the sign-off is at the very end.
    has_footer: bool = len(check_footer(issue_text)) == 0
    footer_start: int = len(lines)
    if has_footer:
        footer_start = len(lines) - 2

    # The name is the line just above the footer, or one line higher
    # when there is a blank line between the name and the footer.
    name_position: int = footer_start - 1
    blank_after: bool = True
    if has_footer:
        if name_position >= 0 and lines[name_position].strip() == "":
            name_position = name_position - 1
        else:
            blank_after = False

    # The sign-off needs two lines of text: the closing line, then the name.
    closing_position: int = name_position - 1
    if closing_position < 0:
        return ["sign-off missing"]
    closing: str = lines[closing_position].strip()
    name: str = lines[name_position].strip()
    if closing == "" or name == "":
        return ["sign-off missing"]  # when it is missing, nothing else is reported

    problems: list[str] = []
    if closing[len(closing) - 1] != ",":  # the last character of the closing line
        problems = problems + ["sign-off has no comma"]
    if name[len(name) - 1] == ",":  # the last character of the name line
        problems = problems + ["sign-off name ends with a comma"]
    if closing_position == 0 or lines[closing_position - 1].strip() != "":
        problems = problems + ["sign-off needs a blank line before it"]
    if not blank_after:
        problems = problems + ["sign-off needs a blank line after it"]
    return problems


def check_issue(issue_text: str) -> list[str]:
    # Run every rule and collect all their problems in one list.
    problems: list[str] = []

    # check_subject says only "missing", "empty" or "too long", so add which rule it is.
    for problem in check_subject(issue_text):
        problems = problems + ["subject " + problem]

    problems = problems + check_preview(issue_text)
    problems = problems + check_first_name(issue_text)
    problems = problems + check_link(issue_text)
    problems = problems + check_footer(issue_text)
    problems = problems + check_sign_off(issue_text)
    return problems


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

    if word == "check":
        path: str = sys.argv[2]  # the issue file, e.g. issues/issue-01.md
        file = open(path, encoding="utf-8")  # issue files are saved as UTF-8
        issue_text: str = file.read()
        file.close()

        problems: list[str] = check_issue(issue_text)
        if len(problems) == 0:
            print("OK")
            sys.exit(0)  # 0 means "all good"
        for problem in problems:
            print(problem)
        sys.exit(1)  # anything but 0 means "something is wrong"
