"""封面 — 知识卡片style"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 540
bg = '#F8F6F2'
green = '#1A6B3A'
gold = '#C9A96E'
dark = '#2D2D2D'
amber = '#B8753E'
gray = '#999999'

img = Image.new('RGB', (W, H), bg)
draw = ImageDraw.Draw(img)

font = ImageFont.load_default()
font_sub = ImageFont.load_default()
for fp in [r'C:\Windows\Fonts\msyhbd.ttc', r'C:\Windows\Fonts\msyh.ttc']:
    if os.path.exists(fp):
        font = ImageFont.truetype(r'C:\Windows\Fonts\msyhbd.ttc', 48)
        font_sub = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 24)
        break

# 顶部绿色装饰条（跟知识卡片一样）
draw.rectangle([0, 0, W, 8], fill=green)

# 右上角装饰椭圆（跟知识卡片一样）
draw.ellipse([W - 160, -60, W - 20, 50], fill='#E8F0E8')

# 标题
draw.text((70, 130), '等得到这个东西，我就快乐了', fill=dark, font=font)
draw.text((70, 195), '——这句话骗了我很多年', fill=green, font=font)

# 金色分隔线（跟知识卡片一样）
draw.rectangle([70, 270, 260, 273], fill=gold)

# 底部小标签（极小，不抢眼）
draw.text((70, 490), '个人成长', fill=gray, font=font_sub)

out = r'C:\Users\CCC\封面-等得到.png'
img.save(out, 'PNG')
print('Card-style cover done:', out)
