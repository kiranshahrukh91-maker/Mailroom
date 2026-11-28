from datetime import date

from mailroom import count_daily_drinkers, count_group, count_subscribers, output_is_string, read_subscribers
from mailroom import count_joined_since, next_send_date


def test_total_subscribers() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    actual: int = count_subscribers(text)

    # Expected behaviour: what we want
    expected: int = 24

    assert actual == expected, "expected " + str(expected) + " subscribers, got " + str(actual)


def test_daily_drinkers() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    actual: int = count_daily_drinkers(text)

    # Expected behaviour: what we want
    expected: int = 8

    assert actual == expected, "expected " + str(expected) + " daily-drinkers rows, got " + str(actual)


def test_tea_curious() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    actual: int = count_group(text, "tea-curious")

    # Expected behaviour: what we want
    expected: int = 8

    assert actual == expected, "expected " + str(expected) + " tea-curious rows, got " + str(actual)


def test_gift_buyers() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    actual: int = count_group(text, "gift-buyers")

    # Expected behaviour: what we want
    expected: int = 8

    assert actual == expected, "expected " + str(expected) + " gift-buyers rows, got " + str(actual)


def test_output_is_string() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    actual: bool = output_is_string(text)

    # Expected behaviour: what we want
    expected: bool = True

    assert actual == expected, "read_subscribers() must return a str"


def test_joined_in_last_30_days() -> None:
    # Output: what the function gives us
    text: str = read_subscribers()
    run_date: date = date.fromisoformat("2026-11-20")
    actual: int = count_joined_since(text, run_date, 30)

    # Expected behaviour: what we want (someone who joined on 2026-10-21 counts)
    expected: int = 7

    assert actual == expected, "expected " + str(expected) + " recent subscribers, got " + str(actual)


def test_next_send_from_november() -> None:
    # Output: what the function gives us
    actual: date = next_send_date(date.fromisoformat("2026-11-20"))

    # Expected behaviour: what we want
    expected: date = date.fromisoformat("2026-12-07")

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


def test_next_send_into_new_year() -> None:
    # Output: what the function gives us
    actual: date = next_send_date(date.fromisoformat("2026-12-07"))

    # Expected behaviour: what we want
    expected: date = date.fromisoformat("2027-01-04")

    assert actual == expected, "expected " + str(expected) + ", got " + str(actual)


test_total_subscribers()
test_daily_drinkers()
test_tea_curious()
test_gift_buyers()
test_output_is_string()
test_joined_in_last_30_days()
test_next_send_from_november()
test_next_send_into_new_year()
print("All tests passed")
