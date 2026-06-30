"""
生成知识卡片 — 通用版
用法：python gen_card.py <input.json>
input.json 格式：
{
  "title": ["主标题行1", "主标题行2"],
  "insight": "核心洞察一句话",
  "section_title": "四步模型",
  "steps": [
    {"title": "步骤1", "desc": "描述文字\\n换行用\\n"},
    ...
  ],
  "quote": "金句正文",
  "quote_sub": "金句副文",
  "footer": "底部文字",
  "tags": "#标签1 #标签2",
  "filename": "输出文件名.png"
}
"""
import PIL.Image, PIL.ImageDraw, PIL.ImageFont, os, json, sys

OUT_DIR = r'C:\Users\CCC\知识卡片'
FONT_PATH = r'C:/Windows/Fonts/msyh.ttc'
FONT_BOLD_PATH = r'C:/Windows/Fonts/msyhbd.ttc'
W = 1080

def auto_height(steps_count: int, extra_lines: int = 0) -> int:
    return 1600 + steps_count * 40 + extra_lines * 30

def wrap_text(draw, text, font, max_width):
    """将文本按最大宽度换行，返回行列表"""
    lines = []
    current_line = ''
    for char in text:
        test_line = current_line + char
        tw, _ = draw.textbbox((0, 0), test_line, font=font)[2:4]
        if tw <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = char
    if current_line:
        lines.append(current_line)
    return lines

def make_card(data: dict):
    title_lines = data.get('title', ['标题'])
    insight = data.get('insight', '')
    section_title = data.get('section_title', '核心方法')
    steps = data.get('steps', [])
    quote = data.get('quote', '')
    quote_sub = data.get('quote_sub', '')
    footer = data.get('footer', '')
    tags = data.get('tags', '')

    H = auto_height(len(steps), 3)

    img = PIL.Image.new('RGB', (W, H), '#F8F6F2')
    draw = PIL.ImageDraw.Draw(img)

    # 顶部色块
    draw.rectangle((0, 0, W, 8), fill='#1A6B3A')
    draw.ellipse((W - 200, -80, W - 40, 60), fill='#E8F0E8')

    # ——— 标题 ———
    font_title = PIL.ImageFont.truetype(FONT_BOLD_PATH, 44)
    y = 70
    for i, line in enumerate(title_lines):
        color = '#2D2D2D' if i == 0 else '#1A6B3A'
        draw.text((70, y), line, font=font_title, fill=color)
        y += 58

    # 分隔线
    y += 10
    draw.rectangle((70, y, 200, y + 2), fill='#C9A96E')
    y += 30

    # ——— 核心洞察 ———
    if insight:
        font_insight = PIL.ImageFont.truetype(FONT_PATH, 20)
        font_insight_bold = PIL.ImageFont.truetype(FONT_BOLD_PATH, 22)
        draw.text((70, y), '核心洞察', font=font_insight, fill='#999999')
        y += 30
        draw.rounded_rectangle((70, y, W - 70, y + 70), radius=12, fill='#FFFFFF',
                                outline='#E8E0D5', width=1)
        draw.text((100, y + 22), insight, font=font_insight_bold, fill='#B8753E')
        y += 95

    # ——— 步骤区 ———
    if section_title:
        font_h2 = PIL.ImageFont.truetype(FONT_BOLD_PATH, 28)
        draw.text((70, y), section_title, font=font_h2, fill='#1A6B3A')
        y += 50

    if steps:
        font_step_num = PIL.ImageFont.truetype(FONT_BOLD_PATH, 22)
        font_step_title = PIL.ImageFont.truetype(FONT_BOLD_PATH, 24)
        font_step_desc = PIL.ImageFont.truetype(FONT_PATH, 19)

        card_gap = 14
        colors = ['#1A6B3A', '#1A6B3A', '#C9A96E', '#8B7E74']
        desc_max_w = W - 200  # 从x=100到W-100

        for i, step in enumerate(steps):
            # 动态计算描述需要的行数和卡片高度
            desc_lines = wrap_text(draw, step['desc'], font_step_desc, desc_max_w)
            desc_h = len(desc_lines) * 30
            card_h = max(130, 80 + desc_h)

            cy = y
            draw.rounded_rectangle((70, cy, W - 70, cy + card_h), radius=14, fill='#FFFFFF')
            draw.rounded_rectangle((70, cy, W - 70, cy + card_h), radius=14, outline='#F0EBE5', width=1)

            c = colors[i] if i < len(colors) else '#8B7E74'
            draw.ellipse((100, cy + 24, 140, cy + 64), fill=c)
            draw.text((114, cy + 33), str(i + 1), font=font_step_num, fill='#FFFFFF')
            draw.text((165, cy + 24), step['title'], font=font_step_title, fill='#333333')

            # 逐行绘制描述，自动换行
            for li, line in enumerate(desc_lines):
                draw.text((100, cy + 72 + li * 30), line, font=font_step_desc, fill='#666666')

            y += card_h + card_gap

    # ——— 金句区 ———
    if quote:
        y += 25
        draw.rounded_rectangle((70, y, W - 70, y + 120), radius=14, fill='#1A6B3A')
        font_quote = PIL.ImageFont.truetype(FONT_BOLD_PATH, 22)
        font_quote_sub = PIL.ImageFont.truetype(FONT_PATH, 18)
        draw.text((100, y + 25), '「', font=PIL.ImageFont.truetype(FONT_BOLD_PATH, 40), fill='#C9A96E')
        draw.text((145, y + 32), quote, font=font_quote, fill='#FFFFFF')
        if quote_sub:
            draw.text((145, y + 72), quote_sub, font=font_quote_sub, fill='#C9D9C9')
        y += 145

    # ——— 底部 ———
    y = max(y, H - 80)
    draw.rectangle((70, y, W - 70, y + 1), fill='#E8E0D5')
    font_footer = PIL.ImageFont.truetype(FONT_PATH, 16)
    draw.text((70, y + 15), footer, font=font_footer, fill='#AAAAAA')
    if tags:
        tw = draw.textbbox((0, 0), tags, font=font_footer)
        draw.text((W - 70 - (tw[2] - tw[0]), y + 15), tags, font=font_footer, fill='#CCCCCC')

    # 保存
    filename = data.get('filename', '知识卡片.png')
    path = os.path.join(OUT_DIR, filename)
    img.save(path, quality=95)
    print(f'Saved: {path}  ({os.path.getsize(path) // 1024} KB)')


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == '--data':
        data = json.loads(sys.argv[2])
    elif len(sys.argv) >= 2:
        with open(sys.argv[1], 'r', encoding='utf-8') as f:
            data = json.load(f)
    else:
        data = json.loads(sys.stdin.read())
    make_card(data)
