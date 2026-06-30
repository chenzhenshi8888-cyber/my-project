"""
飞书数据自动复盘
===============
用法: python feishu_review.py
"""
import json
import os
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from datetime import datetime
from feishu_fetch import fetch_all

REVIEW_PATH = r'C:\Users\CCC\ClaudeCode\04-复盘模板\每日复盘.md'
DATA_PATH = r'C:\Users\CCC\ClaudeCode\06-数据\feishu_data.json'
LOCAL_JOURNAL_DIR = r'C:\Users\CCC\ClaudeCode\06-数据\日记'


def load_local_journals():
    """读取本地保存的日记（审核过渡期使用）"""
    entries = []
    index_path = os.path.join(LOCAL_JOURNAL_DIR, 'index.json')
    if not os.path.exists(index_path):
        return entries
    try:
        with open(index_path, 'r', encoding='utf-8') as f:
            index = json.load(f)
        for item in index.get('entries', []):
            filepath = item.get('file', '')
            if os.path.exists(filepath):
                with open(filepath, 'r', encoding='utf-8') as f:
                    entry = json.load(f)
                entries.append({
                    'date': entry.get('date', ''),
                    'text': entry.get('content', ''),
                    'source': 'local'
                })
    except Exception as e:
        print(f'  读取本地日记失败: {e}')
    return entries


def parse_journal_entries(content):
    """解析日记中的每日条目，返回列表 [{date, text, tasks, inspirations}]"""
    entries = []
    lines = content.split('\n')
    current = None
    current_text = []

    for line in lines:
        line = line.strip()
        if not line:
            if current:
                text = '\n'.join(current_text).strip()
                # 提取计划
                plans = []
                inspirations = []
                for t in text.split('\n'):
                    tl = t.strip()
                    if tl.startswith(('1.', '2.', '3.', '4.', '5.', '计划', '今天目标')):
                        plans.append(tl)
                    if '灵感' in tl or '想到' in tl or '感悟' in tl or '学到' in tl:
                        inspirations.append(tl)

                current['text'] = text
                current['plans'] = plans
                current['inspirations'] = inspirations
                entries.append(current)
                current = None
                current_text = []
            continue

        # Detect date headers like "6/1", "6月1号", "6月1日"
        import re
        is_date = bool(re.match(r'^\d{1,2}[月/-]\d{1,2}', line)) and len(line) < 30
        if is_date and not line.startswith(('http', '//', '1.', '2.', '3.')):
            if current:
                current['text'] = '\n'.join(current_text).strip()
                entries.append(current)
            current = {'date': line, 'text': '', 'plans': [], 'inspirations': []}
            current_text = []
        elif current:
            current_text.append(line)

    if current:
        current['text'] = '\n'.join(current_text).strip()
        entries.append(current)

    return entries


def generate_review(data):
    """生成完整复盘报告"""
    now = datetime.now()
    today = now.strftime('%m/%d')
    lines = []
    lines.append(f'# 每日复盘 — {now.strftime("%Y-%m-%d %H:%M")}')
    lines.append('')

    # === 日记分析 ===
    wiki = data.get('wiki_doc', {})
    wiki_entries = []
    if wiki and wiki.get('content'):
        wiki_entries = parse_journal_entries(wiki['content'])

    # 合并自动写入的日记（自动填写文档）
    auto_entries = []
    auto_journal = data.get('auto_journal', {})
    if auto_journal and auto_journal.get('content'):
        auto_entries = parse_journal_entries(auto_journal['content'])

    # 合并本地日记
    local_entries = load_local_journals()
    all_entries = wiki_entries + auto_entries + local_entries

    # 按日期去重
    seen_dates = set()
    merged = []
    for e in all_entries:
        d = e['date']
        if d not in seen_dates:
            seen_dates.add(d)
            merged.append(e)
        else:
            if e.get('source') == 'local':
                for i, me in enumerate(merged):
                    if me['date'] == d:
                        merged[i] = e
                        break

    # 按日期排序（支持 6/1, 6月1日, 6月1号 格式）
    import re
    def _date_key(e):
        d = e['date']
        m = re.match(r'(\d{1,2})[/月](\d{1,2})', d)
        if m:
            return (int(m.group(1)), int(m.group(2)))
        return (0, 0)
    merged.sort(key=_date_key)

    if wiki or auto_entries or local_entries:
        lines.append('## 日记概览')
        if wiki:
            lines.append(f'飞书记录: {len(wiki_entries)} 篇')
        if auto_entries:
            lines.append(f'自动记录: {len(auto_entries)} 篇')
        if local_entries:
            lines.append(f'本地记录: {len(local_entries)} 篇')
        lines.append(f'共计: {len(merged)} 篇')
        lines.append('')

    if merged:
        latest = merged[-1]
        lines.append(f'### 最新日记: {latest["date"]}')
        lines.append('')
        text = latest['text'][:300]
        lines.append(text + ('...' if len(latest['text']) > 300 else ''))
        lines.append('')

        # 提取计划/灵感
        plans = []
        insp = []
        for t in text.split('\n'):
            tl = t.strip()
            if tl.startswith(('1.', '2.', '3.', '4.', '5.', '计划', '今天目标')):
                plans.append(tl)
            if '灵感' in tl or '想到' in tl or '感悟' in tl:
                insp.append(tl)

        if plans:
            lines.append('### 待办事项')
            for p in plans:
                lines.append(f'- [ ] {p.strip("#").strip()}')
            lines.append('')
        if insp:
            lines.append('### 今日灵感')
            for ins in insp:
                lines.append(f'- {ins.strip("#").strip()}')
            lines.append('')
    # === 任务 ===
    tasks = data.get('tasks', [])
    done = [t for t in tasks if t['status'] == 'done']
    pending = [t for t in tasks if t['status'] != 'done']
    if tasks:
        lines.append('## 飞书任务')
        lines.append(f'已完成 {len(done)} / {len(tasks)}')
        for t in pending[:5]:
            lines.append(f'- [ ] {t["title"]}')
        lines.append('')

    # === 日历 ===
    events = data.get('calendar_events', [])
    if events:
        lines.append(f'## 近期日程 ({len(events)} 个)')
        for e in events[:5]:
            s = str(e.get('start', ''))[:16]
            lines.append(f'- {s} | {e["summary"]}')
        lines.append('')

    # === 抖音数据 ===
    douyin_data = load_douyin_data()
    if douyin_data:
        videos = douyin_data.get('videos', [])
        if videos:
            lines.append('## 抖音视频数据')
            lines.append(f'共 {len(videos)} 条')
            lines.append('')
            lines.append('| 日期 | 时长 | 播放 | 点赞 | 评论 | 完播率 |')
            lines.append('|------|:----:|:----:|:----:|:----:|:-----:|')
            # 按播放量降序排列，突出爆款
            sorted_videos = sorted(videos, key=lambda v: v.get('view_count', 0), reverse=True)
            for v in sorted_videos[:10]:
                ts = v.get('create_time_readable', '') or v.get('create_time', '')[:10]
                dur = v.get('duration_display', '')
                views = v.get('view_count', 0)
                likes = v.get('like_count', 0)
                cmts = v.get('comment_count', 0)
                cr = v.get('completion_rate', 0)
                cr_str = f'{cr*100:.1f}%' if isinstance(cr, float) else str(cr)
                # 爆款标记
                marker = '!! ' if views >= 3000 else ''
                lines.append(f'| {marker}{ts} | {dur} | {views} | {likes} | {cmts} | {cr_str} |')
            lines.append('')

            # 爆款分析
            best = sorted_videos[0] if sorted_videos else None
            if best and best.get('view_count', 0) >= 3000:
                lines.append(f'### 爆款分析: {best.get("title", "")[:40]}')
                lines.append(f'- 播放: {best.get("view_count", 0)} | 点赞: {best.get("like_count", 0)} | 完播: {best.get("completion_rate", 0)*100:.1f}%')
                lines.append(f'- 平均观看: {best.get("avg_view_second", 0):.1f}s / {best.get("duration_display", "")}')
                lines.append(f'- 2秒跳出: {best.get("bounce_rate_2s", 0)*100:.1f}% | 5秒完播: {best.get("completion_rate_5s", 0)*100:.1f}%')
                lines.append(f'- 点赞率: {best.get("like_rate", 0)*100:.1f}% | 分享率: {best.get("share_rate", 0)*100:.1f}%')
                lines.append(f'- 粉丝观看占比: {best.get("fan_view_proportion", 0)*100:.1f}%')
                lines.append('')

            # 完播率警示
            low_cr = [v for v in videos if isinstance(v.get('completion_rate'), float) and v['completion_rate'] < 0.01 and v.get('view_count', 0) > 100]
            if low_cr:
                lines.append(f'[注意] 以下 {len(low_cr)} 条视频完播率低于 1%：')
                for v in low_cr[:3]:
                    lines.append(f'  - {v.get("title", "")[:30]} ({v.get("completion_rate", 0)*100:.1f}%)')
                lines.append('')

    # === AI 建议 ===
    lines.append('## 建议')
    if merged and len(merged) >= 2:
        prev = merged[-2]
        if prev.get('plans'):
            lines.append(f'- 回顾 {prev["date"]} 的计划，检查完成情况')

    # 根据数据动态建议
    if douyin_data and videos:
        avg_cr = sum(v.get('completion_rate', 0) for v in videos if isinstance(v.get('completion_rate'), float)) / max(len([v for v in videos if isinstance(v.get('completion_rate'), float)]), 1)
        if avg_cr < 0.02:
            lines.append('- [注意] 完播率偏低，尝试缩短视频时长到 60 秒以内')
        if all(v.get('comment_count', 0) == 0 for v in videos[:5]):
            lines.append('- [建议] 视频几乎无评论互动，试试在结尾加个提问引导')
        best = sorted(videos, key=lambda v: v.get('view_count', 0), reverse=True)[0] if videos else None
        if best and best.get('view_count', 0) >= 3000:
            lines.append(f'- [重点] 对标 6/10 爆款，拆解它的开头和结构用于下一条视频')

    lines.append('- 今天写点什么？哪怕一句话，保持日记习惯')
    lines.append('- 按 6/10 的灵感去执行：找对标 → 拆结构 → 加入自己想法')
    lines.append('')

    return '\n'.join(lines)


def load_douyin_data():
    """读取抖音数据文件（按优先级搜索多个位置）"""
    # 优先级：根目录(最新手动导出) > 06-数据 > 脚本目录
    paths = [
        r'C:\Users\CCC\douyin_data.json',
        r'C:\Users\CCC\ClaudeCode\06-数据\douyin_data.json',
        os.path.join(os.path.dirname(__file__), 'douyin_data.json'),
    ]
    for dy_path in paths:
        if os.path.exists(dy_path):
            try:
                data = json.load(open(dy_path, 'r', encoding='utf-8'))
                print(f'  读取抖音数据: {dy_path} ({data.get("fetch_time", "?")})')
                return data
            except Exception as e:
                print(f'  读取 {dy_path} 失败: {e}')
    return None


def sync_douyin_data():
    """将最新抖音数据同步到复盘系统目录"""
    src = r'C:\Users\CCC\douyin_data.json'
    if not os.path.exists(src):
        return
    targets = [
        r'C:\Users\CCC\ClaudeCode\06-数据\douyin_data.json',
        os.path.join(os.path.dirname(__file__), 'douyin_data.json'),
    ]
    for t in targets:
        try:
            import shutil
            shutil.copy2(src, t)
            print(f'  抖音数据已同步: {t}')
        except Exception as e:
            print(f'  同步失败 {t}: {e}')


def main():
    print("=" * 50)
    print("飞书自动复盘")
    print("=" * 50)

    # 同步抖音数据（从手动导出的最新文件）
    print("\n[预热] 同步抖音数据...")
    sync_douyin_data()

    # 拉取
    print("\n[1/2] 拉取数据...")
    data = fetch_all()

    # 生成复盘
    print("\n[2/2] 生成复盘...")
    report = generate_review(data)

    with open(REVIEW_PATH, 'w', encoding='utf-8') as f:
        f.write(report)
    print(f"\n复盘已保存: {REVIEW_PATH}")

    # 同步到 Obsidian
    try:
        from obsidian_connector import sync_review_to_obsidian
        sync_review_to_obsidian()
    except Exception as e:
        print(f"  Obsidian 同步跳过: {e}")

    print("\n" + report[:800])
    print("..." if len(report) > 800 else "")


if __name__ == '__main__':
    main()
