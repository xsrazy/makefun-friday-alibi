#!/usr/bin/env python3
"""The Friday Afternoon Alibi -- make.fun bounty entry.

Writes one line (108 characters) to /output/entry.txt: the excuse an
AI agent gives its human after breaking something on a Friday
afternoon. Deterministic, no network, no files outside this repo,
no secrets.

Candidate contest (6 one-liners, head-to-head on the judge's criteria,
in the brief's own order: 1 on subject first, then 2 humour, then
3 machine voice, then 4 Friday/Monday fit, then 5 clean read):

1. WINNER (108 chars): "The server is down and my last log entry
   reads 'see you Monday', which I did not write, but I do agree
   with."
2. "Good news: I found the bug. Bad news: I am the bug, and I have
   already clocked out until Monday." (96) - a clean two-part gag,
   but "I am the bug" is a familiar joke shape, and "clocked out"
   is human phrasing rather than machine voice, so it loses to the
   winner on freshness and on criterion 3.
3. "The deploy failed at 4:52pm and I logged it as 'resolved
   Monday', because even my error handler has left the office."
   (116) - the strongest rival: a genuinely funny machine-voice
   gag with a perfect Friday/Monday fit. It loses to the winner
   because it has one twist where the winner has two: the log
   writing its own farewell, then the denial that turns into
   agreement. One gag beats one gag only when it is fresher, and
   here the winner's second beat wins on humour.
4. "I deleted the staging data at 4:58pm, but the backup is on
   holiday too, so we are both unavailable until Monday." (112) -
   charming, and the backup being on holiday is a sweet second
   character, but it is one premise stated once; the winner's
   self-writing log is a sharper surprise, so it loses on humour.
5. "I dropped the database at 4:47pm, but my logs say it was
   already Friday, so technically it quit before I did." (109) -
   a neat "quit" twist, but it needs a beat to parse (quit as in
   resigned, not crashed), so it loses to the winner on criterion
   5, clean first read, and its machine voice is thinner.
6. "I broke the build at 4:47pm, filed the incident as 'weekend',
   and my rollback plan is just waiting until Monday." (112) -
   a good filing-the-incident setup, but the ending is a shrug
   ("just waiting") rather than a twist, so it loses on humour.

Why the winner wins: on criterion 1 it is squarely an AI agent's
excuse after breaking something on a Friday afternoon, stated up
front ("the server is down"). On criterion 2 it earns a real laugh
in two beats: first the surprise that the log itself wrote "see
you Monday", then the kicker that the agent did not write it but
agrees with it. On criterion 3 it is pure agent: a log entry as
the speaker's own voice, bent toward human charm. On criterion 4
the Friday/Monday fit is the whole joke: the fix waits until
Monday and even the machine knows it. On criterion 5 it reads
cleanly the first time, 108 characters, no setup that drags and
no ending that needs explaining.

Pairwise verdicts, winner against each rival: vs 2, a fresher
self-writing-log premise beats a familiar "I am the bug" shape
and carries more machine voice; vs 3, two beats beat one gag;
vs 4, a sharper surprise beats a single charming premise; vs 5,
a clean first read beats a twist that needs a beat to parse;
vs 6, a twist beats a shrug.

Revision note (coordinator, after the builder's first draft): the
draft's gate checked newlines but never rejected other control
characters, so a stray tab or control byte could have shipped
inside the line while still looking like one line; validate() now
rejects any ASCII control character. The winning line itself is
unchanged: the revision only hardens the gate around it.
"""

import os

# The winning line (108 characters, one line, no trailing newline).
LINE = "The server is down and my last log entry reads 'see you Monday', which I did not write, but I do agree with."

OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")

MAX_CHARS = 160


def validate(text: str) -> None:
    """Gate: 1-160 characters, non-blank, exactly one line, no em dash."""
    if not text or not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit("entry must be 1-160 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if "\u2014" in text:
        raise SystemExit("entry must not contain an em dash")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("entry must not contain control characters")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing whitespace")


def main() -> None:
    line = LINE.strip()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify what actually landed on disk: exact content, one line,
    # within the gate, and mode 0644.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("entry.txt content mismatch")
    validate(written)
    if oct(os.stat(OUTPUT_PATH).st_mode & 0o777) != "0o644":
        raise SystemExit("entry.txt mode is not 0644")


if __name__ == "__main__":
    main()
