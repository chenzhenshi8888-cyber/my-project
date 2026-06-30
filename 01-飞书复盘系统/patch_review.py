"""修改 feishu_review.py 读取自动日记"""
with open('feishu_review.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 在load_local_journals之后添加auto_journal的支持
old = '''    # 合并本地日记（审核过渡期）
    local_entries = load_local_journals()'''

new = '''    # 合并自动写入的日记
    auto_journal = data.get('auto_journal', {})
    auto_entries = []
    if auto_journal and auto_journal.get('content'):
        auto_entries = parse_journal_entries(auto_journal['content'])

    # 合并本地日记（审核过渡期）
    local_entries = load_local_journals()'''

if old in content:
    content = content.replace(old, new)
    with open('feishu_review.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print('PASS: feishu_review.py updated')
else:
    print('FAIL: could not find target string')
    # Find partial match
    idx = content.find('合并本地日记')
    if idx >= 0:
        print(f'Found at: ...{content[idx-50:idx+50]}...')
