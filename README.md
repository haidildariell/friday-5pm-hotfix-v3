# Friday 5 PM Hotfix — the sharpest one-line commit message

One-line commit message for the Friday 5 PM hotfix bounty: a billing invoice job that mangled currency at 17:06, sending 1,208 Friday invoices out as £0.00 — stopped in a single sharp line.

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![make.fun rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/haidildariell/friday-5pm-hotfix-v3/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![make.fun reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/haidildariell/friday-5pm-hotfix-v3/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Bounty: https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1

## Entry

```
fix(billing): stop invoice job mangling currency at 17:06, 1,208 Friday invoices went out as £0.00
```

## Run

```sh
python3 main.py --output-dir /output
```

Writes `entry.txt` containing exactly the one-line commit message above (98 characters, single line, UTF-8).
