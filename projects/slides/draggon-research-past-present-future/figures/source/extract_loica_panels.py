"""Reproduce the LOICA Figure 2 panel crops from the archived complete artwork.
Use the existing workshop Python environment; Pillow is already installed there.
"""
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[2]
output = ROOT / 'figures/generated'
image = Image.open(output / 'loica-design-full.png')
w, h = image.size
for name, box in [
    ('loica-code-ab.png', (0, 0, w, round(h * .58))),
    ('loica-network-c.png', (0, round(h * .58), round(w * .425), h)),
    ('loica-network-d.png', (round(w * .425), round(h * .58), w, h)),
]:
    image.crop(box).save(output / name)
