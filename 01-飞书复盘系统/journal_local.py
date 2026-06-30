"""
本地日记写入 — 审核过渡方案
审核通过后切回飞书API自动写入
"""
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from datetime import datetime

LOCAL_DIR = r'C:\Users\CCC\ClaudeCode\06-数据\日记'
LOCAL_INDEX = r'C:\Users\CCC\ClaudeCode\06-数据\日记\index.json'


def ensure_dir():
    os.makedirs(LOCAL_DIR, exist_ok=True)
    if not os.path.exists(LOCAL_INDEX):
        with open(LOCAL_INDEX, 'w', encoding='utf-8') as f:
            json.dump({"entries": []}, f)


def save_entry(date_str, content, source='auto'):
    """保存日记到本地"""
    ensure_dir()

    entry = {
        "date": date_str,
        "content": content,
        "created_at": datetime.now().isoformat(),
        "source": source,
        "synced_to_feishu": False
    }

    # 保存单个文件
    filepath = os.path.join(LOCAL_DIR, f'{date_str}.json')
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(entry, f, ensure_ascii=False, indent=2)

    # 更新索引
    with open(LOCAL_INDEX, 'r', encoding='utf-8') as f:
        index = json.load(f)

    # 去重
    index['entries'] = [e for e in index['entries'] if e['date'] != date_str]
    index['entries'].append({
        "date": date_str,
        "file": filepath,
        "synced": False
    })

    with open(LOCAL_INDEX, 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    print(f'✅ 日记已保存: {filepath}')
    return filepath


def get_unsynced():
    """获取未同步到飞书的日记列表"""
    ensure_dir()
    if not os.path.exists(LOCAL_INDEX):
        return []
    with open(LOCAL_INDEX, 'r', encoding='utf-8') as f:
        index = json.load(f)
    return [e for e in index['entries'] if not e.get('synced')]


def mark_synced(date_str):
    """标记日记已同步到飞书"""
    with open(LOCAL_INDEX, 'r', encoding='utf-8') as f:
        index = json.load(f)
    for e in index['entries']:
        if e['date'] == date_str:
            e['synced'] = True
    with open(LOCAL_INDEX, 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    # 保存今日日记
    content = """复盘：
1.Day2口播「这个模板治好了我的瞎忙」已拍完发布
2.抖音数据同步到复盘系统
3.写了Day3口播稿
灵感：
记不住才是正常的，重要的是有系统帮你记。
AI的价值是把数据摆在你面前，让你看清自己在逃避什么。
计划：
1.拍Day3口播
2.拆一条爆款视频
3.写点什么发公众号"""

    save_entry('2026-06-23', content)
    print(f'\n未同步到飞书的日记: {len(get_unsynced())} 条')
