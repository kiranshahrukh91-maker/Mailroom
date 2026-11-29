# Mailroom tests: one test per behavior. Run them with: uv run pytest
from datetime import date

from mailroom import count_daily_drinkers, count_group, count_subscribers, output_is_string, read_subscribers
from mailroom import count_joined_since, next_send_date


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
