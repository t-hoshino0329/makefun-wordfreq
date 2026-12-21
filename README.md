# Fastest Top-50 Word Frequency in Python

[![make.fun ?? u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1](https://make.fun/badge/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1.svg)](https://make.fun/bounty/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1)
[![rank](https://make.fun/badge/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1/t-hoshino0329/makefun-wordfreq/rank.svg)](https://make.fun/bounty/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1)
[![reward](https://make.fun/badge/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1/t-hoshino0329/makefun-wordfreq/reward.svg)](https://make.fun/bounty/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1)

Reads the single `.in` file from `/input`, counts case-insensitive words
(maximal runs of `A-Z`/`a-z`), and writes the top 50 as `<word> <count>` to
`/output/<stem>.out`, sorted by count descending, then word ascending.

Single file, Python standard library only (`python main.py`).

## Approach

1. **Tokenize in one C pass** – a 256-byte `bytes.translate` table maps
   `A-Z` to `a-z`, keeps `a-z`, and turns every other byte (digits, `_`,
   NUL, control bytes, punctuation) into a space. `bytes.split()` then
   yields the words. Nothing is decoded; everything stays `bytes`.
   (About 3.5x faster than a regex `findall`.)
2. **Count with the Counter C accelerator** – `_collections._count_elements`
   fills a plain dict, the same C loop `collections.Counter` uses, without
   paying ~5 ms to import the `collections` package.
3. **Exact top 50 cheaply** – `heapq.nlargest(50, counts.values())` over
   plain ints finds the rank-50 count; only items with at least that count
   are turned into `(-count, word)` tuples and sorted. Ties at the boundary
   stay exact, and the job is ~9x cheaper than sorting every item with a
   key function.
4. **Low overhead** – garbage collector disabled, no filtering of the
   `/input` listing, one buffered write.

On the 1.2 MB practice input the whole process takes about 112 ms, of
which about 79 ms is bare interpreter startup.

## License

MIT
