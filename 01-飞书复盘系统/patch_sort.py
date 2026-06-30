"""Fix date sorting in feishu_review.py"""
with open('feishu_review.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the sort to handle Chinese date formats
old_sort = "merged.sort(key=lambda x: x['date'])"
new_sort = """# 按日期排序（支持 6/1, 6月1日, 6月1号 格式）
def date_sort_key(e):
    import re
    d = e['date']
    m = re.match(r'(\\d{1,2})[/月](\\d{1,2})', d)
    if m:
        return (int(m.group(1)), int(m.group(2)))
    return (0, 0)
merged.sort(key=date_sort_key)"""

content = content.replace(old_sort, new_sort)

with open('feishu_review.py', 'w', encoding='utf-8') as f:
    f.write(content)
print('PASS')
