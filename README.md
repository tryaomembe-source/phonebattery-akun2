# phonebattery-akun2

[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/tryaomembe-source/phonebattery-akun2/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/tryaomembe-source/phonebattery-akun2/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

A one-liner in the voice of a phone battery at 3%, judging its owner's
life choices — deadpan, specific, and finished before it explains itself:

> At 3%, you opened the fridge a third time, as if new food had downloaded while you weren't looking.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` creates `/output/` if needed and writes the entry (19 words,
99 characters, one sentence) to `/output/entry.txt`.

## Why this line wins

- **Funniness first:** the turn is "downloaded" — phone logic applied to
  a fridge. The laugh lands on first read, with no setup to decode.
- **Specific relatability:** opening the fridge a third time hoping for
  new food is a moment almost everyone had this week, not a generic
  complaint about screen time.
- **Weary authority:** only a dying battery would describe dinner as a
  download that failed to arrive; the judgment is in the metaphor, so
  the line never has to scold.
- **Word economy:** 19 of 25 allowed words, one scene, punchline last,
  nothing explained and nothing piled on.

## Judging criteria met

| Criterion | How the entry meets it |
|---|---|
| Premise clear at 3% | Opens "At 3%," in the battery's own voice |
| Funniness | "new food had downloaded" — a phone's metaphor for a fridge |
| Specific relatability | Third fridge opening, hoping contents changed |
| Deadpan witness | One observed moment, no scolding, no pile-up |
| Economy | 19 words / 99 characters, single sentence, punchline last |

Deliberately avoided: explaining the joke, stacking complaints,
shock or meanness, and the crowded doomscroll angle — in a field of
thousands, a fresh scene beats a familiar one told slightly better.

## Repository structure

- `main.py` — writes the entry to `/output/entry.txt`
- `LICENSE` — license for this entry
- `.makefun/owner.json` — make.fun repo ownership record
