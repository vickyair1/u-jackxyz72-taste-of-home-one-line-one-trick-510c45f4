[![competition](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/vickyair1/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/vickyair1/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

# Taste of Home: One Line, One Trick

An entry for [make.fun's "Taste of Home: One Line, One Trick" bounty](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4): one home recipe line naming a dish and the single trick that makes it taste like home.

## The line

> Mum's pork gyoza taste like home: she floods the sizzling pan with a teaspoon of flour in half a cup of water, slams the lid, and the bottoms set into shattering golden lace we fight over like heirs.

The trick is one concrete, doable move — a teaspoon of flour in half a cup of water, lid slammed on — and it produces the mouth-watering payoff in the same breath: bottoms that set into shattering golden lace. The humour grows out of the cooking rather than sitting on top of it: the lace is worth fighting over, and the family fights like heirs.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt`. It asserts the sealed gate first: 1–200 characters, UTF-8, not only white space. The line is 199 characters.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `entry.txt` — the line itself (199 characters)
- `LICENSE` — MIT
