# Moon Restaurant — One-Line Review

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-orange.svg)](https://make.fun/c/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

Entry for the [make.fun](https://make.fun) bounty
[**One-Sentence Moon Restaurant Review**](https://make.fun/c/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba):
a single-sentence restaurant review of a restaurant on the Moon.

## The review

> The Earthrise view is unbeatable, the soup arrives by slow-motion float, and the bill has so many zeroes you'd think they charge by the light-year — but my steak drifted off the plate before I could tip a waiter who was, to be fair, also drifting.

## How it runs

`main.py` is standard library only. It writes the one sentence above to
`entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR`, falling back to
the directory holding the script when the variable is absent:

```sh
python3 -P -s main.py
```

## Files

- `main.py` — the entry; writes `entry.txt`
- `LICENSE` — MIT
