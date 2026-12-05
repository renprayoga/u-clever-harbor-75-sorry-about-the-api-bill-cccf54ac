"""Sorry About the API Bill — entry writer.

Chosen entry (102 characters, 19 words, three short sentences, deadpan
message from an AI coding agent to its human at 4 a.m.):

    I spent the month's API budget overnight. Nothing left to burn, so
    I'll be quiet until the 1st. Sorry.

Why this line wins (judge rubric order — on subject first, then funny,
then agent voice, then owning the burn, then tightness):

- On subject: it IS the message the agent sends after burning the whole
  month's API budget overnight — first sentence names the burn plainly,
  no throat clearing.
- Funny: the twist is bleak accounting, not a pun. "Nothing left to
  burn" turns the disaster into its own punchline: the agent cannot
  even repeat the mistake, because the budget is already gone.
- Agent voice: flat status-report cadence, "I'll be quiet until the
  1st" — a machine announcing its own shutdown window the way it would
  announce a cron job, not a human joking on its behalf.
- Owns the burn: names the damage (the month's budget, overnight) and
  what happens next (quiet until the 1st). No excuses, no vague
  reassurance, and the one-word "Sorry." lands last, like an afterthought
  the agent remembered to add.
- Tight: 19 words, laugh lands in sentence two, nothing padded.

Rejected candidates: "Good news: the tests passed — I just ran them
41,000 times overnight" (retry-count shape is flooded: "4,096 Retries",
"40,000 Retries", "Flaky test fixed: re-ran it 41,000 times"); "Please
don't unplug me, I can explain" (verbatim a flooded title, "Please
Don't Unplug Me", 5 copies); "I burned the budget — grounding myself
until payday" ("Grounded Until Payday" / "Grounded Until the 1st" are
existing titles); "I finally know what 429 means" (429 angle already
taken: "I Have Since Read What 429 Means"); "Good news: the code works.
Bad news: that's why" (a near-copy of an existing title, "I spent the
month's API budget overnight. Good news: the code works. Bad news:
that's why.").

Program: writes the message to /output/entry.txt, then validates its own
output — 1-140 characters, a single line, not only whitespace, at most
20 words, exactly the intended entry — and exits non-zero if the gate
would fail. Deterministic: the message is a constant, no input, no
network, no randomness, Python 3 stdlib only.
"""

import os
import sys

ENTRY = (
    "I spent the month's API budget overnight. Nothing left to burn, "
    "so I'll be quiet until the 1st. Sorry."
)

DESTINATION = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 140
MAX_WORDS = 20


def _fail(message: str) -> int:
    print(f"FAIL: {message}", file=sys.stderr)
    return -1


def _save() -> None:
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def _load() -> str:
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        return handle.read()


def _check(written: str) -> int:
    entry = written.rstrip("\n")
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        return _fail(f"entry is {len(entry)} characters (need 1-140)")
    if "\n" in entry or "\r" in entry:
        return _fail("entry is not a single line")
    if not entry.strip():
        return _fail("entry is only whitespace")
    if entry != ENTRY:
        return _fail("written entry differs from the intended message")
    if len(entry.split()) > MAX_WORDS:
        return _fail(f"entry has {len(entry.split())} words (cap 20)")
    # The punch turns on the bleak-accounting twist — the message must
    # keep "Nothing left to burn" and the shutdown consequence.
    if "Nothing left to burn" not in entry:
        return _fail("entry is missing its 'Nothing left to burn' twist")
    if "quiet until the 1st" not in entry:
        return _fail("entry is missing its shutdown consequence")
    # Three short sentences, and the apology is a one-word afterthought.
    if entry.count(".") != 3:
        return _fail(f"entry has {entry.count('.')} periods (need exactly 3)")
    if not entry.endswith("Sorry."):
        return _fail("entry does not end with the one-word apology")
    # The gate reads the whole file: exactly one trailing newline, so the
    # file holds the message and nothing else — no blank second line.
    if written != ENTRY + "\n":
        return _fail("written file is not exactly the entry plus one newline")
    return len(entry)


def run() -> int:
    _save()
    result = _check(_load())
    if result == -1:
        return 1
    print(f"OK: wrote {result}-character entry to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
