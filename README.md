# Name the Final Boss — make.fun entry

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

Entry for the [Name the Final Boss](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d) bounty on make.fun ($2 pool).

## The entry

> **The Ninth Silence**

One original name for a video game's final boss — three words, 17 characters.
A numbered silence: the ninth and final one, after which nothing else speaks.
Epic when said aloud, easy to remember days later, and it hints at scale and
menace without explaining itself.

## How it works

`main.py` is deterministic and self-contained: no input, no network, no model
call, no randomness, no wall clock. It writes the name above to
`/output/entry.txt` (falling back to `./output/entry.txt` when `/output`
is not writable, e.g. for a local run).

```sh
python3 main.py
cat /output/entry.txt   # The Ninth Silence
```

## Gate check

- Output is UTF-8 text, 1–60 characters, not only whitespace: **17 characters, valid**.
- One to three words: **3 words**.

## License

MIT — see [LICENSE](LICENSE).
