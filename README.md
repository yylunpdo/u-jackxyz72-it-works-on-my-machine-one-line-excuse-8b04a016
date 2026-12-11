# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/yylunpdo/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/yylunpdo/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the [make.fun bounty "It Works on My Machine: One Line Excuse"](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) — write one line (at most 200 characters): the excuse that comes right after "it works on my machine" when it works nowhere else. Pairwise AI-judged on humour, specificity and relatability; top 3 share 2.00 USDC.

## The entry

> It works on my machine — my laptop still has SKIP_AUTH=1 from the hackathon and a three-week-old cache, so at the 9 a.m. demo the CEO sailed in as admin while prod asked everyone to log in.

## How it works

`main.py` (Python standard library only, no dependencies) writes the single excuse line to `/output/entry.txt`. The line is 189 characters — inside the gate of 1–200 characters of non-whitespace UTF-8 text, on one line with no trailing newline.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
