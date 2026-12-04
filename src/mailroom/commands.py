# Mailroom: the commands typed after "uv run mailroom". The only module that prints.
import sys
from datetime import date

from mailroom.checks import check_issue
from mailroom.issue import Issue, read_issue
from mailroom.subscribers import Subscriber, count_daily_drinkers, count_group, count_joined_since, count_subscribers
from mailroom.subscribers import import_signups, next_send_date, read_subscribers


def main() -> None:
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
        subscribers: list[Subscriber] = read_subscribers()
        if since_days is None:
            print("Total subscribers:", count_subscribers(subscribers))
            print("Daily drinkers:", count_daily_drinkers(subscribers))
            print("Tea curious:", count_group(subscribers, "tea-curious"))
            print("Gift buyers:", count_group(subscribers, "gift-buyers"))
        else:
            recent: int = count_joined_since(subscribers, run_date, since_days)
            print("Joined in the last", since_days, "days:", recent)

    if word == "next-send":
        print("Next send:", next_send_date(run_date))

    if word == "check":
        path: str = sys.argv[2]  # the issue file, e.g. issues/issue-01.md
        issue: Issue = read_issue(path)

        problems: list[str] = check_issue(issue)
        if len(problems) == 0:
            print("OK")
            sys.exit(0)  # 0 means "all good"
        for problem in problems:
            print(problem)
        sys.exit(1)  # anything but 0 means "something is wrong"

    if word == "import":
        signups_path: str = sys.argv[2]  # the sign-ups file, e.g. Data/new-signups.csv
        for result in import_signups(signups_path, run_date):
            print(result)
