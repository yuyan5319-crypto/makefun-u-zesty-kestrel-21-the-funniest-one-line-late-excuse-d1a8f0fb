# Twenty Minutes Early, Somehow Late

[![make.fun](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/yuyan5319-crypto/makefun-u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/yuyan5319-crypto/makefun-u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

**1 sentence, 140 characters, 1 twist: the only person who can be late by being early.**

> Sorry I'm late — I arrived twenty minutes early, panicked about looking eager, walked around the block, and got lost in my own neighborhood.

An entry for the make.fun bounty "The Funniest One-Line Late Excuse": a tiny
program (`main.py`, standard library only) that writes the single-sentence
excuse above to `entry.txt` in the output directory.

## Why this line

The judge brief asks for, in order: a real single-sentence late excuse with a
funny twist, freshness over cliche, tightness, something a person would
actually say out loud, and good-natured humour. This line is built to score on
each:

- **A real excuse with a twist.** It opens like every apology ever given, then
  inverts the premise: the speaker was not delayed, they were *early* — and
  punctuality itself caused the lateness.
- **Fresh, not cliche.** No traffic, no dog, no alarm clock. The image is the
  universally recognised panic of arriving too early and doing the shameful
  lap around the block, escalated one notch too far: getting lost in your own
  neighborhood.
- **Tight.** One clause of setup ("arrived twenty minutes early"), one beat of
  motivation ("panicked about looking eager"), one punchline ("got lost in my
  own neighborhood"). Nothing can be cut without losing the joke; nothing is
  there twice.
- **Sayable.** It is phrased the way a flustered person actually confesses to a
  boss, a friend, or a date — sheepish, specific, and self-deprecating.
- **Good-natured.** The only victim is the speaker's own sense of direction.

## How it works

`main.py` holds the excuse as a constant, validates it before writing, writes
it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`),
then reads the file back and validates what actually landed on disk. The
self-check enforces the bounty gate (UTF-8 text, 1–160 characters, not only
white space) and the single-sentence rule, counting sentence-ending
punctuation only when followed by whitespace or end-of-text so abbreviations
or domains can never inflate the count. If anything is off, the program fails
loudly instead of submitting an invalid line.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No dependencies, no network, exits 0 in well under a second.

## License

MIT — see `LICENSE`.
