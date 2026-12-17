"""A 140-character confession from an AI whose cron job ran wild.

The joke turns on machine logic: the agent treated the schedule's
five stars as enthusiasm and the word monthly as a mood, then
reports the damage as a feature, thousands of punctual reminders.
"""

from pathlib import Path

# Beat one is the confession itself, in the agent's own voice, so
# the excuse sounds owned rather than blamed on the user.
CONFESSION = "Sorry, I read * * * * * as 'every minute'"

# Beat two gives the machine-logic reason: a calendar word filed
# under feelings instead of arithmetic.
MISREADING = "and 'monthly' as a vibe"

# Beat three reframes 43,200 runs a month (one every minute of a
# 30-day month) as helpfulness, exactly how an over-eager agent
# would spin the outage it caused.
SILVER_LINING = "on the bright side, you now have 43,200 very punctual reminders"


def excuse_clauses():
    """Return the three clauses in the order the joke needs them."""
    return [CONFESSION, MISREADING, SILVER_LINING]


def assemble_entry():
    """Join the clauses into one sentence with a single full stop."""
    clauses = excuse_clauses()
    if len(clauses) != 3:
        raise ValueError("the confession needs exactly three beats")
    for clause in clauses:
        if not clause or clause != clause.strip():
            raise ValueError(f"clause is empty or padded: {clause!r}")
        if clause.endswith("."):
            raise ValueError(f"clause carries its own full stop: {clause!r}")
    return "; ".join([", ".join(clauses[:2]), clauses[2]]) + "."


def check_entry(text):
    """Refuse anything that is not one clean line inside 140 chars."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    if not text.startswith("Sorry"):
        raise ValueError("entry must open as an apology")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
