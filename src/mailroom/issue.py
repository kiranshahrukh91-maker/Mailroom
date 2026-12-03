# Mailroom: the issue file. See "The parts of an issue" in docs/EMAIL-RULES.md.
from dataclasses import dataclass


@dataclass
class Issue:
    subject: str | None  # None when the first line is not a "Subject:" line
    preview: str | None  # None when the second line is not a "Preview:" line
    body: str  # every other line, down to the end of the file (footer included)
    links: list[str]  # the web address of every [Button text](https://...) link in the body

    def personalize(self, first_name: str) -> str:
        # The body with the name in place of every {{first_name}}. Other placeholders stay as they are.
        return self.body.replace("{{first_name}}", first_name)


def find_links(body: str) -> list[str]:
    # A link looks like [Button text](https://...). "](http" is in both https:// and http:// links.
    # Cutting a line at every "](http" gives one more piece than it has links.
    # Each piece after the first starts with the rest of a web address, which ends at ")".
    links: list[str] = []
    for line in body.splitlines():
        pieces: list[str] = line.split("](http")
        position: int = 1  # piece 0 is the text before the first link
        while position < len(pieces):
            address_pieces: list[str] = pieces[position].split(")")
            links = links + ["http" + address_pieces[0]]
            position += 1
    return links


def issue_from_text(issue_text: str) -> Issue:
    lines: list[str] = issue_text.splitlines()

    # Rule 1: the subject is on the first line, after "Subject:".
    subject: str | None = None
    has_subject_line: bool = len(lines) >= 1 and lines[0].startswith("Subject:")
    if has_subject_line:
        subject = lines[0].removeprefix("Subject:").strip()

    # Rule 2: the preview is on the second line, after "Preview:".
    preview: str | None = None
    has_preview_line: bool = len(lines) >= 2 and lines[1].startswith("Preview:")
    if has_preview_line:
        preview = lines[1].removeprefix("Preview:").strip()

    # The body is every other line, each one followed by a line break.
    body: str = ""
    position: int = 0
    while position < len(lines):
        is_subject_line: bool = position == 0 and has_subject_line
        is_preview_line: bool = position == 1 and has_preview_line
        if not is_subject_line and not is_preview_line:
            body = body + lines[position] + "\n"
        position += 1

    return Issue(subject, preview, body, find_links(body))


def read_issue(path: str) -> Issue:
    file = open(path, encoding="utf-8")  # issue files are saved as UTF-8
    issue_text: str = file.read()
    file.close()
    return issue_from_text(issue_text)
