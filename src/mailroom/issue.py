# Mailroom: the issue file.


def read_issue(path: str) -> str:
    file = open(path, encoding="utf-8")  # issue files are saved as UTF-8
    issue_text: str = file.read()
    file.close()
    return issue_text
