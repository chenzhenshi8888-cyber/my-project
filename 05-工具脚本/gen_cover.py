# -*- coding: utf-8 -*-
"""生成公众号封面图"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 900, 383  # 微信封面标准尺寸
OUT = r'C:\Users\CCC\ClaudeCode\07-图片素材\封面-快乐的能力.png'

img = Image.new('RGB', (W, H), '#2A1A1A')
draw = ImageDraw.Draw(img)

# 背景渐变
for y in range(H):
    ratio = 1 - y / H
    r = int(42 + (60 - 42) * ratio)
    g = int(26 + (40 - 26) * ratio)
    b = int(42 + (60 - 42) * ratio)
    draw.line([(0, y), (W, y)], fill=(r, g, b))

# 装饰 - 左上暖金色竖条
draw.rectangle((0, 0, 6, H), fill='#E8C87A')

# 装饰 - 右上淡金色半圆
draw.ellipse((W - 200, -80, W - 40, 60), fill='#3A2A2A')

# 主标题
font_title = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 48)
title = "要拥有让自己快乐的能力"
tw = draw.textbbox((0, 0), title, font=font_title)
draw.text(((W - (tw[2]-tw[0]))//2, 90), title, font=font_title, fill='#FFFFFF')

# 副标题
font_sub = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 32)
sub = "你不必等到\"怎样怎样\"才快乐"
tw2 = draw.textbbox((0, 0), sub, font=font_sub)
draw.text(((W - (tw2[2]-tw2[0]))//2, 165), sub, font=font_sub, fill='#E8C87A')

# 装饰线
line_y = 230
draw.rectangle(((W-160)//2, line_y, (W+160)//2, line_y+2), fill='#E8C87A')

# 底部小字
font_footer = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 16)
footer = "呼啦啦 · 2026.6.24"
tw3 = draw.textbbox((0, 0), footer, font=font_footer)
draw.text(((W - (tw3[2]-tw3[0]))//2, 330), footer, font=font_footer, fill='#888888')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, quality=95)
print(f'已生成: {OUT}')
