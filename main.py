"""The Funniest Sick-Day Excuse.

Writes one original line to /output/entry.txt: a
sick-day excuse about a back injury from picking up
the remote, with a doctor's orders twist at the end.
Half believable, fresh, and under 200 characters,
so it reads like a real message typed in one breath.
"""

import os

# The entry: one funny line to call in sick, twist near the end.
ENTRY = "Can't come in today — my back went out picking up the remote, and my doctor says the only treatment is a full day of not reaching for anything, including my laptop."

# The gate requires 1 to 200 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
