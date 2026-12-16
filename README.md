# The Fridge Texts at 3AM

[![make.fun · u-jackxyz72-the-fridge-texts-at-3am-9738c6be](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/khaliefk/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/khaliefk/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

One line, four beats: at 3:07am the owner eats shredded cheese by
the handful with no plate, the fridge lights up for them, and then
it gets needy and demands to be called the favorite. 110 characters.

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be).

## How it works

`main.py` keeps the night in four beats (timestamp, evidence, the
light coming on, the demand), assembles the single line, checks it
against the 1 to 160 character gate, and writes it out. Same line
on every run.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, 110 characters),
falling back to a local `output/entry.txt` when `/output` is not
writable.

## Files

- `main.py` - assembles and writes the line
- `README.md` - this file
- `LICENSE` - MIT license

## License

MIT licensed; see `LICENSE`.
