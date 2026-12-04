# Rules for importing new sign-ups

`uv run mailroom import <file>` reads a CSV file of new sign-ups and says, for every
row, whether it is accepted or rejected, and why.

```powershell
uv run mailroom import Data/new-signups.csv --run-date 2026-12-04
```

`--run-date` is optional. Without it, the commands module uses today's date.

## The file

The first line is the header, not a sign-up. Every other line is one sign-up with
these six columns, in this order:

```
first_name,last_name,email,group,joined_on,consent
```

## What every sign-up must have

Every row goes through the `Subscriber` model first. A row that breaks a rule is
rejected with that rule's reason.

| Column | Rule | Reason when broken |
|---|---|---|
| email | A real email address (checked by its shape). An empty email breaks this rule. | `email is not a valid email address` |
| group | Exactly `tea-curious`, `gift-buyers` or `daily-drinkers`. Capitals and spaces count, so `Gift Buyers` breaks this rule. | `group must be tea-curious, gift-buyers or daily-drinkers` |
| joined_on | A real date written `YYYY-MM-DD`. `21/10/2026` breaks this rule. | `joined_on must be a real date written YYYY-MM-DD` |
| consent | Not empty. Consent made only of spaces counts as empty. | `consent is empty` |

Only a row that passes the model is then checked against the run date:

| Rule | Reason when broken |
|---|---|
| `joined_on` is not after the run date. The same day as the run date is fine. | `joined_on is after the run date` |

## What it prints

One line for every row, in the same order as the file:

```
Maria Lopez: accepted
Omar Farooq: rejected - email is not a valid email address
```

- An accepted row: `<first_name> <last_name>: accepted`
- A rejected row: `<first_name> <last_name>: rejected - <reason>`
- A row that breaks more than one model rule gets one `rejected` line per broken
  rule, in column order: email, group, joined_on, consent.
- A row that fails the model is not checked against the run date, so it never also
  gets `joined_on is after the run date`.

## Not covered yet

- A line with fewer or more than six columns.
- Empty `first_name` or `last_name` (any text is accepted).
- An email that is already a subscriber.
