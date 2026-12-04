# Loan Portfolio Snapshots

Build a month-end loan snapshot with one row per loan and reporting month. Carry forward the latest known balance while excluding observations after month end.

## Run

Use Python 3.12+ and SQLite 3.39+ (included with most Python 3.12 distributions). Run `python demo.py` inside this folder. The script checks its output before printing it. See [example output](example-output.txt). All data is synthetic.

## Verified sample results

| Month end | Loan | Balance (cents) |
|---|---|---:|
| January 31 | L1 | 9,000 |
| February 28 | L1 | 9,000 |
| February 28 | L2 | 25,000 |

L1 carries its January 25 balance forward into February because February has no new observation. Its March 1 update is excluded from both snapshots.

## Scope

This local demo illustrates the transformation and its edge cases. Cloud deployment and orchestration are outside this demo.
