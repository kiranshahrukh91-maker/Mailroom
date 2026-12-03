# AGENTS.md: Mailroom

Everything an AI coding agent needs to know before touching this project.

## What this project is

**Mailroom** is a small Python tool for a newsletter, built from an empty folder. It does
three things:

1. Counts subscribers.
2. Checks an issue before it goes out.
3. Sends the issue to a practice mail server.

It is also a **learning project**. The owner is learning programming fundamentals by building
it, following the book *The AI Agent Factory*, Chapter 13 "Programming Fundamentals":
https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/overview/

The point is the learner's understanding, not speed. A working program the learner cannot read
is a failure.

## Learner progress (update this as lessons are covered)

**Covered so far: Chapter 13, lessons 13.1 to 13.7, plus the first parts of 13.8, 13.9 and
13.11 that the learner has already used in this project (listed below).**

| Lesson | Concepts the learner knows |
|---|---|
| 13.1 | values, strings, lists, indexing from 0, variables, `print()` |
| 13.2 | `uv run python`, type labels, Pyright strict, git basics, reading a Traceback |
| 13.3 | `str`, `int`, `float`, `bool`, `None`, `int()` conversion, money as whole cents, `ValueError` |
| 13.4 | `if` / `else`, `==`, `>`, `>=`, `<`, `<=`, `for` loops, filtering in a loop, list comprehension |
| 13.5 | `and`, `or`, `not`, `x = x or "default"`, empty values are false, `while`, `+=` |
| 13.6 | `def`, typed parameters, `return`, `-> type`, pure functions, `assert` with a message |
| 13.7 | lists, `len()`, dictionaries, `d["key"]`, `.get(key, default)`, dicts as records, `KeyError`, sorting with `key=`, `lambda`, `reverse=True` |
| 13.8 (started) | `open("path")`, `file.read()`, `file.close()`, a file path relative to the project folder, `open` gives a connection (`file`) and `.read()` gives the contents (`text: str`), line breaks are `\n` characters stored in the file, `.splitlines()` |
| 13.9 (started) | `from datetime import date, timedelta`; `date` is its own type and prints as year-month-day even when it looks like text; `date.fromisoformat("2026-03-10")`; `date(year, month, day)`; comparing dates with `>`, `>=`, `<`, `<=` (later is bigger, `>=` includes the same day); an impossible date gives `ValueError`; `.year`, `.month`, `.day` are `int`s; `date + 1` is a `TypeError`; `timedelta(days=3)` is a length of time, date minus/plus a timedelta gives a new date and handles month ends; `.weekday()` (0 is Monday); a `while` loop that moves forward one day until Monday; wrapping month 13 to January and adding 1 to the year; `date.today()` changes from day to day, so only the command line reads it and the logic gets the run date passed in |
| 13.11 (started) | tests first: write the test, watch it fail, then write the code; `from mailroom.checks import name` (the package, then the module, then the name); each test keeps the output (`actual`) apart from the expected behaviour (`expected`) and compares them with `assert`; functions live in the package `src/mailroom/` (one module per job), tests live in `test_mailroom.py`; before writing tests, settle every unclear part of a rule (where to look, what counts as blank, which message for which break) and write it down in `docs/EMAIL-RULES.md`; then choose the cases and their exact expected output, including several problems in a set order; an import of a name that does not exist yet gives `ImportError` and stops pytest before any test runs (`collected 0 items / 1 error`), so no test passes or fails |
| Learned along the way | defining a function vs calling it; indented lines under `def` run only when the function is called, and not at all after `return`; a parameter is a blank, the argument fills it; `return` hands a value back and `print` only shows it; `-> None` means nothing is returned; `"a" in line` checks whether one string is inside another; `NameError`; `RecursionError` (a function calling itself forever); `.split(",")` gives a `list[str]` and every piece is a string; `+` joins two strings but adds two numbers; `!=`; `int | None` means a whole number or no value, `None` is not `0`, and `x is None` is a `True` / `False` question; `str | None` means text or no value, and `None` is not `""` (so `subject missing` and `subject empty` can be told apart); ask `is None` before `len()`, because `len(None)` is an error and Pyright marks it; `sys.argv` is the list of words typed on the command line, and an option's value is the next word (`position + 1`); a `while` loop may run 0 times when its first check is `False`; a Markdown preview joins lines that have no blank line between them, but the file (and `.splitlines()`) still keeps them as separate lines; `.strip()` removes spaces from both ends of a string (a line of only spaces becomes `""`); `.startswith("Subject:")` is a `True` / `False` question about how a string begins; `.removeprefix("Subject:")` gives the string without that start; `.replace(old, new)` changes every match and gives back a new string (the original stays as it was); `@dataclass` and `class Name:` make a new type with named, typed fields (`from dataclasses import dataclass`); make one by calling it with the values in field order, read a field with a dot (`ayesha.first_name`), and chain dots (`ayesha.joined_on.month`); printing a whole dataclass shows each field in code form (`'Ayesha'`, `datetime.date(2026, 9, 14)`); a method is a `def` inside the class, and `self` is the object before the dot, filled in by Python |

**Not yet covered (still new to the learner):** the rest of dates (13.9), reading error messages in depth
(13.10), the rest of the tests-first / TDG loop (13.11), how pytest finds, runs and reports tests, judgment (13.12), and everything in
later chapters: classes written without `@dataclass` (`__init__`), `try` / `except`, f-strings, `with open(...)`,
`if __name__ == "__main__":`, type aliases, and anything else not in the table above.

## Hard rules for agents

1. **Stay inside the covered concepts.** Write code using only what is in the table above.
2. **Teach before you use anything new.** If a task seems to need a concept that is not covered,
   stop. Explain the concept first in plain language with a tiny example, wait for the learner to
   say they understand, and only then use it. Prefer a covered alternative when one exists.
3. **Follow PRIMM-AI+ (below) for every new piece of code.** Do not hand over finished code the
   learner has not predicted first.
4. **Small steps.** One new idea per step. Keep programs short and readable.
5. **Type labels everywhere.** Every variable that is not obvious, every function parameter, and
   every return value gets a type label. The project must stay clean under Pyright strict.
6. **No clever code.** Prefer the plain version over the short one. No one-line tricks.
7. **Do not rewrite the learner's own code** unless asked. Suggest, explain, let them edit.
8. When a lesson is finished, update the progress table above.
9. **Never read today's date inside the logic. Pass the run date in.** Only the command line
   may read today's date.
10. **When something breaks, show the learner the full error before changing anything.** Paste
    the whole Traceback exactly as printed, then explain or fix.
11. **The learner decides the test cases and their answers.** Never change an expected answer
    to make a test pass. If an answer looks wrong, stop and tell the learner.
12. **One module per job.** Code lives in the package `src/mailroom/`, one module per job:
    `subscribers.py` (subscribers and dates), `issue.py` (the issue file), `checks.py` (the
    checks), `commands.py` (the commands). New code goes in the module whose job it is.
13. **Only the commands module prints.** Every other module returns values; `commands.py` is the
    only place that calls `print()` (or `sys.exit()`).
14. **Pass `Subscriber` and `Issue` objects around, never raw rows or raw text.** Only
    `read_subscribers()` turns CSV lines into `Subscriber`s, and only `issue_from_text()` (used by
    `read_issue()`) turns issue text into an `Issue`. Every other function takes and returns these objects.

## PRIMM-AI+ (how we learn)

Five steps. The agent is a partner at every step, and nothing it says is accepted without a check.

| Step | Learner does | Agent does |
|---|---|---|
| **P**redict | Writes down what the code will do **before** running it | Stays quiet |
| **R**un | Runs it and sees the real output | Runs it, with permission |
| **I**nvestigate | Compares guess vs. output and asks why | Explains a line when asked |
| **M**odify | Changes one thing, predicts again, runs again | Makes the edit the learner describes |
| **M**ake | Writes their own version as a specification | Builds against the spec; learner verifies |

Operating rule: **predict before you run, every time.** Predict, Run and Investigate build
reading skill. Modify and Make are where the learner starts directing the agent.

When presenting code, always start with a **Predict** question ("What will this print?") and stop
there until the learner answers.

## Tech and commands

- Python: latest 3.14.x (pinned in `.python-version`, currently 3.14.10)
- Package and environment manager: **uv**. No `pip`, no manual venvs.
- Type checker: **Pyright**, strict mode (configured in `pyproject.toml`)
- Tests: **pytest** (a dev tool, like Pyright). The checks are now tests in `test_mailroom.py`:
  one test per behavior, each named for the behavior it checks (`test_<what it does>`).
  pytest finds and runs every `test_` function by itself, so the file has no calls at the bottom.
- No runtime dependencies yet. Keep it that way until the learner asks.

```powershell
uv run mailroom subscribers                              # all counts
uv run mailroom subscribers --since-days 30 --run-date 2026-11-20
uv run mailroom next-send --run-date 2026-11-20           # --run-date is optional
uv run mailroom check issues/issue-01.md                 # problems + exit 1, or OK + exit 0
uv run pytest             # run the tests (add -v to see each test's name)
uv run pyright            # type check (must report 0 errors)
uv add <package>          # add a dependency (ask the learner first)
git status                # always look before committing
```

## Project layout

```
MailRoom/
  AGENTS.md        this file
  src/
    mailroom/        the package (one module per job)
      __init__.py      marks the folder as a package
      subscribers.py   the Subscriber dataclass, subscribers and dates
      issue.py         the Issue class: reading an issue file and splitting it into parts
      checks.py        the checks every issue must pass
      commands.py      main(): the commands after "uv run mailroom" (the only module that prints)
  test_mailroom.py the tests, one per behavior: uv run pytest
  Data/
    subscribers.csv  the subscriber list (header line, then one subscriber per line)
  docs/
    EMAIL-RULES.md   the rules every issue must follow
  issues/
    issue-01.md      the first newsletter issue
  pyproject.toml   project metadata, the "mailroom" command, dev tools, Pyright config
  .python-version  pinned Python version
  uv.lock          locked dependency versions (committed)
```

## Git and GitHub

- Repo: `Mailroom` on the owner's GitHub account (public).
- Commit small, with a plain message saying what changed and why.
- Run `uv run pyright` and `uv run pytest` before every commit.
- Never commit `.venv/`.
