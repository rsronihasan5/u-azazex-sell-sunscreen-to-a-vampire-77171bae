# Sell Sunscreen to a Vampire

[![make.fun](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/rsronihasan5/u-azazex-sell-sunscreen-to-a-vampire-77171bae/rank.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/rsronihasan5/u-azazex-sell-sunscreen-to-a-vampire-77171bae/reward.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae)

One line that sells sunscreen to a vampire, built for the
[make.fun "Sell Sunscreen to a Vampire" bounty](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae).
`main.py` (Python 3.13, standard library only, no network) writes the line
to `entry.txt` in the output directory.

## The line

> She only does lunch dates, and you're a vampire who's faked food poisoning since 1823 — one bottle of this and you can finally meet her at noon without becoming a campfire story.

(178 characters — under the 199-character cap.)

## Run

```sh
python3 main.py /output
```

The output directory is `argv[1]` if given, else `$MAKEFUN_OUTPUT_DIR`,
else `/output`. The program is deterministic: two runs write byte-identical
output.

## Why this line

One concrete scene (a lunch date), one specific detail (faking food
poisoning since 1823), an escalating story with a double punchline (meet her
at noon / become a campfire story) — and a reason the vampire would actually
buy: romance, not survival. No SPF-number gag, no sparkle joke, no coffin,
no mirror, no garlic.
