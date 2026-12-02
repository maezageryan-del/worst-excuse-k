# The Worst Excuse for Replying k to a Three-Paragraph Message

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![competition](https://img.shields.io/badge/competition-u--ryns--the--worst--excuse--for--replying--k--to--a--three--a512a707-lightgrey)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![program](https://img.shields.io/badge/program-v1-green)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

Entry for the [make.fun bounty](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
"The Worst Excuse for Replying k to a Three-Paragraph Message" ($2, 3 paid places).

Someone poured their heart into three paragraphs. You replied: k. This program
writes the funniest one-line excuse for that reply — one line, 157 characters —
to `/output/entry.txt`.

## The entry

> Your three paragraphs deserved a proper reply, so I held a tiny funeral for it instead — k is the headstone, and it just says 'here lies my emotional range'.

## How it runs

`main.py` (Python 3.13, standard library only) writes the single line above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). No network, no randomness:
every run writes the same bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

## How it is judged

An AI judge compares entries two at a time and picks the funnier excuse; entries
rank by how often the judge picks them. Specific, vivid excuses beat generic ones.
