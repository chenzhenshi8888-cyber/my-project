"""提取知识卡片的配色方案"""
from PIL import Image
import collections

path = r'C:\Users\CCC\ClaudeCode\03-知识卡片\知识卡片\知识卡片-假装努力.png'
img = Image.open(path).convert('RGB')
pixels = list(img.getdata())

# 采样四角区域获取背景色
w, h = img.size
corners = [
    img.getpixel((10, 10)),
    img.getpixel((w-10, 10)),
    img.getpixel((10, h-10)),
    img.getpixel((w-10, h-10)),
]
bg_colors = [c for c in corners]
print('Corner colors (likely bg):', bg_colors)

# 找出最常见的非纯黑/白颜色
counter = collections.Counter(pixels)
common = counter.most_common(20)
print('\nMost common colors:')
for color, count in common[:10]:
    print(f'  RGB{color}: {count} pixels')

# 采样中间区域的文字颜色
center = img.getpixel((w//2, h//2))
print(f'\nCenter pixel: RGB{center}')

# 采样标题区域
title_area = img.getpixel((w//2, 100))
print(f'Title area (y=100): RGB{title_area}')

# 采样强调色区域 - 检查边缘
for y in range(0, h, 50):
    for x in range(0, w, 50):
        p = img.getpixel((x, y))
        r, g, b = p
        # 找暖色/强调色
        if r > 180 and g < 150 and b < 150:
            print(f'Accent color found at ({x},{y}): RGB{p}')
