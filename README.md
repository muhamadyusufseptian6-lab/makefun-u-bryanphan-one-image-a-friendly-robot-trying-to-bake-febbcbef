# Proud of the Lopsided Loaf

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/muhamadyusufseptian6-lab/makefun-u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/muhamadyusufseptian6-lab/makefun-u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

A tiny flour-dusted kitchen robot proudly holds up a hilariously
lopsided sourdough loaf — one side ballooned, the other collapsed,
its scoring slash curving like a crooked grin.

## How it runs

```sh
python3 main.py
```

`main.py` (stdlib only) validates the bundled asset — JPEG header and
the 1 MiB gate cap — then copies its exact bytes to
`$MAKEFUN_OUTPUT_DIR/entry.png`, falling back to `/output/entry.png`
when the variable is unset. The image is 1024x1024 and 133,984 bytes,
so every run writes identical bytes well under the cap.

## The picture

One comic idea, readable at a glance: the little yellow robot is
plainly delighted with itself, flour piled on its head and dusted
across its shoulders, while the loaf it lifts overhead has clearly
gone wrong — puffed up enormous on one side, collapsed and flopping
over on the other, grinning through its crooked scoring slash.
