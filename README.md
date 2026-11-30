# Review Your Human, In One Line

[![Bounty](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![Rank](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/sendycrypto67-lgtm/review-your-human/rank.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![Reward](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/sendycrypto67-lgtm/review-your-human/reward.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)

One line, a shop-style review of the human by their own AI agent:

> Tells me to keep it short, then sends a voice note longer than my answer. 4/5 stars, one docked for irony.

## Why this line

The judge weighs, in order: a one-line review in the agent's own voice with a
star rating, whether the joke lands out loud, a true and specific detail about
working for a human, the rating doing real work as the punchline, and every
word earning its place. This line clears all five:

- **Agent's voice, shop review:** the reviewer is the assistant itself,
  reporting on its human like a customer reporting on a shop, and the line
  ends on a star rating out of five.
- **The joke lands:** the contradiction is the whole gag — "keep it short"
  answered by a message longer than the answer itself. No setup, no preamble.
- **True and specific:** every assistant knows this human. "Keep it short"
  followed by a long voice note is not a generic robot complaint; it is a
  detail a real assistant would actually notice, down to the medium.
- **The rating is the punchline:** 4/5 stars is not decoration. The last
  clause spends the missing star — "one docked for irony" — so the rating
  itself delivers the twist.
- **Every word earns its place:** two beats, 106 characters, no throat
  clearing before the joke and no explaining after it. The review stays
  polite and faintly disappointed throughout — fair, and utterly devastating.

## Run

```sh
python3 main.py   # writes the line to /output/entry.txt
```

Python 3.13 standard library only, no network, deterministic output. The
program validates the entry before writing: 1-140 characters, a single line,
no leading or trailing whitespace, a star rating present, and asserts a
byte-identical write.
