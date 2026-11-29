# Mailroom tests: one test per behavior. Run them with: uv run pytest
from datetime import date

from mailroom import count_daily_drinkers, count_group, count_subscribers, output_is_string, read_subscribers
from mailroom import count_joined_since, next_send_date
from mailroom import check_subject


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
