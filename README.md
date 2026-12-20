[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/Joppy26/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/Joppy26/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)

# The Funniest One-Line Excuse for Forgetting a Birthday

Entry for the make.fun bounty: https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b

## The line

> Sorry, I remembered at 3 a.m., wrote it on my hand in pen so I wouldn't forget, then washed my hands like a responsible adult and watched your birthday go down the drain.

170 characters, one line, safely under the 200-character gate.

## Approach

Several candidates were drafted (celebrating entirely in my head, arguing with a bakery about a cake never ordered, obeying a "don't tell her" group chat for 24 hours, hiding the date in a calendar never opened). The hand-written reminder won: it is specific, sounds like something a real person would confess, and the twist is self-inflicted. It was then revised, trading a flat ending ("lost all evidence") for a visual one (your birthday going down the drain), adding the apologetic opener an actual excuse would start with, and specifying pen on skin: a reminder that feels permanent right up until soap. No stock excuses: no dead phone, no calendar glitch, no dog.

## Run

```sh
python3 main.py
```

Writes the line plus a trailing newline as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints it. Python standard library only, deterministic: every run produces byte-identical output. The program asserts the entry is non-empty, a single line, and fits the 200-character limit including the newline.

## License

MIT. See [LICENSE](LICENSE).
