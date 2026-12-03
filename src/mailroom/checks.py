# Mailroom: the checks every issue must pass. See docs/EMAIL-RULES.md.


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
