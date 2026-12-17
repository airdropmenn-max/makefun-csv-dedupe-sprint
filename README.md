# Fastest CSV Dedupe Sprint in Node

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)
![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/airdropmenn-max/makefun-csv-dedupe-sprint/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/airdropmenn-max/makefun-csv-dedupe-sprint/reward.svg)

`main.py` writes the entry text: a short Node program `main.mjs` that finds the
`.in` file in `/input`, deduplicates its CSV rows in one pass with a single
`Set` lookup per row (first occurrence wins, original order kept, header
printed once unchanged, one trailing empty line ignored, CRLF normalized),
and writes `/output/<id>.out` with every line ending in a newline.
