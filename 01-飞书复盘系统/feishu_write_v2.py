"""
飞书日记写入 — 使用tenant token (已开通docx:write)
"""
import json, requests, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

from feishu_config import load_config, get_tenant_token

config = load_config()
token = get_tenant_token(config['app_id'], config['app_secret'])
headers = {
    'Authorization': f'Bearer {token}',
    'Content-Type': 'application/json; charset=utf-8'
}

DOC_TOKEN = 'MTZBd0snlooBLIxbRljctCfinDe'

# 写入今日日记
content_blocks = [
    {"block_type": 4, "heading2": {"elements": [{"text_run": {"content": "6月23日"}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "复盘："}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "1.Day2口播「这个模板治好了我的瞎忙」已拍完发布"}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "2.抖音数据同步到复盘系统"}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "3.继续推AI+复盘七天计划，写了Day3口播稿"}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "灵感："}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "以前总以为需要记住所有东西，复盘才发现，记不住才是正常的。重要的是有一个系统帮你记，而不是靠脑子。"}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "AI的价值不是替你做决定，是把数据摆在你面前，让你自己看清自己在逃避什么。"}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "计划："}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "1.拍Day3口播：我的AI每天早上自动帮我复盘"}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "2.继续深挖对标账号，拆一条爆款视频"}}], "style": {}}},
    {"block_type": 2, "text": {"elements": [{"text_run": {"content": "3.每天写点什么发公众号"}}], "style": {}}},
]

body = {"children": content_blocks}
resp = requests.post(
    f'https://open.feishu.cn/open-apis/docx/v1/documents/{DOC_TOKEN}/blocks/{DOC_TOKEN}/children/batch_create',
    headers=headers, json=body
)
print(f"状态码: {resp.status_code}")
try:
    result = resp.json()
    print(json.dumps(result, ensure_ascii=False, indent=2)[:500])
    if result.get('code') == 0:
        print("\n✅ 6月23日日记写入飞书成功！")
    else:
        print(f"\n❌ 错误: {result.get('msg', 'unknown')}")
except:
    print(f"响应内容: {resp.text[:500]}")
