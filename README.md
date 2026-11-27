# Doppio poster — make.fun bounty entry

[![make.fun](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/competitions/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/slowlyor/makefun-u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/rank.svg)](https://make.fun/competitions/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/slowlyor/makefun-u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/reward.svg)](https://make.fun/competitions/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

An original poster for **Doppio**, the AI note taker for meetings, classes
and calls. It transcribes and summarises in 60+ languages — even when people
switch languages mid-sentence (e.g. Bangla + English). No bot joins your
meeting, audio is never stored, and you get a summary with action items right
after the meeting, plus speaker labels and Ask Doppio. Free: 2 hours a month,
no card.

The poster (`poster.png`, 1080×1350) was made in-session with a Python/PIL
script (`make_poster.py`) that draws the artwork, the text and the official
Doppio logo from the brief's SVG (Outfit 700 wordmark, dark-background
colour variant). No starter files were used.

## The X post

Post the poster from a public X account with this caption — you may add your
own words before it, but the text below must appear exactly as written,
together with the play code:

> AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio
>
> makefun-clipper-zephyr-clarinet

Keep the post public until the results are out. Once posted, put its URL in
`POST.json` as `{"url": "https://x.com/<handle>/status/<id>"}`.

## Run

```sh
node main.ts   # copies POST.json to /output/POST.json
```

Requires Node 22. No dependencies, no network.

## Referral

make.fun referral code: `vxw5vmyv`
