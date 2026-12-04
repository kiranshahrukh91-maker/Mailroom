# Mailroom

A small Python tool for a newsletter. It:

1. Counts subscribers.
2. Checks an issue before it goes out.
3. Checks new sign-ups before they join the list.

Mailroom is also a learning project, built step by step while following Chapter 13
"Programming Fundamentals" of *The AI Agent Factory*:
https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/overview/

## Setup

You need [uv](https://docs.astral.sh/uv/). It installs the right Python (3.14) and
everything else the first time you run a command:

```powershell
uv run mailroom subscribers
```

## Commands

```powershell
uv run mailroom subscribers                                        # how many subscribers, and in each group
uv run mailroom subscribers --since-days 30 --run-date 2026-11-20   # how many joined in the last 30 days
uv run mailroom next-send --run-date 2026-11-20                     # the next send date (first Monday of next month)
uv run mailroom check issues/issue-01.md                           # problems in an issue, or OK
uv run mailroom import Data/new-signups.csv --run-date 2026-12-04   # each sign-up: accepted, or rejected with the reason
```

`--run-date` is optional. Without it, Mailroom uses today's date.

## Tests and type checking

```powershell
uv run pytest     # run the tests (add -v to see each test's name)
uv run pyright    # type check in strict mode (must report 0 errors)
```

## Rules

- [docs/EMAIL-RULES.md](docs/EMAIL-RULES.md): what every newsletter issue must follow.
- [docs/SIGNUP-RULES.md](docs/SIGNUP-RULES.md): what every new sign-up must pass, and what `mailroom import` prints.

## Project layout

```
src/mailroom/      the code, one module per job
  subscribers.py     the Subscriber model, subscribers, sign-ups and dates
  issue.py           reading an issue file and splitting it into parts
  checks.py          the checks every issue must pass
  commands.py        the commands after "uv run mailroom" (the only module that prints)
test_mailroom.py   the tests
Data/              the subscriber list and new sign-ups (CSV)
issues/            newsletter issues (Markdown)
docs/              the rules
AGENTS.md          instructions for AI coding agents working on this project
```
