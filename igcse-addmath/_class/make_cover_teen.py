"""Make assets/cover_hero_teen.jpg: the Class 5 cover painting with the young boy replaced by an adolescent boy.
1) inpaint the old boy (OpenCV), 2) render assets/cover_teen_boy.svg (Playwright), 3) soften two leftover smears, 4) composite.
Run from igcse-addmath: python3 _class/make_cover_teen.py  (needs opencv-python-headless, pillow, playwright)"""
import asyncio, os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from playwright.async_api import async_playwright
SRC = 'assets/img_acc2f97ec319.jpg'; S = 3   # outline points below are on a 970 x 645 copy (1/3 scale)
im = cv2.imread(SRC)
poly = np.array([(368,252),(512,252),(517,330),(518,365),(530,410),(540,470),(545,503),(292,503),(296,450),(318,392),(352,372),(365,360)], np.int32) * S
mask = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(mask, [poly], 255)
bg = Image.fromarray(cv2.cvtColor(cv2.inpaint(im, mask, 25, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))
for box, sample in [((488,312,517,345),(520,290)), ((292,455,316,503),(285,445))]:
    x0, y0, x1, y1 = [v * S for v in box]
    layer = Image.new('RGB', bg.size, bg.getpixel((sample[0] * S, sample[1] * S))); m = Image.new('L', bg.size, 0)
    ImageDraw.Draw(m).ellipse((x0, y0, x1, y1), fill=255); bg = Image.composite(layer, bg, m.filter(ImageFilter.GaussianBlur(12)))
async def render():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 2910, 'height': 1935})
        await pg.goto('file://' + os.path.abspath('assets/cover_teen_boy.svg')); await pg.screenshot(path='/tmp/teen.png', omit_background=True); await b.close()
asyncio.run(render())
out = Image.alpha_composite(bg.convert('RGBA'), Image.open('/tmp/teen.png').convert('RGBA')).convert('RGB')
out.save('assets/cover_hero_teen.jpg', quality=95); print('wrote assets/cover_hero_teen.jpg')
