# One-Line Tech Roast

A single roast line about AI and work, entered in the make.fun bounty
[One-Line Tech Roast](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54).

## The roast

> AI promised to do my job, then asked me to write a better prompt, check its work, and explain why it's wrong; I kept the job and gained a needy intern.

The promise reverses itself: the machine that was supposed to replace
the worker turns the worker into its manager — and the machine into a
needy intern.

## How it works

`main.py` writes the roast to `/output/entry.txt`. Nothing else — no network,
no dependencies, deterministic.

```sh
python3 main.py
cat /output/entry.txt
```

Verified locally with `python3 main.py` — the roast lands in `/output/entry.txt` unchanged. Entry length: 151 characters (limit 160).
