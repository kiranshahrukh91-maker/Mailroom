# Rules for every newsletter issue

An issue file must:

1. Start with a line `Subject: ...` of 50 characters or fewer.
2. Then a line `Preview: ...` of 90 characters or fewer.
3. Greet the reader with `{{first_name}}` in the body (below the `Preview:` line).
   A `{{first_name}}` only in the subject or preview does not count.
4. Have exactly one main link, written as `[Button text](https://...)`.
5. End with a sign-off, then this two-line footer as plain text:
   - a line that starts `You're getting this because`
   - a line that contains `Unsubscribe: {{unsubscribe_url}}`

## The parts of an issue

Mailroom splits an issue file into these parts:

| Part | What it holds |
|---|---|
| subject | The text after `Subject:` on the **first** line, spaces trimmed. `""` if nothing follows `Subject:`. `None` if the first line does not start with `Subject:`. |
| preview | The text after `Preview:` on the **second** line, spaces trimmed. `""` if nothing follows `Preview:`. `None` if the second line does not start with `Preview:`. |
| body | Every other line, down to the end of the file: greeting, text, link, sign-off and footer. |
| links | The web address of every link `[Button text](https://...)` in the body, in order. Every link counts. |

`personalize(first_name)` gives back the body with the name in place of every
`{{first_name}}`. Every other placeholder, such as `{{unsubscribe_url}}`, stays as it is.

## Counting characters (rules 1 and 2)

Lengths are counted the way Python's `len()` counts them, not the way they look.
Some emojis count as more than one character:

| Text | Characters |
|---|---|
| `👍` | 1 |
| `👍🏾` (thumbs up with a skin tone) | 2 |
| `👍🏾 Thanks for joining` | 21 |

So a subject with emojis can reach the 50-character limit sooner than it looks.
Issue files are saved and read as UTF-8.

## The sign-off (rule 5)

A sign-off is exactly two lines:

```

Steep well,
The Kettlebird Tea team

```

- The first line ends with a comma.
- The second line is the name, and it does not end with a comma.
- There is a blank line before the sign-off.
- There is a blank line between the sign-off and the footer.
- A line with only spaces counts as blank.

Where the check looks:

- If the footer is there and the line just above it is blank, the sign-off is the
  two lines above that blank line.
- If the footer is there but the line just above it is not blank, the sign-off is
  the two lines just above the footer (and the blank line after it is missing).
- If the footer is missing, the sign-off is the last two lines of the file, and
  nothing has to come after it. The missing footer is its own, separate problem.

Any text in those two lines counts as a sign-off and is checked. The problems:

| What is wrong | Message |
|---|---|
| One of the two sign-off lines is blank | `sign-off missing` |
| The first line does not end with a comma | `sign-off has no comma` |
| The name line ends with a comma | `sign-off name ends with a comma` |
| No blank line before the sign-off | `sign-off needs a blank line before it` |
| No blank line between the sign-off and the footer | `sign-off needs a blank line after it` |

When the sign-off is missing, only `sign-off missing` is reported. Otherwise every
problem found is reported.
