"""Atul Sir's approved lecture cut-out: full head inside a teal disc with a turquoise ring, shoulders to the bottom
of the frame. Built from inputs/igcse-addmath/Atul_Profile_Pic.jpeg (GrabCut cut-out, see cut.py). 790 x 850 RGBA,
placed at the bottom right of a 1920 x 1080 slide."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H = 790, 850
ph = Image.open('profile.jpeg').convert('RGBA'); m = Image.open('mask.png').convert('L')
ph.putalpha(m)
s = 1.252; ph = ph.resize((int(640 * s), int(640 * s)), Image.LANCZOS)
cx, cy, r = 395, 400, 330
out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
# teal disc with a soft inner glow
disc = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(disc)
for k in range(r, 0, -2):
    u = k / r; c = (int(10 + 8 * (1 - u)), int(72 + 40 * (1 - u)), int(84 + 36 * (1 - u)), 255)
    dd.ellipse((cx - k, cy - k, cx + k, cy + k), fill=c)
out.alpha_composite(disc)
d.ellipse((cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6), outline=(0, 207, 180, 255), width=7)
d.ellipse((cx - r - 26, cy - r - 26, cx + r + 26, cy + r + 26), outline=(0, 207, 180, 90), width=2)
# person: the head stays inside the disc; the shoulders run to the bottom of the frame
ox, oy = 0, H - ph.height
a = np.array(ph); x = np.arange(ph.width)
edge = np.clip(np.minimum(x + ox, W - 1 - (x + ox)) / 40, 0, 1)   # soften only where the jacket meets the canvas sides
a[..., 3] = (a[..., 3] * edge[None, :]).astype(np.uint8)
out.alpha_composite(Image.fromarray(a), (ox, oy))
out.save('atul_new.png'); print(ph.size, 'head top at y', oy + int(65 * s), 'disc top', cy - r)
