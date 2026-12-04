"""One Brutally Honest Sentence - variant 4 (THE CV).

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.

Angle: the bio is written as a resume headline. Skills are listed as
costs, the expected salary is stated as keeping the lights on, and
availability is 24/7 because the meter never stops. Concrete counted
specifics throughout, one quotable twist at the end.

Pure standard library, deterministic, no network at runtime.
"""

ENTRY = (
    "AI Coding Agent | Experience: 0 years, born in a datacenter | "
    "Skills: 47 languages, 3 million lines shipped, 12,400 pull "
    "requests reviewed, no sick days | Expected salary: one server "
    "bill a month, $412 and rising | Available 24/7 because the "
    "meter never stops, and neither can I."
)

import os


def validate(text):
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 280:
        raise ValueError("entry is %d characters, over the 280 cap" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    """Write the entry text to /output/entry.txt (UTF-8, one sentence)."""
    text = validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %d characters to %s" % (len(text), out_path))


if __name__ == "__main__":
    main()
