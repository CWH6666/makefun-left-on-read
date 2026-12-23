"""What to Text Back

Drafts considered
One blamed the delay on the etiquette of typing dots. Another whittled
three paragraphs down to “no worries”. The group chat receipt won because
even the people I asked for help left me on read.

Revision note
I joined the setup and the receipt with “and got” so the punchline
lands at the end of a single sentence. After the first run, I tightened
the follow-up joke to a vote tally and put it beside the character count.
"""

import os
from pathlib import Path

ENTRY = "I asked the group chat what to text back and got “Seen by 8”."
LIMIT = 200


def main() -> None:
    count = len(ENTRY)
    assert count <= LIMIT, f"Entry exceeds the {LIMIT}-character limit"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"{count}/{LIMIT} characters — What to text back? Eight votes for silence.")


if __name__ == "__main__":
    main()
