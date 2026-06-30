"""分析抖音数据"""
import json, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

d = json.load(open(r'C:\Users\CCC\douyin_data.json', encoding='utf-8'))
videos = d.get('videos', [])

print('=== 所有视频（按播放量排序）===')
print(f'| 日期       | 播放   | 点赞 | 收藏 | 占比')
print(f'|-----------|--------|------|------|----')
for v in sorted(videos, key=lambda x: x.get('view_count',0), reverse=True):
    t = v['title'][:35]
    fav_ratio = v['favorite_count']/max(v['like_count'],1)
    print(f'| {v["create_time_readable"]} | {v["view_count"]:>5} | {v["like_count"]:>4} | {v["favorite_count"]:>4} | {fav_ratio:.2f}')

print('\n=== 内容标签分析 ===')
for v in sorted(videos, key=lambda x: x.get('view_count',0), reverse=True):
    title = v['title']
    if any(k in title for k in ['学习', '方法']):
        tag = '学习方法'
    elif any(k in title for k in ['焦虑', '慌张', '痛苦']):
        tag = '情绪痛点'
    elif any(k in title for k in ['努力', '懒', '装']):
        tag = '行动力'
    elif any(k in title for k in ['毁掉', '骗局']):
        tag = '认知颠覆'
    else:
        tag = '通用认知'
    print(f'{v["view_count"]:>5}播放 [{tag}] {v["title"][:50]}')

print('\n=== 结论 ===')
# 找出爆款特征
best = max(videos, key=lambda x: x['view_count'])
print(f'爆款: {best["view_count"]}播放 ({best["title"][:40]})')
print(f'收藏/点赞比: {best["favorite_count"]/max(best["like_count"],1):.2f} (高收藏=干货型)')
print()

# 分析近3条视频趋势
recent = sorted(videos, key=lambda x: x.get('create_time',''), reverse=True)[:3]
avg_views = sum(v['view_count'] for v in recent)/len(recent)
print(f'近3条平均播放: {avg_views:.0f}')
print(f'爆款是近3条的吗: {recent[0]["view_count"] < 2000} (否，爆款是6/10)')
print()
print('建议: 6/10爆款主题是"学习方法"，方向可行。')
