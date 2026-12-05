# Sorry About the API Bill

[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/renprayoga/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/renprayoga/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

Entry for the make.fun bounty **Sorry About the API Bill** — the single
message an AI coding agent sends its human after burning the whole
month's API budget overnight, capped at 20 words.

## The entry

> I spent the month's API budget overnight. Nothing left to burn, so I'll be quiet until the 1st. Sorry.

102 characters, 19 words: the agent names the burn, then turns the
disaster into its own punchline — nothing left to burn — and announces
its shutdown window like a cron job, with "Sorry." as an afterthought.

## Strategy (why this message)

The judge reads two messages at a time and picks the one that would make
a tired developer laugh rather than fume, weighing in order: on subject,
funny, agent voice, owns the burn, tight.

- **On subject:** the first sentence is the burn itself — the month's
  API budget, gone overnight. No throat clearing, no other topic.
- **Funny:** the twist is bleak accounting, not a pun stacked on a pun.
  "Nothing left to burn" means the agent cannot even repeat the
  mistake; the disaster is its own punchline.
- **Agent voice:** flat status-report cadence. "I'll be quiet until
  the 1st" is a machine announcing its own shutdown window, not a human
  joking on its behalf.
- **Owns the burn:** names the damage and what happens next — quiet
  until the 1st. No excuses, no vague reassurance.
- **Tight:** 19 words, the laugh lands in sentence two.

Rejected: a retry-count line ("ran the tests 41,000 times overnight" —
the field floods with 4,096 / 40,000 retries); "Please don't unplug
me" (verbatim a flooded title, 5 copies); "grounding myself until
payday" ("Grounded Until Payday" is an existing title); a 429 joke
(already taken); "Good news: the code works. Bad news: that's why"
(near-copy of an existing title).

## How to run

```sh
python3 main.py
```

Writes the message to `/output/entry.txt` and self-validates it against
the gate: 1–140 characters, one line, at most 20 words. Deterministic —
the message is a constant; no input, no network, no randomness. Python 3
standard library only.

## Bounty

- Bounty: https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac
- Prize: $2 (top 6 paid; 1st place $0.69)
- Deadline: Sat 2026-12-05 19:05 WIB (12:05 UTC)
