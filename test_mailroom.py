# Mailroom tests: one test per behavior. Run them with: uv run pytest
from datetime import date

from mailroom.subscribers import count_daily_drinkers, count_group, count_subscribers, output_is_string, read_subscribers
from mailroom.subscribers import count_joined_since, next_send_date
from mailroom.checks import check_subject, check_issue
from mailroom.checks import check_sign_off


def test_read_subscribers_returns_text() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    actual: bool = output_is_string(text)

    # Expected behaviour: what we want
    expected: bool = True

    assert actual == expected, "read_subscribers() must return a str"


def test_count_subscribers_skips_the_header_line() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    actual: int = count_subscribers(text)

    # Expected behaviour: 25 lines in the file, minus the header
    expected: int = 24

    assert actual == expected, "expected " + str(expected) + " subscribers, got " + str(actual)


def test_count_daily_drinkers_counts_only_that_group() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    actual: int = count_daily_drinkers(text)

    # Expected behaviour: what we want
    expected: int = 8

    assert actual == expected, "expected " + str(expected) + " daily-drinkers rows, got " + str(actual)


def test_count_group_counts_tea_curious() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    actual: int = count_group(text, "tea-curious")

    # Expected behaviour: what we want
    expected: int = 8

    assert actual == expected, "expected " + str(expected) + " tea-curious rows, got " + str(actual)


def test_count_group_counts_gift_buyers() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    actual: int = count_group(text, "gift-buyers")

    # Expected behaviour: what we want
    expected: int = 8

    assert actual == expected, "expected " + str(expected) + " gift-buyers rows, got " + str(actual)


def test_count_joined_since_counts_the_last_30_days_including_the_first_day() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    run_date: date = date.fromisoformat("2026-11-20")
    actual: int = count_joined_since(text, run_date, 30)

    # Expected behaviour: what we want (someone who joined on 2026-10-21 counts)
    expected: int = 7

    assert actual == expected, "expected " + str(expected) + " recent subscribers, got " + str(actual)


def test_next_send_is_the_first_monday_of_next_month() -> None:
    # Output: what the function gives us
    actual: date = next_send_date(date.fromisoformat("2026-11-20"))

    # Expected behaviour: what we want
    expected: date = date.fromisoformat("2026-12-07")

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


def test_next_send_after_december_is_in_january_of_next_year() -> None:
    # Output: what the function gives us
    actual: date = next_send_date(date.fromisoformat("2026-12-07"))

    # Expected behaviour: what we want
    expected: date = date.fromisoformat("2027-01-04")

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


# Subject checks. The answers are the learner's: never change them to make a test pass.
def test_check_subject_accepts_a_short_subject() -> None:
    # Output: what the function gives us
    issue_text: str = "Subject: The Steep Club opens Monday\nPreview: Your monthly tea box."
    actual: list[str] = check_subject(issue_text)

    # Expected behaviour: no problems
    expected: list[str] = []

    assert actual == expected, "expected no problems, got " + str(actual)


def test_check_subject_accepts_exactly_50_characters() -> None:
    # Output: what the function gives us
    issue_text: str = "Subject: Your Steep Club box ships on Monday with new teas.\nPreview: Your monthly tea box."
    actual: list[str] = check_subject(issue_text)

    # Expected behaviour: 50 characters is allowed, so no problems
    expected: list[str] = []

    assert actual == expected, "expected no problems, got " + str(actual)


def test_check_subject_flags_51_characters_as_too_long() -> None:
    # Output: what the function gives us
    issue_text: str = "Subject: Your Steep Club box ships on Monday with fresh teas\nPreview: Your monthly tea box."
    actual: list[str] = check_subject(issue_text)

    # Expected behaviour: one problem, too long
    expected: list[str] = ["too long"]

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


def test_check_subject_counts_an_emoji_subject_of_50_as_fine() -> None:
    # Output: what the function gives us (👍🏾 counts as 2, so len() gives 50)
    issue_text: str = "Subject: 👍🏾 Thanks for joining! Your first box ships Monday\nPreview: Your monthly tea box."
    actual: list[str] = check_subject(issue_text)

    # Expected behaviour: 50 characters is allowed, so no problems
    expected: list[str] = []

    assert actual == expected, "expected no problems, got " + str(actual)


def test_check_subject_counts_an_emoji_subject_of_51_as_too_long() -> None:
    # Output: what the function gives us (👍🏾 counts as 2, so len() gives 51, even though it looks like 50)
    issue_text: str = "Subject: 👍🏾 Thanks for joining! Your first box ships Monday.\nPreview: Your monthly tea box."
    actual: list[str] = check_subject(issue_text)

    # Expected behaviour: one problem, too long
    expected: list[str] = ["too long"]

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


def test_check_subject_flags_an_empty_subject() -> None:
    # Output: what the function gives us
    issue_text: str = "Subject:\nPreview: Your monthly tea box."
    actual: list[str] = check_subject(issue_text)

    # Expected behaviour: one problem, empty
    expected: list[str] = ["empty"]

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


def test_check_subject_flags_a_subject_of_only_spaces_as_empty() -> None:
    # Output: what the function gives us
    issue_text: str = "Subject:     \nPreview: Your monthly tea box."
    actual: list[str] = check_subject(issue_text)

    # Expected behaviour: one problem, empty
    expected: list[str] = ["empty"]

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


def test_check_subject_flags_a_missing_subject_line() -> None:
    # Output: what the function gives us
    issue_text: str = "Preview: Your monthly tea box.\n\nHi {{first_name}},"
    actual: list[str] = check_subject(issue_text)

    # Expected behaviour: one problem, missing
    expected: list[str] = ["missing"]

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


# Whole-issue checks. The cases and their answers are the learner's: never change them to make a test pass.
def test_check_issue_finds_no_problems_in_issue_01() -> None:
    # Output: what the function gives us
    file = open("issues/issue-01.md", encoding="utf-8")
    issue_text: str = file.read()
    file.close()
    actual: list[str] = check_issue(issue_text)

    # Expected behaviour: no problems
    expected: int = 0

    assert len(actual) == expected, "expected no problems, got " + str(actual)


def test_check_issue_flags_a_91_character_preview() -> None:
    # Output: what the function gives us (the preview text is 91 characters)
    issue_text: str = "Subject: The Steep Club opens Monday\n"
    issue_text += "Preview: Your monthly tea box, chosen by our blenders. Founding members get the very first box free.\n"
    issue_text += "\n"
    issue_text += "Hi {{first_name}},\n"
    issue_text += "\n"
    issue_text += "On Monday, The Steep Club opens.\n"
    issue_text += "\n"
    issue_text += "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
    issue_text += "\n"
    issue_text += "Steep well,\n"
    issue_text += "The Kettlebird Tea team\n"
    issue_text += "\n"
    issue_text += "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    issue_text += "Unsubscribe: {{unsubscribe_url}}\n"
    actual: list[str] = check_issue(issue_text)

    # Expected behaviour: one problem
    expected: int = 1

    assert len(actual) == expected, "expected 1 problem, got " + str(actual)


def test_check_issue_flags_a_missing_first_name() -> None:
    # Output: what the function gives us (the greeting has no {{first_name}})
    issue_text: str = "Subject: The Steep Club opens Monday\n"
    issue_text += "Preview: Your monthly tea box, chosen by our blenders.\n"
    issue_text += "\n"
    issue_text += "Hi there,\n"
    issue_text += "\n"
    issue_text += "On Monday, The Steep Club opens.\n"
    issue_text += "\n"
    issue_text += "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
    issue_text += "\n"
    issue_text += "Steep well,\n"
    issue_text += "The Kettlebird Tea team\n"
    issue_text += "\n"
    issue_text += "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    issue_text += "Unsubscribe: {{unsubscribe_url}}\n"
    actual: list[str] = check_issue(issue_text)

    # Expected behaviour: one problem
    expected: int = 1

    assert len(actual) == expected, "expected 1 problem, got " + str(actual)


def test_check_issue_flags_two_links_even_when_one_starts_http() -> None:
    # Output: what the function gives us (two links, the second one starts http://)
    issue_text: str = "Subject: The Steep Club opens Monday\n"
    issue_text += "Preview: Your monthly tea box, chosen by our blenders.\n"
    issue_text += "\n"
    issue_text += "Hi {{first_name}},\n"
    issue_text += "\n"
    issue_text += "On Monday, The Steep Club opens.\n"
    issue_text += "\n"
    issue_text += "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
    issue_text += "[Meet our blenders](http://kettlebird.example/blenders)\n"
    issue_text += "\n"
    issue_text += "Steep well,\n"
    issue_text += "The Kettlebird Tea team\n"
    issue_text += "\n"
    issue_text += "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    issue_text += "Unsubscribe: {{unsubscribe_url}}\n"
    actual: list[str] = check_issue(issue_text)

    # Expected behaviour: one problem
    expected: int = 1

    assert len(actual) == expected, "expected 1 problem, got " + str(actual)


def test_check_issue_flags_no_footer_and_no_greeting_as_two_problems() -> None:
    # Output: what the function gives us (no "Hi {{first_name}}," line, no footer lines)
    issue_text: str = "Subject: The Steep Club opens Monday\n"
    issue_text += "Preview: Your monthly tea box, chosen by our blenders.\n"
    issue_text += "\n"
    issue_text += "On Monday, The Steep Club opens.\n"
    issue_text += "\n"
    issue_text += "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
    issue_text += "\n"
    issue_text += "Steep well,\n"
    issue_text += "The Kettlebird Tea team\n"
    actual: list[str] = check_issue(issue_text)

    # Expected behaviour: two problems
    expected: int = 2

    assert len(actual) == expected, "expected 2 problems, got " + str(actual)


def test_check_issue_flags_a_footer_that_is_not_at_the_end() -> None:
    # Output: what the function gives us (the footer is above the greeting, the issue ends with the sign-off)
    issue_text: str = "Subject: The Steep Club opens Monday\n"
    issue_text += "Preview: Your monthly tea box, chosen by our blenders.\n"
    issue_text += "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    issue_text += "Unsubscribe: {{unsubscribe_url}}\n"
    issue_text += "\n"
    issue_text += "Hi {{first_name}},\n"
    issue_text += "\n"
    issue_text += "On Monday, The Steep Club opens.\n"
    issue_text += "\n"
    issue_text += "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
    issue_text += "\n"
    issue_text += "Steep well,\n"
    issue_text += "The Kettlebird Tea team\n"
    actual: list[str] = check_issue(issue_text)

    # Expected behaviour: one problem
    expected: int = 1

    assert len(actual) == expected, "expected 1 problem, got " + str(actual)


def test_check_issue_flags_two_links_on_the_same_line() -> None:
    # Output: what the function gives us (two links, both on one line)
    issue_text: str = "Subject: The Steep Club opens Monday\n"
    issue_text += "Preview: Your monthly tea box, chosen by our blenders.\n"
    issue_text += "\n"
    issue_text += "Hi {{first_name}},\n"
    issue_text += "\n"
    issue_text += "On Monday, The Steep Club opens.\n"
    issue_text += "\n"
    issue_text += "[Join The Steep Club](https://kettlebird.example/steep-club) or [Meet our blenders](https://kettlebird.example/blenders)\n"
    issue_text += "\n"
    issue_text += "Steep well,\n"
    issue_text += "The Kettlebird Tea team\n"
    issue_text += "\n"
    issue_text += "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    issue_text += "Unsubscribe: {{unsubscribe_url}}\n"
    actual: list[str] = check_issue(issue_text)

    # Expected behaviour: one problem
    expected: int = 1

    assert len(actual) == expected, "expected 1 problem, got " + str(actual)


# Sign-off checks. The cases and their answers are the learner's: never change them to make a test pass.
def test_check_sign_off_accepts_a_correct_sign_off() -> None:
    # Output: what the function gives us (blank line, sign-off, blank line, footer)
    issue_text: str = "On Monday, The Steep Club opens.\n"
    issue_text += "\n"
    issue_text += "Steep well,\n"
    issue_text += "The Kettlebird Tea team\n"
    issue_text += "\n"
    issue_text += "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    issue_text += "Unsubscribe: {{unsubscribe_url}}\n"
    actual: list[str] = check_sign_off(issue_text)

    # Expected behaviour: no problems
    expected: list[str] = []

    assert actual == expected, "expected no problems, got " + str(actual)


def test_check_sign_off_flags_a_first_line_with_no_comma() -> None:
    # Output: what the function gives us ("Steep well" has no comma)
    issue_text: str = "On Monday, The Steep Club opens.\n"
    issue_text += "\n"
    issue_text += "Steep well\n"
    issue_text += "The Kettlebird Tea team\n"
    issue_text += "\n"
    issue_text += "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    issue_text += "Unsubscribe: {{unsubscribe_url}}\n"
    actual: list[str] = check_sign_off(issue_text)

    # Expected behaviour: one problem
    expected: list[str] = ["sign-off has no comma"]

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


def test_check_sign_off_flags_a_footer_straight_after_the_name() -> None:
    # Output: what the function gives us (no blank line between the name and the footer)
    issue_text: str = "On Monday, The Steep Club opens.\n"
    issue_text += "\n"
    issue_text += "Steep well,\n"
    issue_text += "The Kettlebird Tea team\n"
    issue_text += "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    issue_text += "Unsubscribe: {{unsubscribe_url}}\n"
    actual: list[str] = check_sign_off(issue_text)

    # Expected behaviour: one problem
    expected: list[str] = ["sign-off needs a blank line after it"]

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


def test_check_sign_off_reports_every_problem_in_order() -> None:
    # Output: what the function gives us (no comma, name ends with a comma, no blank lines anywhere)
    issue_text: str = "Happy brewing!\n"
    issue_text += "Steep well\n"
    issue_text += "The Kettlebird Tea team,\n"
    issue_text += "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    issue_text += "Unsubscribe: {{unsubscribe_url}}\n"
    actual: list[str] = check_sign_off(issue_text)

    # Expected behaviour: four problems, in this order
    expected: list[str] = [
        "sign-off has no comma",
        "sign-off name ends with a comma",
        "sign-off needs a blank line before it",
        "sign-off needs a blank line after it",
    ]

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


def test_check_sign_off_reports_only_missing_when_a_sign_off_line_is_blank() -> None:
    # Output: what the function gives us (the first sign-off line has only spaces, the name ends with a comma)
    issue_text: str = "On Monday, The Steep Club opens.\n"
    issue_text += "\n"
    issue_text += "     \n"
    issue_text += "The Kettlebird Tea team,\n"
    issue_text += "\n"
    issue_text += "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    issue_text += "Unsubscribe: {{unsubscribe_url}}\n"
    actual: list[str] = check_sign_off(issue_text)

    # Expected behaviour: only "sign-off missing", nothing else
    expected: list[str] = ["sign-off missing"]

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)
