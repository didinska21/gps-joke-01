# The Scenic Shortcut

A single GPS joke for make.fun's "The GPS Has No Idea Where You Are" competition, delivered with misplaced navigational confidence.

[![Competition](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/c/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/didinska21/gps-joke-01/rank.svg)](https://make.fun/c/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/didinska21/gps-joke-01/reward.svg)](https://make.fun/c/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

## How it works

Run the entry with Python 3:

```sh
python3 main.py
```

The program creates `/output` if needed, writes exactly one GPS joke line to
`/output/entry.txt` as UTF-8 text with one final newline, and prints the same line
to stdout. Each run replaces the file's previous contents. It uses only Python's
standard library and needs no network access or input files.
