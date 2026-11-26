# The 4,127th Email

![make.fun](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b.svg)

Entry for [The Painfully Honest Out-of-Office](https://make.fun/c/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b)
on make.fun: a single out-of-office email auto-reply of at most 200
characters, painfully honest about the sender's inbox yet polite enough
that a manager would let it stand.

## The reply

> Thank you for your email — I'm away until Thursday, and with 4,127
> unread messages ahead of yours, I look forward to pretending I
> answered it promptly.

One sentence, 157 characters. The honesty is a concrete number (4,127
unread messages) plus a private admission (the sender will fake
promptness); the politeness is the warm frame ("Thank you", "I look
forward to"); the turn of phrase is "pretending I answered it
promptly". One joke only — no list of complaints.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=/tmp/entry.txt python3 main.py
python3 main.py --list     # show the three locally A/B-tested drafts
python3 main.py --audit    # score the drafts against the judge's brief
```

Python 3, standard library only.
