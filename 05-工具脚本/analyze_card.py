"""分析知识卡片的结构"""
from PIL import Image

path = r'C:\Users\CCC\ClaudeCode\03-知识卡片\知识卡片\知识卡片-假装努力.png'
img = Image.open(path).convert('RGB')
w, h = img.size
print(f'Size: {w}x{h}')

# 扫描每行像素看布局
for y in range(0, h, 20):
    row_colors = []
    for x in range(0, w, 20):
        p = img.getpixel((x, y))
        row_colors.append(p)
    # 找出这一行中非背景色的区域
    bg = (248, 246, 242)
    non_bg = [p for p in row_colors if p != bg and abs(p[0]-bg[0]) + abs(p[1]-bg[1]) + abs(p[2]-bg[2]) > 20]
    if non_bg:
        print(f'  y={y}: {len(non_bg)} colored pixels, samples: {non_bg[:3]}')

# 检查绿色块的位置
for y in range(0, h, 10):
    for x in range(0, w, 10):
        p = img.getpixel((x, y))
        if p == (26, 107, 58):
            print(f'Green pixel at ({x}, {y})')
            break
    else:
        continue
    break

# 检查标题文字区域 - 看暗色像素的分布
print('\nDark pixel distribution (title area check):')
for y in range(50, h-50, 30):
    dark_count = sum(1 for x in range(0, w, 5) if img.getpixel((x, y)) == (51, 51, 51))
    if dark_count > 5:
        print(f'  y={y}: {dark_count} dark pixels')
