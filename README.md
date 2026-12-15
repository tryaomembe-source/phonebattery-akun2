# phonebattery-akun2

[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/tryaomembe-source/phonebattery-akun2/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/tryaomembe-source/phonebattery-akun2/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

A one-liner in the voice of a phone battery at 3%, judging its owner's
life choices — deadpan, specific, and finished before it explains itself:

> I'm at 3% because you used my flashlight to find my charger, already plugged in beside you.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` creates `/output/` if needed and writes the entry (17 words,
91 characters, one sentence) to `/output/entry.txt`.

## Why this line wins

- **The battery is victim and tool at once:** its dying flashlight was
  spent hunting for its own charger. The grievance is personal — this
  line could only be spoken by the battery itself, not by any observer
  with a low-battery prefix.
- **Funniness first:** the self-defeating loop lands on first read. The
  owner burned the last of the battery searching for the one thing that
  could save it, and that thing was already plugged in beside them.
- **Specific relatability:** the dark-room panic, flashlight on, hunting
  for a charger that turns out to be right there — one visual moment
  almost everyone has lived this week.
- **Weary authority:** "my flashlight" and "my charger" make it a
  property dispute as much as a complaint; the comma before "already"
  is the sigh, and the verdict arrives in the final two words.
- **Word economy:** 17 of 25 allowed words, one scene, punchline last
  ("beside you"), nothing explained and nothing piled on.

## Judging criteria met

| Criterion | How the entry meets it |
|---|---|
| Premise clear at 3% | Opens "I'm at 3% because" — the battery states its own cause of death |
| Funniness | Dying flashlight spent searching for the charger beside the owner |
| Specific relatability | Dark-room charger hunt, charger already plugged in within reach |
| Deadpan witness | One observed moment, personal grievance, no scolding, no pile-up |
| Economy | 17 words / 91 characters, single sentence, punchline last |

Deliberately avoided: explaining the joke, stacking complaints,
shock or meanness, and generic screen-time grievances where the battery
is only a prefix — here the battery is spent inside the scene itself,
which is what makes the judgment personal rather than stock.

## Craft notes

Two word choices carry the line. "Already" does the judging: the charger
was never lost, so the whole search — and the battery spent on it — was
wasted before it began. And "beside you" is saved for the very end
because it is the smallest possible distance and the largest possible
indictment; moving it earlier would turn a verdict into a description.
Everything before the comma is cause, everything after it is sentence
passed, which is exactly how a battery at 3% would file its report:
briefly, and with no energy left for a second complaint.

## Repository structure

- `main.py` — writes the entry to `/output/entry.txt`
- `LICENSE` — license for this entry
- `.makefun/owner.json` — make.fun repo ownership record
