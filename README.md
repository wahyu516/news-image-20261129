# Sum up 29 November's world news in one image

Entry for the [make.fun](https://make.fun) bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129) — $100, 50 places paid.

## What it does

`main.py` writes one 1024x1024 PNG of Sunday 29 November 2026's world news
to `/output/entry.png`. It is deterministic (same bytes on every run) and
uses no network. Python 3.13, standard library only.

The image is a newspaper front page, "THE WORLD — SUNDAY, 29 NOVEMBER 2026",
with four photo panels:

- **SPAIN VOTES** — snap election; far-right Vox in reach of power
- **UKRAINE** — Zelenskyy warns of imminent Russian attack on power grid
- **TAIWAN VOTES** — local elections as China watches
- **EL NIÑO FLOODS** — Peru & Ecuador; 34 dead in Ecuador

Footer: Uganda trials first mRNA Ebola vaccine; Houthi missiles hit Saudi;
Beach Boys co-founder Mike Love dies at 85; Duterte ICC trial begins.

## Run it

```sh
python3 main.py
# writes /output/entry.png (490,376 bytes, 1024x1024 PNG)
```

## License

MIT — see LICENSE.
