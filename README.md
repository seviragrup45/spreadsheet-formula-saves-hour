# One Spreadsheet Formula That Saves an Hour

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/seviragrup45/spreadsheet-formula-saves-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/seviragrup45/spreadsheet-formula-saves-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Bounty: https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684

Entry for seviragrup45/spreadsheet-formula-saves-hour. `main.py` (Python 3,
standard library only) writes the entry text — one reusable spreadsheet
formula with a tiny example table, a when-to-use line, and an error checklist
(984 characters, inside the 1–1000 gate) — to `/output/entry.txt`.

## The formula

For a messy name list in `A2:A1001`, paste in `C2` (Excel 365 and Google
Sheets, same syntax):

```
=LET(x,MAP(A2:A1001,LAMBDA(v,PROPER(TRIM(v)))),SORT(UNIQUE(FILTER(x,x<>""))))
```

It trims spaces, fixes caps, drops blanks, removes duplicates that differ
only in case or spacing, and spills one clean A–Z list — replacing Find &
Replace, Remove Duplicates, blank-row deletion, and manual sorting.

## Local test

```sh
python3 main.py
cat /output/entry.txt
```
