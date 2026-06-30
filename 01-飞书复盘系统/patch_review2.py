"""修复feishu_review.py合并逻辑"""
with open('feishu_review.py', 'r', encoding='utf-8') as f:
    content = f.read()

old = """    # 合并本地日记（审核过渡期）
    local_entries = load_local_journals()
    all_entries = wiki_entries + local_entries"""

new = """    # 合并自动写入的日记（自动填写文档）
    auto_entries = []
    auto_journal = data.get('auto_journal', {})
    if auto_journal and auto_journal.get('content'):
        auto_entries = parse_journal_entries(auto_journal['content'])

    # 合并本地日记
    local_entries = load_local_journals()
    all_entries = wiki_entries + auto_entries + local_entries"""

if old in content:
    content = content.replace(old, new)
    with open('feishu_review.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print('PASS')
else:
    print('FAIL: string not found')
    idx = content.find('all_entries')
    if idx >= 0:
        print(content[idx-30:idx+30])
