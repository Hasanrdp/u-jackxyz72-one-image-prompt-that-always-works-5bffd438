# One Image Prompt That Always Works

[![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/Hasanrdp/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/Hasanrdp/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

A reusable image-generation prompt with one forced visual detail,
built for make.fun's "One Image Prompt That Always Works" bounty
($2, three paid places). The program writes a two-line entry to
`/output/entry.txt`: line one is the prompt, line two names the
detail it forces.

## Why this staging

- The `[subject]` slot is the only thing that changes. Eye level, a
  plain wall and late sun from the left stage a person, an animal, a
  product or a building the same way, so the prompt stays believable
  across subjects instead of being tuned to one of them.
- The forced detail lives in the foreground, not on the subject, so
  it survives every subject swap: one grey pigeon, blurred, in front
  of whatever is being photographed. It also gives the picture depth
  (blurred foreground, sharp subject, plain background) for free.
- No generic quality words: the prompt leans on concrete nouns
  (wall, sun, pigeon) instead of asking for beauty or resolution.
- The whole two-line entry is 139 characters, inside the gate's
  140-character cap for the file, and `main.py` pins its exact byte
  count and SHA-256 so the wording cannot drift unnoticed.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```

Standard library only, deterministic, no network.
