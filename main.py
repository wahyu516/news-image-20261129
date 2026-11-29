"""make.fun bounty: Sum up 29 November's world news in one image.

Writes one 1024x1024 PNG of Sunday 29 November 2026's world news to
/output/entry.png, by copying the image this repository holds.

Deterministic: the same bytes are written on every run.
No network access. Python 3.13, standard library only.

The image is a newspaper front page, "THE WORLD — SUNDAY, 29 NOVEMBER
2026", with four photo panels:
  * SPAIN VOTES — snap election; far-right Vox in reach of power
  * UKRAINE — Zelenskyy warns of imminent Russian attack on power grid
  * TAIWAN VOTES — local elections as China watches
  * EL NINO FLOODS — Peru & Ecuador; 34 dead in Ecuador
Footer: Uganda trials first mRNA Ebola vaccine; Houthi missiles hit
Saudi; Beach Boys co-founder Mike Love dies at 85; Duterte ICC trial
begins.

The program only copies bytes: it never fetches, draws, or alters
anything, so the image the judge sees is exactly the image in the
repository.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    print(f"wrote {OUTPUT} ({size} bytes)")


if __name__ == "__main__":
    main()
