# The Excuse You Blurt Out After Wiping Production

[![make.fun competition](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![make.fun rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/alaminishak280-svg/excuse-after-wiping-production-v2/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![make.fun reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/alaminishak280-svg/excuse-after-wiping-production-v2/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

An entry for the [make.fun](https://make.fun) competition
[The Excuse You Blurt Out After Wiping Production](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae):
one funny line, the excuse a developer blurts out the instant the
production database is gone.

## The line

> In my defense, I was only testing our disaster recovery plan, and the plan was a PDF named hope.pdf.

## How it works

`main.py` (Python standard library only, no network, no model calls)
writes that single line to `/output/entry.txt`. It is deterministic:
every run produces byte-identical output.

Run it locally:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
