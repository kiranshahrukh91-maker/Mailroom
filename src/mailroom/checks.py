# Mailroom: the checks every issue must pass. See docs/EMAIL-RULES.md.
from mailroom.issue import Issue


def check_subject(issue: Issue) -> list[str]:
    # Rule 1: the issue must start with a "Subject:" line.
    subject: str | None = issue.subject
    if subject is None:
        return ["missing"]
    if subject == "":
        return ["empty"]
    if len(subject) > 50:
        return ["too long"]
    return []


def check_preview(issue: Issue) -> list[str]:
    # Rule 2: the second line must be a "Preview:" line.
    preview: str | None = issue.preview
    if preview is None:
        return ["preview missing"]
    if preview == "":
        return ["preview empty"]
    if len(preview) > 90:
        return ["preview too long"]
    return []


def check_first_name(issue: Issue) -> list[str]:
    # Rule 3: greet the reader with {{first_name}}.
    if "{{first_name}}" in issue.body:
        return []
    return ["greeting has no {{first_name}}"]


def check_link(issue: Issue) -> list[str]:
    # Rule 4: exactly one link like [Button text](https://...). Every link counts.
    link_count: int = len(issue.links)
    if link_count == 0:
        return ["no link"]
    if link_count > 1:
        return ["more than one link"]
    return []


def check_footer(issue: Issue) -> list[str]:
    # Rule 5: the issue must END with the two footer lines.
    # Missing, or anywhere but the last two lines, is one problem.
    lines: list[str] = issue.body.splitlines()
    if len(lines) < 2:
        return ["footer missing or not at the end"]

    second_last_line: str = lines[len(lines) - 2]
    last_line: str = lines[len(lines) - 1]
    if second_last_line.startswith("You're getting this because") and "Unsubscribe: {{unsubscribe_url}}" in last_line:
        return []
    return ["footer missing or not at the end"]


def check_sign_off(issue: Issue) -> list[str]:
    # Rule 5: a two-line sign-off before the footer. See docs/EMAIL-RULES.md.
    lines: list[str] = issue.body.splitlines()

    # Where does the footer start? With no footer, the sign-off is at the very end.
    has_footer: bool = len(check_footer(issue)) == 0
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


def check_issue(issue: Issue) -> list[str]:
    # Run every rule and collect all their problems in one list.
    problems: list[str] = []

    # check_subject says only "missing", "empty" or "too long", so add which rule it is.
    for problem in check_subject(issue):
        problems = problems + ["subject " + problem]

    problems = problems + check_preview(issue)
    problems = problems + check_first_name(issue)
    problems = problems + check_link(issue)
    problems = problems + check_footer(issue)
    problems = problems + check_sign_off(issue)
    return problems
