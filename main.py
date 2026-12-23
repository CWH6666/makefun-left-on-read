"""Title: What to Text Back

Drafts considered (GPT multi-draft, critique, judge rounds directed by me):
1. Your typing dots came back twice, and I was raised not to
   interrupt. - charming, but the etiquette punchline is predictable.
2. I cut my reply from three paragraphs to "no worries" and needed a
   minute to mean it. - believable, setup gives the conflict away.
3. Winner below: asking for help with a reply gets the exact same
   treatment, and the platform's own receipt is the punchline.

Revision note: first draft ended "and everyone left me on read";
"Seen by 8" is colder, shorter, and funnier because it is evidence.
"""

import os
from pathlib import Path

ENTRY = "I asked the group chat what to text back and got \u201cSeen by 8\u201d."
LIMIT = 200


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, eight people saw it, nobody typed)")


if __name__ == "__main__":
    main()
